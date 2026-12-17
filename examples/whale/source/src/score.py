"""Seeded chamber instruments, conducting helpers and stereo mix."""
from pathlib import Path
from dataclasses import dataclass
import argparse
import math
import re
import wave

import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, sosfilt, fftconvolve, lfilter, iirpeak

RATE = 48000
DURATION = 90.0
TAU = 2.0 * np.pi
OUT = Path(__file__).resolve().parent.parent / "work" / "score.wav"
TUNE = 441.5
SEED = 284021
C = {n:i for n,i in zip("CDEFGAB", [0,2,4,5,7,9,11])}

def pitch(n):
    if isinstance(n,(int,float,np.number)): return n
    m = re.fullmatch(r'([A-G])([b#]?)([0-8])',n)
    return 12 * (int(m[3])+1) + C[m[1]] + {'b':-1,'':0,'#':1}[m[2]]

def hz(n):
    return TUNE * 2 ** ((pitch(n)-69)/12.)

def s_curve(x):
    x = np.clip(x,0,1)
    return x*x*(3.-2.*x)

def filt(x, freq, kind='lowpass', order=2):
    return sosfilt(butter(order,freq,btype=kind,fs=RATE,output='sos'),x)

def norm(x):
    return x / (np.sqrt(np.mean(x*x))+1e-12)

def bump(x, c, w):
    return np.exp(-0.5*((x-c)/w)**2)

def body(f, c, w):
    return math.exp(-0.5*((f-c)/w)**2)

def air(r,t,lo,hi):
    return norm(filt(r.normal(0.,1.,len(t)),[lo,hi],'bandpass'))

def flutter(r,t,rate=32,scale=1):
    n = int(t[-1]*rate) + 3
    return np.interp(t*rate,np.arange(n),r.normal(0,scale,n))

def unit(d):
    return np.arange(int(RATE*d+.5))/RATE

def resonator(x,freq,q):
    return lfilter(*iirpeak(freq,q,fs=RATE),x)

@dataclass
class Note:
    time: float
    instr: str
    midi: float
    dur: float
    amp: float
    pan: float
    send: float
    attack: float
    bend: float
    slide: float
    swell: float
    seed: int

# Each instrument has its own tuning, position, room send and onset offset.
# Left is negative. Second string desks are invoked by the section generator.
STAGE = {
 #             trim    pan   room   offset    cents
    'cl':    (.92,   -.18,   .39,   -.026,   -1.1),
    'fl':    (.94,    .19,   .43,   -.037,    1.2),
    'bn':    (.88,    .15,   .361,   -.025,   -1.6),
    'pic':   (.72,    .246,  .43,   -.017,    1.7),
    'vi':    (.83,   -.48,   .41,   -.087,    1.0),
    'va':    (.86,    .29,   .39,   -.095,    0.1),
    'vc':    (.84,    .41,   .35,   -.097,   -1.3),
    'piz':   (1.02,  -.33,   .28,   -.009,   -2.0),
    'paz':   (1.10,   .39,   .29,   -.009,   -0.7),
    'cb':    (1.35,   .08,   .19,   -.012,   -2.2),
    'hp':    (1.02,   .36,   .33,   -.006,   -1.2),
    'pf':    (1.05,  -.20,   .30,   -.005,    0.0),
    'cel':   (.88,   -.25,   .372,   -.007,    0.5),
    'glo':   (.66,    .32,   .48,    -.004,    2.1),
    'mar':   (1.05,   .08,   .28,   -.005,   -2.0),
    'timp':  (1.58,  -.14,   .25,   -.011,    0.0),
    'snare': (1.0,   -.34,   .27,   -.002,    0.0),
    'sus':   (1.0,    .40,   .47,    .000,    0.0),
    'block': (.82,    .43,   .28,    .000,    0.0),
    'tri':   (.62,   -.37,   .43,    .000,    0.0),
    'glass': (.80,    .06,   .68,    .000,    0.0),
    'wire':  (.79,   -.32,   .44,   -.005,    0.1),
    'reed':  (.913,  -.287,  .384,  -.042,   -0.7)
}

