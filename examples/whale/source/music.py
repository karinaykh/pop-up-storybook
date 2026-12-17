"""A two-note call and a held, rising third note. A music box answers in harmony."""
import json
from pathlib import Path
import numpy as np
from src import score as music
from movie import foley as fx

def sound(plan,dest):
    fps=plan['fps']
    length=plan['count']/fps
    music.DURATION=fx.LENGTH=length
    fx.N=round(length*fx.SR)
    music.EVENTS.clear()
    music.R=np.random.default_rng(music.SEED)
    desk=fx.Foley()
    desk.group('book','open').binding(plan['lead']/fps,(plan['lead']+plan['hinge'])/fps)
    half=plan['turnFrames']/2
    for i,n in enumerate(plan['turns']):
        desk.group('book','leaf'+str(i)).turn(n/fps,-half/fps,half/fps,i%6,-24.6)
    for i,p in enumerate(plan['spreads']):
        desk.group('book',p['name']).popups(p['start']/fps,0,(p['ready']-p['start'])/fps,i%7)
    desk.group('book','close').binding(plan['close']/fps,(plan['close']+plan['shut'])/fps,True)
    duet(plan,desk)
    base=music.render(0,length)
    summed=base+desk.dry+music.room(desk.send)*.53
    tail=round(fx.SR*min(length*.1,.46))
    summed[-tail:]*=np.linspace(1,0,tail)[:,None]
    assert np.isfinite(summed).all() and np.max(np.abs(summed))>.01
    out=np.tanh(1.28*summed)*.86
    music.write(Path(dest),out)
    print('Synchronized',desk.events,'paper and hinge sound events')

def songbird(n,r):
    """A soft, rounded call with lip bends on each attack and just a little upper air."""
    t=music.unit(n.dur+.19)
    L=n.dur
    M=music.s_curve
    long=L>.8
    f=music.hz(n.midi)
    vib=(.003+.0018*M((t-.2)/.5))*np.sin(2*np.pi*4.81*t)
    scoot=-.083*np.exp(-t/.053)+.003*np.sin(2*np.pi*.85*t)
    pitch=f*(1+vib+scoot-.019*M((t-L+.08)/.16))
    v=np.cumsum(pitch)*music.TAU/music.RATE
    env=M(t/(.084 if long else .049))*M((L+.12-t)/(.34 if long else .108))
    env*=.97+.08*np.sin(2*np.pi*.6*t)
    ripple=music.air(r,t,1270,4700)
    return env*(.87*np.sin(v)+.25*np.sin(2*v+.27)+.089*np.sin(3*v)+.021*np.sin(5*v)+.013*ripple)

