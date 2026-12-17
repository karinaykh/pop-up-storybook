"""Synthesised textures for a paper stage. Timing comes from the new story."""
from pathlib import Path
from functools import lru_cache
import argparse
import wave
import zlib

import numpy as np
from scipy.signal import butter, sosfilt, iirpeak, lfilter, oaconvolve
from scipy.interpolate import PchipInterpolator

SR, LENGTH = 48_000, 90.0
N = int(SR*LENGTH)
TAU = 2*np.pi
A4 = 441.5
OUT = Path(__file__).resolve().parents[1]/'work'/'foley.wav'

# Only the binding has a preset. Add per-film family offsets in dB here.
TRIM = {'book': -.65}

def db(v):
    return 10**(v*.05)

def time(duration):
    return np.arange(round(SR*duration),dtype=np.float64)/SR

def smooth(u):
    u=np.clip(u,0,1)
    return u*u*(3-2*u)

def bell(t,c,w):
    return np.exp(-.5*((t-c)/w)**2)

def soft(t,a,b):
    return smooth(t/a)*smooth((t[-1]-t)/b)

def unit(v):
    return v/np.sqrt(np.mean(v*v)+1e-15)

def tone(f):
    return np.sin(TAU/SR*np.cumsum(f))

def hz(midi):
    return A4*2**((midi-69)/12)

@lru_cache(maxsize=140)
def filt(lo,hi,order):
    return butter(order,[lo,hi],btype='bandpass',output='sos',fs=SR)

def band(v,lo,hi,order=2):
    return sosfilt(filt(lo,hi,order),v)

def ring(v,f,q):
    return lfilter(*iirpeak(f,q,SR),v)

def stamp(y,offset,v):
    j=round(offset*SR)
    a=max(0,j);b=min(len(y),j+len(v))
    if b>a:y[a:b]+=v[a-j:b-j]

def focus(y,window=.038):
    """Loudest short window, preserving the difference between taps and beds."""
    n=round(window*SR)
    if len(y)<n:return np.sqrt(np.sum(y*y)/n)
    u=np.cumsum(np.r_[0,y*y],dtype=np.float64)
    return np.sqrt(max(1e-17,np.max(u[n:]-u[:-n])/n))

def rms_db(x):
    return 10*np.log10(np.mean(x*x)+1e-15)