def woodwind(n,r):
    """Tongue, moving pitch and embouchure, column modes and breath."""
    name, v, d = n.instr,n.amp,n.dur
    flute = name in ('fl','pic')
    clar = name=='cl'
    f=hz(n.midi)
    att=n.attack or min(d*.49,{'cl':.067,'fl':.100,'bn':.079,'pic':.044}[name]*r.uniform(.8,1.13))
    rel=min(.15,.053+d*.12) if flute else min(.135,.049+d*.13)
    t=unit(d+rel+.03)
    # Heads of short notes speak quickly. Longer lines bloom into vibrato.
    speed=r.uniform(4.55,5.48)
    vib0=4.0 if clar else 10.0 if flute else 7.1
    vib = np.sin(TAU*speed*t+flutter(r,t,4,.12)+r.uniform(0,TAU))
    mov = s_curve((t-.079)/.33)*vib
    cent = (-r.uniform(10,29) * np.exp(-t/(.65*att))
            + n.slide*100*np.exp(-t/.072) + mov*vib0 + flutter(r,t,15,1.9)+flutter(r,t,157,1.4)
            + (n.bend*100-12.0)*s_curve((t-max(.025,d-.16))/(min(d,.16)+rel*.63)))
    phase = (TAU*f/RATE)*np.cumsum(np.exp2(cent/1200.))
    env = s_curve(t/att)**.77 * s_curve((d+rel-t)/rel)
    # Shape notes, not just their attacks.
    arch=np.sin(np.pi*np.minimum(1.,t/max(.24,d+.03)))
    breath = (1 + .018*flutter(r,t,23) + mov*(.047 if flute else .025))
    pressure = (1.-.09*(1-arch)+.075*bump(t,att,.04))*breath
    if n.swell:
        pressure *= 1 + n.swell*(s_curve(t/max(.05,d*.80))-.5)
    elif d>.28:
        pressure *= (1.-(.18 if not flute else .24)*s_curve(t/d))
    y=np.zeros_like(t)
    # Each bore has its own formant and varying tendency to overblow.
    if clar:
        raw = [1,.118,.463,.092,.165,.054,.089,.042,.047,.03,.025,.015,.017,.011,.013]
    elif flute:
        raw = [1,.262,.104,.055,.024,.017,.011,.007,.005]
    else:
        raw = [1,.69,.503,.33,.198,.163,.118,.103,.083,.071,.061,.044,.035,.025,.02,.013,.011,.009,.005]
    rms=0.
    for h,w in enumerate(raw,1):
        freq=f*h
        if freq>12900: break
        if clar:
            w*= (1+.28*body(freq,1030,280)+.19*body(freq,1770,380))
            # Upper registers become more open, with more 2nd/4th harmonics.
            if h%2==0: w*=min(2.1,.67+f/465)
            w*=1./(1+(freq/3180.)**3)
        elif flute:
            w*=1./(1+(freq/3150.)**2)
        else:
            w*=.49+1.1*body(freq,507,127)+.35*body(freq,970,290)+.22*body(freq,1570,220)
            w*=1./(1+(freq/3540.)**3)
        if h>1: w*=min(1.3,.49+v*1.07)*r.uniform(.88,1.10)
        rms+=w*w
        p=phase*h+r.uniform(-.46,.46)+.044*flutter(r,t,17)+.020*flutter(r,t,108)
        piece=np.sin(p)*w
        if h>1:
            piece *= (s_curve(t/(att*(1.12+.038*h))) + .12*bump(t,att,.032))
            piece *= 1 + flutter(r,t,32,.075) + .12*mov
            piece *= .86 + .31*bump(t,att*1.42,att*.81) + .089*arch
        y+=piece
    y/=np.sqrt(rms)
    # Air column noise, partially turbulent at the mouth.
    wind=air(r,t,950 if flute else 570,6100 if flute else 3700)
    wind*=1+.51*np.sin(phase)
    wind*= ((.026 if flute else .017) + (.060 if flute else .045)*bump(t,.58*att,.58*att))
    tongue = air(r,t,260,1740)*bump(t,.32*att,.24*att)*(.026 if flute else .046)
    return (y*pressure+wind+tongue)*env