def duet(plan,desk):
    music.STAGE['oo']=(.98,-.27,.61,.0,.0)
    music.SYNTH['oo']=songbird
    cues=json.loads(Path(__file__).with_name('tune.json').read_text())
    n=music.play
    intro,box,answer=[s['ready']/plan['fps'] for s in plan['spreads']]
    def harp(when,notes,step=.25,volume=.17):
        music.broken(when,'hp',notes,step,.94,volume,.953,pan=-.11)
    def bed(when,pitch,d=2.32,g=.12):
        n(when,'glass',pitch,d,g,pan=.15,send=.64,attack=.78)
    def taps(t,pitches,pan,vol):
        for j,pitch in enumerate(pitches):
            n(t+.5*j,'cel',pitch,[.22,.22,1.54][j],vol,pan=pan,precise=True)
            n(t+.5*j,'glo',music.pitch(pitch)+12,[.18,.18,1.38][j],vol*.41,pan=pan,precise=True)
    def call(t,pitches=('D4','F#4','A4'),volume=.59):
        for j,pitch in enumerate(pitches):
            n(t+.5*j,'oo',pitch,[.22,.22,1.61][j],volume*([1,.94,.90][j]),precise=True)
    # The cover echoes only the tail of the tune, like a slowly wound spring.
    harp(.18,'D3 A3 D4 E4 F#4',.205,.31)
    music.line('cel',.32,(.47,'A4',1.52),(1.49,'E5',.53),(2.18,'F#5',1.34),(3.55,'B4',.61))
    bed(.18,'A3',3.5,.135);bed(.59,'E5',2.18,.053)
    n(2.22,'pf','D3',1.72,.21)
    harp(intro-.7,'G3 B3 D4 A4',.27,.22)
    bed(intro-.25,'D4',3.3,.105)
    for t in cues['solo']:call(intro+t)
    n(intro+3,'vc','D3',2.57,.115,attack=.61,swell=.22)
    # An unanswered gesture and a space where an answering voice could have been.
    harp(intro+4.87,'B3 A4 F#4 D4',.34,.26)
    music.line('pf',.24,(intro+6.46,'G3',1.75),(intro+6.69,'B3',1.19),(intro+7.12,'E4',.81))
    n(intro+7.2,'glass','E5',1.33,.11,pan=.51)
    n(intro+9.12,'hp','A3',1.14,.17)
    # A small travelling paper movie opens. The keyboard listens twice.
    harp(box-.98,'A2 E3 C#4 E4',.26,.265)
    bed(box-.45,'F#4',4.24,.099)
    for j,key in enumerate(('A4','B4','D5')):
        n(box+1.23+j*.232,'cel',key,.92,.29,pan=-.25+j*.29)
    n(box+3.76,'pf','G3',1.33,.26)
    music.line('hp',.212,(box+4.11,'B3',.72),(box+4.57,'D4',.61),(box+5.34,'E4',1.34))
    bed(box+5.31,'A3',6.25,.079)
    for t in cues['recording']:
        call(box+t,volume=.513)
    n(box+13.6,'glass','A4',1.05,.096,pan=.39)
    # A paper roll ticks as it unwinds. Its instructions take on the rhythm of Pip's call.
    harp(box+14.49,'B2 F#3 B3 D4 A4',.28,.228)
    desk.group('book','roll')
    d=3.05
    q=fx.time(d)
    desk.emit(box+15.77,desk.friction(d,1.04,.58)*np.sin(q/d*np.pi),-37.6,.31,.31)
    for j in range(10):
        n(box+15.94+.22*j,'block','D5' if j%3 else 'A4',.03,.063,pan=.31,precise=True)
    taps(box+cues['box'][0],('D5','F#5'),.35,.33)
    n(box+cues['box'][2],'fl','A4',1.24,.21,pan=.31,attack=.12)
    harp(box+19.19,'E4 D4 B3 G3',.34,.205)
    bed(box+19.57,'D4',2.44,.085)
    # Turning the page starts the machine. The upper voice is initially alone.
    harp(answer-.79,'A2 E3 A3',.34,.255)
    bed(answer-.36,'E4',1.66,.081)
    for t in cues['reply']:
        taps(answer+t,('D5','F#5'),.39,.552)
        n(answer+t+1,'fl','A4',1.75,.425,pan=.39,attack=.12,swell=.29)
    harp(answer+3.64,'D3 A3 D4 F#4 A4 D5 F#5 A5',.157,.202)
    n(answer+4.3,'glass','F#4',1.6,.17)
    n(answer+5.56,'pf','B3',.85,.18)
    # Two distinct voices share the rhythm, with different pitches on each repetition.
    for k,t in enumerate(cues['both']):
        start=answer+t
        call(start,('D4','F#4','A4') if not k else ('A3','D4','F#4'),volume=.468)
        notes=('B4','D5','F#5') if not k else ('F#4','A4','D5')
        taps(start,notes,.29,.408)
        n(start+1,'fl',notes[2],1.59,.195,attack=.127,pan=.36)
        n(start,'vc','B2' if not k else 'D3',3.2,.11,attack=.503)
        bed(start+.24,'D4' if not k else 'A3',3.03,.12)
        harp(start+1.58,'B2 F#3 D4 F#4' if not k else 'D3 A3 D4 F#4',.25,.21)
        if not k:harp(start+3.03,'A4 G4 E4 B3',.29,.226)
    n(answer+14.97,'pf','D3',2.34,.24)
    n(answer+15.32,'pf','A3',2.26,.197)
    n(answer+15.84,'cel','D5',1.45,.295)
    bed(answer+15.1,'A4',1.96,.11)
    # A last turn of the brass key, then the cover settles.
    close=plan['close']/plan['fps']
    harp(close-.19,'F#4 E4 A3',.31,.177)
    n(close+.99,'hp','D3',1.34,.182)
    n(close+1.18,'cel','D5',1.16,.252)
