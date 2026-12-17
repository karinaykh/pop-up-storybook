"""The Bullrush Two-Step. The band takes its cue from the dancer."""
import json
from pathlib import Path
import numpy as np
from src import score as music
from movie import foley as fx

# Preserve the balance between stage effects and instruments in this edition.
fx.TRIM['stage'] = -.9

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
    conduct(plan,desk)
    base=music.render(0,length)
    summed=base+desk.dry+music.room(desk.send)*.53
    tail=round(fx.SR*min(length*.1,.46))
    summed[-tail:]*=np.linspace(1,0,tail)[:,None]
    assert np.isfinite(summed).all() and np.max(np.abs(summed))>.01
    out=np.tanh(1.28*summed)*.86
    music.write(Path(dest),out)
    print('Synchronized',desk.events,'paper and hinge sound events')


def conduct(plan,desk):
    cue=json.loads((Path(__file__).parent/'movie'/'cues.json').read_text())
    ready=plan['spreads'][0]['ready']
    def time(f):return (ready+f)/24
    def note(f,ins,n,d=5,a=.33,**kwargs):music.play(time(f),ins,n,d/24,a,**kwargs)
    def line(instrument,onsets,notes,dur=5,gain=.33,**kwargs):
        for j,(f,n) in enumerate(zip(onsets,notes.split(),strict=True)):
            length=dur[j] if isinstance(dur,list) else dur
            note(f,instrument,n,length,gain*(1 if j%2==0 else .86),**kwargs)
    def stab(f,chord,amp=.22,ins='piz',d=5):
        for j,n in enumerate(chord.split()):note(f+j*.21,ins,n,d,amp/(1+j*.08))
    def skip(f,root,fifth,chord,v=.32):
        note(f,'cb',root,8,v)
        note(f+24,'paz',fifth,8,v)
        for offset in [13,36]:stab(f+offset,chord,v*.72)
    # Pickup. A little lopsided hat-tip in F major, left uncompleted.
    line('cl',[-92,-84,-80,-72,-63],'A4 C5 D5 A4 G4',[5,3,5,6,8],.36)
    note(-92,'cb','F2',10,.37)
    stab(-80,'A3 C4 F4')
    note(-69,'paz','C3',9,.39)
    note(-62,'mar','G4',7,.31)
    line('hp',[-35,-31,-27,-21,-15,-10],'C4 E4 G4 Bb4 C5 E5',7,.29)
    # The three lily pads answer the descending count-in.
    skip(0,'F2','C3','A3 C4 F4')
    line('bn',[0,12,24],'F3 C4 A3',[6,6,7],.38)
    line('mar',[3,15,27],'A4 F4 C5',4,.27)
    line('pic',[34,40,48],'C6 D6 A5',[4,4,8],.29)
    # Fable counts a landing. Two even bars lead to the unexpected beat.
    skip(54,'G2','D3','Bb3 D4 F4')
    line('mar',list(range(57,100,6)),'G4 Bb4 D5 F5 E5 D5 C5 Bb4',4,.32,pan=-.29)
    line('bn',[54,71,82,95,111],'G3 D4 E4 G4 C4',[9,6,10,6,5],.27)
    note(102,'cb','C3',11,.38)
    stab(116,'Bb3 E4 G4',.32,'pf')
    note(123,'bn','E3',8,.32,bend=-2.2)
    # Neon rushes both pickups before the downbeat.
    skip(132,'F2','C3','A3 D4 F4',.35)
    for f,notes in [(136,'A4 C5 D5 F5 A5'),(165,'Bb5 G5 E5 D5 Bb4')]:
        line('cl',[f,f+3,f+6,f+9,f+12],notes,3,.29)
    stab(153,'C4 F4 A4',.24,'mar')
    stab(182,'D4 G4 Bb4',.24,'mar')
    note(191,'bn','G3',7,.31,bend=-1.72)
    # Astra changes the end of the phrase with each reversal.
    skip(204,'Bb2','F3','Bb3 D4 F4')
    skip(252,'G2','C3','Bb3 E4 G4')
    line('piz',[205,212,217,224,231,237],'D4 F4 Bb4 A4 F4 D4',4,.37,pan=.32)
    line('cl',[237,243,248,253,259,265,270,277,282],'D5 F5 E5 C5 A4 C5 D5 E5 G5',[4,3,3,5,5,4,4,4,7],.33,pan=.24)
    # A breath before the collision. Everyone plays at once.
    line('cb',[292,300,308],'C3 C3 C3',4,.36)
    line('mar',[293,301,309],'G4 Bb4 C5',4,.31)
    for f,ins,n in [(314,'bn','C4'),(316,'cl','E4'),(318,'pic','G5')]:note(f,ins,n,6,.36)
    stab(324,'C3 E4 Bb4 D5',.31,'pf',6)
    line('piz',[326,329,332,335,338,341,344],'E4 F4 G4 Bb4 A4 G4 C5',4,.31)
    note(351,'bn','C3',6,.32)
    note(357,'cel','A5',10,.33)
    # The first two shoes sound alone. Their tempo belongs to the reprise.
    skip(414,'F2','A2','A3 C4 F4',.36)
    line('pf',[414,420,426,434,438,442,446,451,456],'A4 C5 D5 A4 G4 A4 Bb4 C5 E5',5,.30)
    line('cl',[414,426,438,450,462,468,474],'A4 D5 G4 C5 A4 C5 D5',[5,6,6,7,4,5,7],.31)
    note(462,'cb','C3',9,.37)
    stab(474,'Bb3 E4 G4 C5',.24,'pf',6)
    for f,n in [(478,'C5'),(481,'E5'),(483,'G5')]:note(f,'pic',n,4,.26)
    note(486,'cb','F2',14,.4)
    stab(486,'F3 A3 C4 F4',.27,'pf',10)
    note(486,'glo','F5',6,.3)
    line('bn',[497,506,516],'C4 A3 F3',[7,5,10],.34)
    line('hp',[522,528,536,543],'F4 A4 C5 F5',12,.24)
    # Closing cover completes the pickup with the cadence. Ring out, then stop.
    shut=plan['close']+plan['shut']-ready
    line('cl',[shut-3,shut+5,shut+9,shut+17,shut+25,shut+33],
         'A4 C5 D5 A4 G4 F4',[5,3,5,6,5,10],.35)
    note(shut-3,'cb','F2',11,.32)
    stab(shut+9,'C3 Bb3 E4 G4',.21)
    stab(shut+33,'F3 A3 C4 F4',.25,'pf',13)
    note(shut+33,'cel','F5',12,.28)

    # Air, a sticky pluck and the two distinct surfaces of each tiny tap shoe.
    d=desk.group('stage','bullrushes')
    for f,pan in [(42,-.39),(111,.09),(149,-.24),(177,.27),(231,.26),(246,-.19),(261,.27),(272,-.09),(317,.14)]:
        t=fx.time(.32)
        fundamental=191+35*np.sin(20*t)+43*t+9*np.sin(101*t)
        sound=(fx.tone(fundamental)+.32*fx.tone(2*fundamental)+.12*d.air(t,400,1710))*fx.bell(t,.146,.067)
        d.emit(time(f-2),sound,-35.8,[-pan,pan],.11)
    for f,p in [(112,-.18),(150,.13),(179,-.28),(222,.29),(237,.21),(254,.05),(270,.28),(319,-.35),(321,.05),(323,.4)]:
        t=fx.time(.24);k=.058 if f<310 else .047
        v=fx.tone(163+375*np.exp(-t/k)+49*np.sin(79*t))*np.exp(-t/.072)
        v+=d.air(t,420,2960)*fx.bell(t,.025,.026)*.42
        d.emit(time(f),v,-25.4 if f<310 else -28,p,.17)
    d.emit(time(351),d.snap(.84),-21.3,.15,.15)
    d.emit(time(376),d.knock(.87,.45,.88),-21.4,.1,.26)
    for j,(f,s) in enumerate(cue['taps']):
        # An alloy click over the wooden body, with a second tap on heel falls.
        scale=([.74,.62][s==1])*d.r.uniform(.96,1.04)
        t=fx.time(.098)
        alloy=fx.tone((3140+s*390)*(1+.041*np.exp(-t*210)))*np.exp(-t*82)
        v=d.knock(scale,1.31,.56)
        v[:len(t)]+=alloy*.67
        d.emit(time(f),v,-19.5 if s==0 else -21.1,.12+.13*s,.38)
        if j in [1,4,10,14]:d.emit(time(f)+.039,d.knock(.46,1.6,.22),-29,.1,.22)