def bowed(n,r):
    """A single bowed string, with independent bow motion and body response."""
    i, d, v = n.instr,n.dur,n.amp
    f=hz(n.midi)
    size={'vi':1.0,'va':.84,'vc':.50}[i]
    att=n.attack or min(.158+.055*r.random(),.43*d)
    rel=min(.39,.17+.11*d)
    t=unit(d+rel)
    vibdepth=(13.8 if i=='vi' else 11.8)*r.uniform(.78,1.21)
    speed=r.uniform(4.72,5.88)
    vibrato=np.sin(TAU*speed*t+r.uniform(0,TAU)+flutter(r,t,5,.21))
    mov = s_curve(t/.23)*vibrato
    cent=(r.uniform(-15,4)*np.exp(-t/.081)+vibdepth*mov+
          flutter(r,t,7,1.86)+flutter(r,t,107,2.93)+n.slide*100*np.exp(-t/.126))
    phase=(TAU*f/RATE)*np.cumsum(np.exp2(cent/1200))
    shape=(s_curve(t/att)**.83 * s_curve((d+rel-t)/rel)**.92)
    arc=np.sin(np.pi*np.minimum(1.,t/(d+.1)))**1.35
    drive=(.8+.20*arc+.018*flutter(r,t,15)+.026*mov)
    drive *= 1+n.swell*(s_curve(t/max(.05,d*.84))-.5)
    y=np.zeros_like(t)
    contact = r.uniform(.063,.137)
    rms=0.
    for h in range(1,min(31,int(10300/f))+1):
        freq=f*h
        # Air cavity, two body modes, bridge resonances.
        fn=freq/size
        form=(.68+.47*body(fn,287,40)+.63*body(fn,450,64)+.53*body(fn,554,70)
              +.23*body(fn,970,160)+.32*body(freq,1470,230)+.52*body(freq,2650,610))
        w = form*r.uniform(.73,1.17)*(1-.36*math.cos(TAU*contact*h))
        w /= h**(.89+r.uniform(-.044,.044)) * (1+(freq/3670)**2.45)
        if h==1:w*=1.19
        rms+=w*w
        sf=min(1.,h*.11)
        # A little asynchronous amplitude and phase motion per partial breaks
        # the otherwise too-regular sound of summed saw waves.
        piece=np.sin(phase*h+r.uniform(0,TAU)+flutter(r,t,24,.074+sf*.109))
        piece*=w*(1+flutter(r,t,26,.061+.114*sf)+.077*mov)
        if h>2:
            piece*=.93*drive*(1+.53*bump(t,.064,.036))
        y+=piece
    y/=np.sqrt(rms)
    rosin=(air(r,t,1100,5300)+.63*air(r,t,540,1260))*(.022+.047*bump(t,att*.48,att*.51))
    return shape*(y*drive+rosin)