class Foley:
    def __init__(self,solo=()):
        self.dry=np.zeros((N,2),dtype=np.float32)
        self.send=np.zeros_like(self.dry)
        self.solo=set(solo)
        self.events=0
    def group(self,family,key):
        self.family=family
        self.r=np.random.default_rng(zlib.crc32(('vellum.'+key).encode()))
        return self

    def emit(self,when,y,level,pan=0,space=.23):
        if self.solo and self.family not in self.solo:return
        v=np.array(y,dtype=np.float64,copy=True)
        if not np.all(np.isfinite(v)):raise ValueError(self.family)
        k=min(round(.0028*SR),len(v)//4)
        v[:k]*=smooth(np.linspace(0,1,k))**.61
        v[-k:]*=smooth(np.linspace(1,0,k))
        amp=db(level+TRIM.get(self.family, 0.0))/(focus(v)+1e-13)
        # Reserve extra headroom for the pinprick attacks.
        v*=min(amp,.281/(np.max(np.abs(v))+1e-13))
        v=.32*np.tanh(v/.32)
        # Many gestures travel between the leaves instead of staying centre.
        pos=pan if np.isscalar(pan) else np.interp(np.linspace(0,1,len(v)),np.linspace(0,1,len(pan)),pan)
        mid=pan if np.isscalar(pan) else 0.
        for ear,direction in enumerate((-1,1)):
            delay=.00032*max(0,-mid*direction)
            ear_sig=v*np.sqrt(1+direction*pos*.91)
            stamp(self.dry[:,ear],when+delay,ear_sig)
            stamp(self.send[:,ear],when+delay,ear_sig*space)
        self.events+=1

    def air(self,t,lo,hi):
        return unit(band(self.r.normal(size=len(t)),lo,hi))

    def flutter(self,t,rate):
        # Random slow and fast pressure variations of a hand on the page.
        k=max(3,round(t[-1]*rate)+1)
        return np.interp(t,np.linspace(0,t[-1],k),self.r.uniform(.15,1,k))

    def ticks(self,t,density):
        # Sparse fibre ruptures. A second, much softer crack often follows.
        n=round(t[-1]*density)+1
        pos=self.r.integers(0,len(t),n)
        v=np.zeros_like(t)
        g=self.r.choice([-1.,1.],n)*self.r.uniform(.15,1,n)**1.7
        np.add.at(v,pos,g)
        lag=self.r.integers(9,91,n)
        np.add.at(v,np.minimum(pos+lag,len(t)-1),-.32*g)
        return v

    def friction(self,dur,scale=1,edge=.5):
        """Dynamic paper surface. Different contact widths excite different
        parts of the sheet. The scattered fibres aren't a uniform hiss."""
        t=time(dur);q=t/dur
        r=self.r
        grit=self.ticks(t,2630*scale)
        low=self.air(t,184*scale,871*scale)
        mid=self.air(t,691*scale,2605*scale)
        high=self.air(t,2670*scale,min(15300,8160*scale))
        scratch=unit(band(grit,720*scale,min(13700,6390*scale)))
        chaff=unit(ring(grit,1151*scale,2.45))+.64*unit(ring(grit,3442*scale,3.2))
        drag=self.flutter(t,34)*.41+self.flutter(t,97)*.26+.35
        out=low*(1.03-.26*q)+mid*(.39+.42*q)
        out+=high*(.17+.32*edge)+edge*.55*scratch+.28*chaff
        return unit(out*drag)*soft(t,min(dur*.14,.023),min(.047,dur*.26))

    def fracture(self,size=1,reverse=False):
        """A small crease opening up, with a few separate ridges of sound."""
        t=time(.143*size);q=t/size
        flakes=self.ticks(t,2740/size)
        v=unit(band(flakes,981,8316))*.47
        v+=unit(ring(flakes,1298/size,3.1))*.65+unit(ring(flakes,377/size,2.3))
        env=bell(q,.025,.007)+.69*bell(q,.042,.004)+.33*bell(q,.061,.014)
        env+=.17*bell(q,.101,.011)
        v*=env
        v+=.86*bell(q,.031,.009)*tone(524/size+327/size*np.exp(-q/.015))
        return v[::-1] if reverse else v

    def knock(self,size=1,hard=.5,weight=.63):
        """Two surfaces meet and bounce. Modal taps, a soft box below them
        and the very short contact sound are independently controllable."""
        t=time(.304*size)
        q=t/size
        v=np.zeros_like(t)
        for freq,level,decay in [(143,weight,.047),(247,.8*weight,.039),
                (459,.53,.027),(801,.39,.018),(1492,hard*.54,.015),
                (2621,hard*.35,.008)]:
            f=freq*self.r.uniform(.944,1.062)
            v+=level*tone(f/size*(1+.16*np.exp(-q/.0044)))*np.exp(-q/decay)
        v+=self.air(t,174,915)*np.exp(-q/.019)*.37
        v+=self.air(t,1270,8760)*np.exp(-q/.009)*hard*1.17
        v+=self.air(t,870,6780)*bell(q,.015,.0015)*hard*.41
        return v*soft(q,.001,.036)

    def snap(self,size=1):
        # Stiffer stock springs from a bent curve into a flat sheet.
        t=time(.245*size);q=t/size
        flex=150+335*np.exp(-q/.023)+55*np.exp(-q/.059)*np.sin(141*q)
        v=tone(flex/size)*np.exp(-q/.041)*.98
        v+=tone(1.78*flex/size)*np.exp(-q/.029)*.52
        v+=self.air(t,95,638)*np.exp(-q/.034)
        v+=self.air(t,621,3100)*np.exp(-q/.022)*.77
        v+=self.air(t,3019,10690)*np.exp(-q/.012)*.52
        stamp(v,.008*size,self.fracture(size*.78)*.75)
        return v*soft(q,.002,.033)

    def skim(self,dur,scale=1,edge=.51):
        """Edge of a leaf passing close by. The body of the moving air peaks
        first, then the stiff edge bends and springs back, then the fibres."""
        t=time(dur);u=t/dur
        sheet=self.friction(dur,scale,edge)
        passing=self.air(t,86,397)*bell(u,.38,.141)
        v=.78*passing+sheet*(.13+.83*bell(u,.51,.191)+.58*bell(u,.704,.041))
        # Fine irregular flutter at the leading edge of the paper.
        drum=139+206*bell(u,.50,.19)+62*np.sin(21*u)*bell(u,.56,.2)
        v+=.39*tone(drum*scale)*bell(u,.497,.128)*self.flutter(t,46)
        for i in range(6):
            off=self.r.uniform(.27,.75)
            wt=self.r.uniform(.09,.33)
            v+=wt*self.air(t,644,6828)*bell(u,off,self.r.uniform(.004,.032))
        return v*soft(u,.09,.22)

    def leaf(self,dur,scale=1,thick=0):
        """A bending sheet acts as a small and continually changing resonator.
        The unrestrained area first shrinks and then grows, shifting the broad
        bands. The release of a curled corner sends a ripple along the edge."""
        t=time(dur);u=t/dur
        r=self.r
        roll=.43+r.uniform(-.052,.075)
        y=r.normal(size=len(t))+.16*unit(self.ticks(t,4300))
        scrape=self.friction(dur,scale,.37)
        drift=.16*unit(band(r.normal(size=len(t)),9,26))
        ribbon=2.66*bell(u,roll,.204)+.43*bell(u,.82,.062)+drift+.5-thick*.28
        body=np.zeros_like(t)
        for n,base in enumerate([132,207,338,548,847,1380]):
            bandweight=bell(ribbon,n,.79)
            mode=unit(ring(y,base*scale,2.15+n*.44))
            edge=unit(ring(y,base*scale*1.89,2.95+n*.28))
            body+=bandweight*(mode+.32*edge)
        # A brief, pitched flex lives under the brush sound, never above it.
        crack=bell(u,roll+.04,.094)
        ripple=tone(scale*(154+216*bell(u,roll,.17)+38*np.sin(17*u)))
        high=self.air(t,3004,8661)
        out=body*(.71+.17*thick)+ripple*crack*.37
        out+=scrape*(.46+.25*bell(u,.67,.19))
        out+=high*(.054+.15*crack)
        out*=.39*bell(u,.24,.155)+.85*bell(u,roll,.12)+.48*bell(u,.65,.19)
        out*=.92+.13*self.flutter(t,19)
        return out*soft(u,.18,.31)

    def turn(self,c,lo,hi,index,level):
        # The fingertip at the right, the high curl of the page, a lower
        # settling note over the left leaf. No two sheets have the same weight.
        d=hi-lo;start=c+lo
        w=[1.01,.88,1.14,.81,1.08,.92][index]
        r=self.r
        def at(f):return start+d*f
        lift=[.111,.076,.163,.038,.143,.085][index]
        land=[.75,.789,.707,.759,.804,.767][index]
        degree=[.27,.86,.06,.42,.72,.39][index]
        self.emit(at(lift*.13),self.friction(.174*d,w,.7),level-9,.48,.14)
        self.emit(at(lift*.74),self.fracture(.75/w),level-6.35,.54,.22)
        if index in (0,3,5):
            self.emit(at(lift+.041),self.fracture(.6/w,True),level-9.3,.41,.2)
        dur=(land-lift+.125)*d
        self.emit(at(lift),self.leaf(dur,w,degree),level,[.44,.35,.1,-.23,-.46],.29)
        self.emit(at(lift+.096),self.skim(.617*dur,1.18*w,.42),level-7.9,[.28,.18,-.46],.24)
        # Along the bending spine a few small zones suddenly yield.
        for u in [.265,.486,.578,.707]:
            x=u+r.uniform(-.048,.038)
            self.emit(at(x),self.fracture(r.uniform(.39,.71)/w),level+r.uniform(-9,-5.8),
                      .56-1.21*x,.15)
        self.emit(at(.482+.059*degree),self.snap(.87/w),level-3.2,-.08,.27)
        if index in (1,2,4):
            self.emit(at(land-.092),self.fracture(1.01/w),level-6.72,-.3,.23)
        self.emit(at(land),self.snap(1.09/w),level+.52,-.44,.33)
        self.emit(at(land+.018),self.knock(1.08,.14,.96),level+.52,-.33,.27)
        for k in range(2+index%2):
            self.emit(at(land+.041+.036*k),self.fracture(.79-.12*k),level-6.4-2.75*k,
                      -.38-.09*k,.2)
        self.emit(at(land+.039),self.friction(.155*d,.82,.41),level-10.8,[-.36,-.58],.14)

    def gear(self,scale=1,metal=True):
        t=time(.159*scale);q=t/scale
        v=np.zeros_like(q)
        tones=([(911,.57,.012),(1839,.59,.009),(2977,.36,.021),(4963,.27,.013)]
               if metal else [(510,.74,.011),(832,.91,.013),(1406,.49,.009),(2262,.27,.011)])
        for f,w,k in tones:
            v+=w*np.cos(TAU*q*f*self.r.uniform(.94,1.052))*np.exp(-q/k)
        v+=1.02*self.air(t,768,9452)*np.exp(-q/.0071)
        v+=.36*self.air(t,512,5722)*bell(q,.0092,.00132)
        return v*soft(q,.0008,.012)

    def hinge(self,dur,f0):
        t=time(dur);u=t/dur
        # Grain of wood catching against a rotating pin, not a pure glissando.
        jitter=unit(band(self.r.normal(size=len(t)),6,65))
        slips=self.flutter(t,54)
        f=f0*(.77+.43*bell(u,.33,.19)-.12*bell(u,.78,.12)+.035*jitter)
        phase=TAU/SR*np.cumsum(f)
        v=np.sin(phase)+.36*np.sin(2.025*phase)+.12*np.sin(3.008*phase)
        v=v*(.1+slips**2)+.39*self.air(t,412,2370)
        v*=bell(u,.28,.16)+.43*bell(u,.73,.14)
        return v*soft(u,.14,.23)

    def bookcloth(self,dur):
        t=time(dur);q=t/dur
        v=self.air(t,130,674)+.52*self.air(t,800,2660)+.25*self.air(t,1763,5570)
        v*=self.flutter(t,22)*.51+.52
        v*=.66*bell(q,.34,.168)+.88*bell(q,.69,.137)
        return v*soft(q,.14,.24)

    def spring(self,f,duration=.22,down=False):
        t=time(duration);u=t/duration
        # A cantilever tab. Its quick oscillation settles as the paper opens.
        bend=(.71*np.exp(-u/.142) if down else -.51*np.exp(-u/.104))
        freq=f*(1+bend+.112*np.exp(-u/.27)*np.sin(36*u))
        v=tone(freq)*np.exp(-u/.16)+tone(2.47*freq)*np.exp(-u/.104)*.43
        v+=.47*self.air(t,476,6120)*np.exp(-u/.076)
        return v*soft(u,.007,.12)

    def binding(self,start,end,closing=False):
        dur=end-start
        side=-1 if closing else 1
        def at(f):return start+f*dur
        self.emit(at(.0),self.fracture(1.27),-34.3,side*.49,.14)
        self.emit(at(.042),self.bookcloth(dur*.885),-29.5,[.39*side,-.4*side],.35)
        self.emit(at(.113),self.hinge(.54*dur,247 if closing else 326),-35.6,.07,.38)
        self.emit(at(.186),self.leaf(.69*dur,.737,.95),-27.8,[.46*side,-.36*side],.32)
        for j in range(11):
            x=.24+j*.042+self.r.uniform(-.011,.009)
            self.emit(at(x),self.fracture(self.r.uniform(.53,1.05)),
                     -39.2+4.7*np.sin(j*.29),(.5-x)*2*side,.2)
        self.emit(at(.716),self.snap(1.26),-29.2,-.26*side,.31)
        if closing:
            self.emit(at(.846),self.knock(1.47,.18,1.08),-23.1,-.08,.42)
            self.emit(at(.859),self.snap(1.22),-25.4,.16,.29)
            self.emit(at(.924),self.knock(.81,.23,.57),-34.1,.12,.24)
        else:
            self.emit(at(.823),self.knock(1.33,.26,.92),-25.2,-.25,.36)
            self.emit(at(.866),self.fracture(1.24),-31.1,-.37,.23)
        self.emit(at(.869),self.bookcloth(.22),-38.4,-.31*side,.13)

    def popups(self,c,low,high,index):
        # Brief cardstock doublets with different voicings on each spread.
        bases=[370,431,353,249,332,296,442]
        trim=[0,-.53,-1.3,-2.3,-3.9,-3,-2.2][index]
        where=[-.18,.19,-.31,.25,-.09,.37,-.24][index]
        for i,off in enumerate([[.01,.51,.92],[.08,.43,.86],[.03,.68],[.23,.67],
                                [.23,.71],[.12,.75],[.03,.39,.92]][index]):
            start=c+low+off*(high-low);pan=where*(-1)**i
            amt=-31.4+trim-1.17*i
            self.emit(start-.017,self.fracture(.89-i*.097),amt-.3,pan,.16)
            self.emit(start+.041,self.spring(bases[index]*(1+.29*i),.216,i%2==0),
                       amt-.12,pan,.24)
            self.emit(start+.057,self.knock(.63,.29,.72),amt-1.7,pan,.27)

    def voice(self,f0,dur,shape):
        # Each gesture pairs a pitch contour with a breath envelope.
        # Both curves share the same eight points in time.
        t=time(dur);u=t/dur
        forms={
            'scoop': ([.66,.79,1,1.067,1.029,.92,.89,.77],
                      [0,.68,.98,.92,.89,.55,.18,0]),
            'question': ([.89,.76,.72,.85,1.04,1.13,1.17,1.04],
                         [0,.85,.68,.38,.83,1,.59,0]),
            'proud': ([.71,.99,1.07,1.024,1.11,1.1,.77,.69],
                      [0,.96,.78,.49,.91,1,.52,0]),
            'oops': ([1.06,.99,.94,.79,.73,.71,.68,.59],
                     [0,.92,1,.78,.87,.55,.17,0]),
            'sigh': ([.61,.83,.89,.87,.8,.69,.59,.5],
                     [0,.66,.91,1,.76,.57,.33,0])
        }
        f,a=forms[shape]
        keys=[0,.105,.235,.38,.54,.695,.865,1]
        pitch=PchipInterpolator(keys,f)(u)
        breath=PchipInterpolator(keys,a)(u)
        wobble=bell(u,.67,.17)
        trem=np.sin(TAU*(24*t+16*t*t+.033*np.sin(146*t)))
        pitch*=1+(.007+.028*wobble)*trem
        breath*=1+.19*wobble*trem
        pitch+=.0057*unit(band(self.r.normal(size=len(t)),15,114))
        phase=TAU/SR*np.cumsum(f0*pitch)
        v=np.sin(phase+.22*np.sin(phase+.13))
        v+=.089*np.sin(2*phase+.09)+.033*np.sin(3*phase-.45)
        v+=.022*self.air(t,922,3704)+.028*self.air(t,1852,6240)
        v*=breath
        v+=.097*bell(u,.12,.097)*self.air(t,1442,4920)
        return v*soft(t,.006,.012)

    def say(self,at,n,dur,kind,lev,pan,tick=True):
        if tick:self.emit(at-.018,self.gear(.64,False),lev-14.4,pan,.13)
        self.emit(at,self.voice(hz(n),dur,kind),lev,pan,.46)