# Modal plucked and struck strings. Decay constants are in seconds, not T60.
def strings(n,r):
    ins,d,f,v=n.instr,n.dur,hz(n.midi),n.amp
    piano=ins=='pf'
    harp=ins=='hp'
    bass=ins=='cb'
    if piano:
        td=1.007*(280/f)**.24
        rel=.46
        att=.0037
        stiff=.000124*(f/300.)**.65
        exponent=1.37-.47*v
        pos=r.uniform(.094,.141)
        high=4300.+2230*v
        modes=20
    elif harp:
        td=.76*(360/f)**.25
        rel=.56
        att=.0034
        stiff=.000054*(f/316.)**.66
        exponent=1.27-.21*v
        pos=r.uniform(.18,.28)
        high=5240.
        modes=18
    else:
        td=(.267 if bass else .166)*(168/f)**.21
        rel=.11 if bass else .073
        att=.0043 if bass else .0033
        stiff=.000098 if bass else .000157
        exponent=1.20 if bass else 1.13
        pos=r.uniform(.185,.295)
        high=2810. if bass else 3880.
        modes=20
    t=unit(min(5.25*td,d+rel))
    env=s_curve(t/att)*s_curve((d+rel-t)/rel)
    strexp=np.expm1(-t/(.017 if not bass else .037))
    phase=TAU*f*(t-(.000047 if piano else .00014 if harp else .00065 if bass else .00028)*strexp)
    y=np.zeros_like(t)
    rms=0.
    for h in range(1,min(modes,int(13300/f))+1):
        freq=f*h
        mode=h*math.sqrt((1+stiff*h*h)/(1+stiff))
        w=math.sin(np.pi*pos*h)/h**exponent
        w*=r.uniform(.91,1.09)/(1+(freq/high)**2.1)
        if bass:
            w*=.94+.58*body(freq,162,52)+.17*body(freq,469,120)
        elif not (harp or piano):
            w*=.84+.55*body(freq,419,114)+.41*body(freq,647,118)+.33*body(freq,2200,371)
        elif piano:
            w*=1.+.13*body(freq,480,261)
        rms+=w*w
        tau=td/(1.+(.21 if piano or harp else .38)*(h-1))
        signal=np.sin(phase*mode + r.uniform(-.44,.44))
        # Upper partials brighten briefly at the instant of contact.
        if h>2: signal*=1.+min(.112*h,1.4)*np.exp(-t/(.018 if piano else .033))
        if piano or harp:
            # Sum and beating of multiple piano strings, or a harp's paired
            # vibration planes. Unequal decays keep the tail lively.
            beat=r.uniform(.16,.56 if piano else .33)*(freq/280)
            signal*=.60+.27*np.cos(TAU*beat*t)+.13*np.cos(TAU*beat*1.52*t)
            signal*=.63*np.exp(-t/tau)+.37*np.exp(-t/(tau*1.49))
        else:
            signal*=np.exp(-t/tau)
        y+=w*signal
    y/=np.sqrt(rms)
    contact=air(r,t,210 if bass else 401,2450 if piano or bass else 4800)
    tip=(.19 if piano else .14 if harp else .188)*contact*np.exp(-t/(.012 if bass else .008))
    if not (piano or harp):
        tip+=.089*air(r,t,355,1860)*np.exp(-t/.029)
        # Resonance excited in the box by the hand.
        tip+=.11*np.sin(TAU*(137 if bass else 418)*t)*np.exp(-t/.018)
    else:
        tip+=.058*np.sin(TAU*109*t)*np.exp(-t/.039)
        if piano:
            # Hammer felt and a quiet answering tap in the key bed.
            tip+=.088*air(r,t,130,1010)*(np.exp(-t/.016)+.19*bump(t,.032,.009))
            tip+=.045*air(r,t,2250,7560)*np.exp(-t/.0065)
        else:
            tip+=.045*air(r,t,1600,7070)*np.exp(-t/.012)
    taps = [(147,.085),(296,.110),(804,.065),(1290,.046)] if piano else [(244,.083),(554,.065),(1391,.045)]
    for target,level in taps:
        tip+=level*np.sin(TAU*r.uniform(.983,1.019)*target*t+r.uniform(-.3,.3))*np.exp(-t/r.uniform(.013,.039))
    return (y+tip)*env

def mallet(n,r):
    i,d,f,v=n.instr,n.dur,hz(n.midi),n.amp
    if i=='cel':
        modes=[(1,1,.587),(2.971,.36,.217),(5.57,.191,.104),(9.26,.098,.061),
               (1.998,.103,.26),(1.0019,.36,.478),(.5,.132,.092),(3.014,.13,.082),
               (1.569,.061,.057),(10.29,.063,.037)]
        att=.0033; rel=.291; contact=.133
    elif i=='glo':
        modes=[(1,1,.86),(2.67,.236,.241),(5.42,.116,.105),
               (8.93,.056,.078),(1.001,.34,.63),(3.97,.104,.18),(6.188,.068,.129)]
        att=.0027; rel=.68; contact=.057
    elif i=='mar':
        modes=[(1,1,.23),(3.99,.25,.069),(9.93,.084,.024),
               (2.044,.07,.042),(1.008,.28,.179)]
        att=.0028; rel=.12; contact=.175
    elif i=='block':
        modes=[(1,1,.031),(1.55,.45,.021),(2.72,.39,.015),(3.8,.29,.012),(.69,.23,.016)]
        att=.0018; rel=.03; contact=.34
    else:
        modes=[(.98,1,.5),(1.39,.65,.68),(1.952,.79,.34),(2.55,.41,.39),
               (2.672,.19,.44),(4.31,.29,.31),(4.74,.31,.38),(1,.63,.47)]
        att=.0019; rel=.74; contact=.074
    t=unit(d+rel)
    env=s_curve(t/att)*s_curve((d+rel-t)/rel)
    y=np.zeros_like(t); rms=0.
    for mult,vol,tau in modes:
        if f*mult>15700: continue
        if mult>1.2: vol*=.66+.68*v
        rms+=vol*vol
        y+=vol*np.sin(TAU*f*mult*t+r.uniform(-.21,.23))*np.exp(-t/(tau*(580/f)**.18))
    tip = contact*air(r,t,1100,7560)*np.exp(-t/.009)
    if i=='cel':
        tip+=.083*air(r,t,217,1530)*np.exp(-t/.015)
        tip+=.084*np.sin(TAU*304*t)*np.exp(-t/.026)
    return env*(y/math.sqrt(rms)+tip)

def glass(n,r):
    """Rubbed glass. An airy, dispersed harmonic glint behind the tune."""
    t=unit(n.dur+1.18)
    f=hz(n.midi)
    w=n.attack or n.dur*.59
    env=s_curve(t/w)*(.84+.16*np.sin(TAU*t*.72))
    env*=np.exp(-np.maximum(0,t-n.dur)/.357)*s_curve((n.dur+1.18-t)/.36)
    wobble=np.sin(TAU*r.uniform(3.12,4.85)*t)
    phase=TAU*f/RATE*np.cumsum(np.exp2((4*wobble+flutter(r,t,16,2))/1200))
    y=np.zeros_like(t)
    for mult,amp in [(1,.76),(1.0023,.42),(2.003,.25),(2.674,.081),(4.91,.038)]:
        if f*mult>14000:continue
        y+=amp*np.sin(phase*mult+r.uniform(0,TAU))*(1+flutter(r,t,12,.07))
    return env*(y+.028*air(r,t,1480,6200))

def wire(n,r):
    """A small hammered dulcimer. Adjacent wires beat against one another."""
    t=unit(n.dur+.16)
    f=hz(n.midi)
    env=s_curve(t/.0027)*s_curve((n.dur+.16-t)/.16)
    y=np.zeros_like(t)
    angle=TAU*f*(t-.000057*np.exp(-t/.011))
    for h in range(1,12):
        if h*f>13500:break
        mode=h*np.sqrt(1+.00061*(h*h-1.))
        envh=np.exp(-t/(.376/(1.+.24*(h-1))))
        y+=envh*(.59*np.sin(angle*mode)+.35*np.sin(angle*mode*1.0035))/(h**1.09)
    return env*(y+.197*air(r,t,820,7000)*np.exp(-t/.009))

def organetto(n,r):
    """A small two-voice button accordion. Each note has two brass tongues.
    The bellows give both tongues a shared arc and a very slow change in
    pitch. The tongues speak and close at slightly different pressures.
    """
    f,d,v=hz(n.midi),n.dur,n.amp
    att=n.attack or min(.083,.41*d)
    release=min(.098,.051+.113*d)
    t=unit(d+release+.024)
    arc=np.sin(np.pi*np.minimum(1.,t/(d+.016)))
    bellows=1+.019*flutter(r,t,14)+.038*np.sin(TAU*3.91*t)
    bellows*=.85+.15*arc+n.swell*(s_curve(t/max(.05,.83*d))-.5)
    common=flutter(r,t,16,1.31)+np.sin(TAU*3.94*t)*1.4
    common+=n.slide*100*np.exp(-t/.074)
    common+=n.bend*100*s_curve((t-.79*d)/(.21*d+.41*release))
    y=np.zeros_like(t)
    for j,detune in enumerate([-4.1,5.6]):
        drift=(-r.uniform(7.,16.)*np.exp(-t/.047)+flutter(r,t,88,1.13))
        cents=common+detune+drift
        angle=(TAU*f/RATE)*np.cumsum(np.exp2(cents/1200))
        tongue=s_curve((t-j*.0077)/(att*(.94+j*.21)))**.68
        tongue*=s_curve((d+release-t-.007*(1-j))/release)
        tone=np.zeros_like(t); rms=0.
        # The neck of each chamber emphasizes different sets of harmonics.
        # The second tongue is under the wooden cover and slightly rounder.
        partials=[1,.41,.36,.215,.166,.105,.102,.076,.046,.053,.033,.025,.023,.014,.013,.011,.007]
        for h,wt in enumerate(partials,1):
            freq=f*h
            if freq>10700:break
            wt*=r.uniform(.93,1.07)/(1+(freq/(3070.-j*411.))**2.15)
            wt*=1+.46*body(freq,794,222)+.24*body(freq,1387,208)+.29*body(freq,2588,444)
            if h>1:wt*=.597+.71*v
            rms+=wt*wt
            wave=np.sin(angle*h+r.uniform(-.69,.69)+flutter(r,t,25,.039))
            if h>1:wave*=s_curve((t+.019)/(att+.019))*(1+.31*bump(t,att,.032)+.064*flutter(r,t,17))
            tone+=wave*wt
        y+=tone*tongue*(.687-.10*j)/math.sqrt(rms)
    noise=air(r,t,690,5280)
    tone=bellows*y+.021*noise*s_curve(t/att)*s_curve((d+release-t)/release)
    button=(.105*bump(t,.013,.006)+.043*bump(t,d+.034,.010))*air(r,t,430,1720)
    return (tone+button)*s_curve(t/.004)*s_curve((d+release+.02-t)/.019)


def percuss(n,r):
    i,d,f=n.instr,n.dur,hz(n.midi)
    t=unit(d+.22)
    if i=='timp':
        y=np.zeros_like(t)
        for m,v,td in [(1,.83,.41),(1.486,.42,.30),(1.98,.18,.29),
                        (2.454,.16,.15),(2.779,.09,.099),(.725,.15,.096)]:
            y+=v*np.sin(TAU*m*f*(t-.0015*np.exp(-t/.032)))*np.exp(-t/td)
        y+=.21*air(r,t,144,1340)*np.exp(-t/.036)
        return y*s_curve(t/.008)*s_curve((d+.21-t)/.21)
    if i=='snare':
        y=.70*air(r,t,670,9700)+.14*air(r,t,230,680)
        y+=.41*np.sin(TAU*(251*t-.002*np.exp(-t/.013)))
        return y*s_curve(t/.003)*np.exp(-t/d*.075/.053)*s_curve((d+.17-t)/.19)
    # Bowed/suspended cymbal. Animate the rubbed resonances.
    t=unit(d+1.55)
    z=r.normal(0,1,len(t))
    y=norm(filt(z,[3280,12310],'bandpass'))*.50
    for freq in np.geomspace(1410,12300,16)*r.uniform(.93,1.07,16):
        y+=.096*norm(resonator(z,freq,r.uniform(19,54)))
    return y*s_curve(t/d)**1.53*np.exp(-np.maximum(0,t-d)/.375)*s_curve((d+1.55-t)/.2)

SYNTH = {'reed':organetto, 'glass':glass, 'wire':wire, **{k:woodwind for k in ['cl','bn','fl','pic']},
         **{k:bowed for k in ['vi','va','vc']},
         **{k:strings for k in ['piz','paz','cb','hp','pf']},
         **{k:mallet for k in ['cel','glo','mar','block','tri']},
         **{k:percuss for k in ['timp','snare','sus']}}

# ---------------------- Small conducting desk ----------------------------
EVENTS=[]
R=np.random.default_rng(SEED)

def play(when, ins, n, d=.28, amp=.5, *, pan=None, send=None,
         attack=0., bend=0., slide=0., swell=0., precise=False, tuning=0.):
    trim,ip,isend,delay,detune=STAGE[ins]
    h=R.uniform(-.009,.009) if not precise else 0.
    x=pitch(n)
    if ins in ['pf','hp','cel']:
        ip+= np.clip((x-64)*.008,-.20,.20)
    if pan is not None: ip=pan
    ip=np.clip(ip+R.uniform(-.026,.026),-.92,.92)
    # Wind attacks, timing and volume vary slightly between notes.
    note=Note(when+delay+h,ins,x+(.001 if precise else .0075)*R.normal()+.01*(detune+tuning),
              max(.026,d),amp*trim*R.uniform(.958,1.044),ip,isend if send is None else send,
              attack,bend,slide,swell,int(R.integers(0,2**31)))
    EVENTS.append(note)

def line(ins, amp, *notes, **kw):
    """Absolute seconds. Notes are (onset, pitch, duration, [gain], [keyword changes])."""
    for event in notes:
        when,n,d,*args=event
        extra=args[1] if len(args)>1 else {}
        play(when,ins,n,d,amp*(args[0] if args else 1.),**{**kw,**extra})

def broken(when,ins,pattern,step,d,amp,fall=1.,**kw):
    seq=pattern.split() if isinstance(pattern,str) else pattern
    times=np.arange(len(seq))*step if np.isscalar(step) else step
    for j,(n,t) in enumerate(zip(seq,times)):
        play(when+t,ins,n,d,amp*fall**j,**kw)

def section(when,d,chord,amp,att=.23,swell=.25,solo=False):
    """Separate players, relative voicing and a crossfade at harmony changes."""
    notes=chord.split() if isinstance(chord,str) else chord
    for k,item in enumerate(notes):
        n,weight = (item,1.) if not isinstance(item,tuple) else item
        p=pitch(n)
        if p<54:
            ins,pan,desk='vc',.32,2
        elif p<62:
            ins,pan,desk='va',.04,2
        else:
            ins,pan,desk='vi',-.30 if k==len(notes)-1 else -.1,3
        if solo: desk=1
        levels=amp*weight/math.sqrt(desk)
        for j in range(desk):
            jitter=R.uniform(-.024,.024)
            det=R.normal(0,2.15)+(j-(desk-1)*.5)*3.65
            loc=pan+(j-(desk-1)*.5)*.37+R.uniform(-.076,.076)
            play(when+jitter,ins,p,d*R.uniform(.975,1.02),levels,pan=loc,tuning=det,
                 swell=swell,attack=min(d*.78,att*R.uniform(.82,1.12)))

class Bar:
    def __init__(self,t,end,beats=3,lilt=.033,curve=0):
        self.t=t
        self.u=(end-t)/beats
        self.n=beats
        self.lilt=lilt
        self.curve=curve
    def at(self,b):
        return self.t+self.u*(b+self.lilt*np.sin(np.pi*b)**2+self.curve*np.sin(np.pi*b/self.n))
    def notes(self,ins,amp,*events,**kw):
        line(ins,amp,*[(self.at(e[0]),e[1],self.at(e[0]+e[2])-self.at(e[0]),*e[3:]) for e in events],**kw)
    def hit(self,b,ins,n,d,amp,**kw):
        play(self.at(b),ins,n,d*self.u,amp,**kw)
    def arp(self,b,ins,notes,step,d,amp,fall=1.,**kw):
        seq=notes.split() if isinstance(notes,str) else notes
        for j,n in enumerate(seq):
            self.hit(b+j*step,ins,n,d,amp*fall**j,**kw)
    def bed(self,chord,amp,b=0,d=None,**kw):
        section(self.at(b),self.u*(self.n-b if d is None else d),chord,amp,**kw)
    def bass(self,n,amp=.5,b=0,d=1.2,**kw):
        self.hit(b,'cb',n,d,amp,**kw)
    def tick(self,b,chord,amp=.28,spread=.025,**kw):
        for k,n in enumerate(chord.split()):
            self.hit(b+k*spread,('paz','piz')[k%2],n,.46,amp*(1-.09*k),**kw)
    def rock(self,bass,chord,amp=.4,turn=False):
        self.bass(bass,amp*1.25)
        for k,n in enumerate(chord.split()):
            self.hit(.48+.50*k,'paz' if k==0 else 'piz',n,.55,amp*(.58 if k!=1 else .69))
        if turn:self.hit(2.35,'hp',turn,1.05,.57*amp)
    def skip(self,bass,chord,amp=.4,last=True):
        self.bass(bass,amp*1.29)
        parts=chord.split()
        self.tick(1,' '.join(parts[:2]),amp*.65)
        if last:self.tick(2,' '.join(parts[-2:]),amp*.49)

def bars(*a,**kw):
    return [Bar(t,s,**kw) for t,s in zip(a,a[1:])]

# ---------------------- Stereo room and master ----------------------------

def room(dry):
    """Small scoring stage. Smooth diffusion follows the short side reflections.
    The room is dark by comparison with the celesta and the strings."""
    rng=np.random.default_rng(SEED+6)
    wet=np.zeros_like(dry)
    for side in (0,1):
        for ear in (0,1):
            cross=ear!=side
            t=unit(2.29)
            # Nearby desk, floor, wall and ceiling reflections
            impulse=np.zeros(len(t))
            for j,(delay,gain) in enumerate(zip([.010,.017,.023,.031,.038,.042,.053,.067,.074,.085],
                                                [.37,.23,-.26,.19,-.11,.15,.17,-.11,.09,.08])):
                q=delay+rng.uniform(-.00145,.0015)+(.0044 if cross else 0)
                impulse[int(q*RATE)]+=gain*(.75 if cross else 1)
            impulse=filt(impulse,7760)
            # Late field with independent frequency-dependent decay paths.
            tail=np.zeros_like(t)
            for lo,hi,decay,wt in [(97,398,1.83,.27),(365,2260,1.81,.48),
                                   (1490,5420,1.47,.54),(4320,10500,1.01,.47)]:
                tail+=wt*filt(rng.normal(0,1,len(t)),[lo,hi],'bandpass')*np.exp(-t*(6.908/decay))
            tail*=s_curve((t-.024)/.058)
            impulse+=tail*.030
            wet[:,ear]+=fftconvolve(dry[:,side],impulse.astype('float32'))[:len(dry)]
    return wet

def render(start,end,take=None, gain=None):
    N=round(RATE*(end-start))
    dry=np.zeros((N,2),dtype=np.float32)
    send=np.zeros_like(dry)
    for note in EVENTS:
        if take is not None and note.instr not in take: continue
        if note.time>=end or note.time+note.dur+2.4<start:continue
        y=SYNTH[note.instr](note,np.random.default_rng(note.seed))
        # Pan with small interaural delay. Keep lower notes stable in mono.
        pan=note.pan
        lag=round(.000415*abs(pan)*RATE)
        for side,position in [(0,-1),(1,1)]:
            p=round((note.time-start)*RATE)+(lag if pan*position<0 else 0)
            p0=max(0,p); p1=min(p+len(y),N)
            if p0>=p1: continue
            chan=(note.amp*math.sqrt((1+position*pan)/2.))*y[p0-p:p1-p]
            dry[p0:p1,side]+=chan
            send[p0:p1,side]+=chan*note.send
    out=dry+room(send)
    del send,dry
    for ch in (0,1):
        y=filt(out[:,ch],35,'highpass')
        # Broad drawing-room warmth and a small amount of high air.
        y-=.085*filt(y,[180,417],'bandpass')
        y+=.064*filt(y,4890,'highpass')
        out[:,ch]=y
    # Use the same desk gain for the whole print and all partial auditions.
    # If several strong attacks coincide, make a small, smooth stereo ride
    # around that transient, retaining the headroom of the earlier cut.
    if gain is None:
        gain=.352
    out*=gain
    out=np.tanh(1.095*out)*.921
    peaks=np.max(np.abs(out),axis=1)
    hot=maximum_filter1d(peaks,2*round(.068*RATE)+1)
    if np.max(hot)>.554:
        trim=.554/np.maximum(.554,hot)
        for window in (.047,.044,.034):
            trim=uniform_filter1d(trim,round(window*RATE))
        out*=trim[:,None]
    # Leave a clean lead-in and tail.
    n=min(int(.025*RATE),N)
    out[:n]*=s_curve(np.arange(n)/n)[:,None]
    n=min(int((.59 if end==DURATION else .07)*RATE),N)
    out[-n:]*=s_curve(np.arange(n)[::-1]/n)[:,None]
    peak=float(np.max(np.abs(out)))
    rms=float(np.sqrt(np.mean(out*out)))
    if not np.isfinite(peak): raise ValueError("Invalid audio samples")
    print(f"Score: {len(EVENTS)} notes  Gain: {gain:.5f}  "
          f"Peak: {20*math.log10(peak+1e-12):.2f} dBFS  RMS: {20*math.log10(rms+1e-12):.2f} dBFS")
    return out

def write(filename,audio):
    filename.parent.mkdir(exist_ok=True,parents=True)
    with wave.open(str(filename),'wb') as w:
        w.setnchannels(2)
        w.setframerate(RATE)
        w.setsampwidth(3)
        rng=np.random.default_rng(SEED)
        for start in range(0,len(audio),RATE):
            x=audio[start:start+RATE].ravel().astype('float64')
            q=np.rint(x*8388607 + (rng.random(x.size)-rng.random(x.size)))
            w.writeframes(q.astype('<i4').view('u1').reshape(-1,4)[:,:3].tobytes())
