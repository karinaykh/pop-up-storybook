"""A Bouquet for Rain. An original score for paper, clarinet and tuned raindrops."""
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
    spring(plan,desk)
    base=music.render(0,length)
    summed=base+desk.dry+music.room(desk.send)*.53
    tail=round(fx.SR*min(length*.1,.46))
    summed[-tail:]*=np.linspace(1,0,tail)[:,None]
    assert np.isfinite(summed).all() and np.max(np.abs(summed))>.01
    out=np.tanh(1.28*summed)*.86
    music.write(Path(dest),out)
    print('Synchronized',desk.events,'paper and hinge sound events')

def spring(plan,desk):
    """An answering phrase of three drops, first falling and then rising."""
    a,b,c=(p['ready']/24 for p in plan['spreads'])
    note=music.play
    desk.group('stage','tulip-drips')
    def droplet(t,pitch,dB,pan=.28):
        q=fx.time(.27)
        f=music.hz(pitch)
        sound=(fx.tone(f*(1-.42*np.exp(-q/.011)))+.17*fx.tone(f*(2.05-.72*np.exp(-q/.032))))*np.exp(-q/.058)
        sound+=desk.air(q,470,3905)*np.exp(-q/.019)*.15
        desk.emit(t,sound,dB,pan,.34)
    def phrase(at,ins,sequence,amp=.33):
        for beat,pitch,d in sequence:
            note(at+beat,ins,pitch,d,amp)
    def brush(at,bass,harmony,spread=.56,amp=.24):
        note(at,'paz',bass,.53,amp+.04)
        for j,p in enumerate(harmony.split()):
            note(at+spread*(j+1),'hp',p,.62,amp*(1-j*.06))
    # The jacket has the same three notes heard when the rain lands.
    for i,p in enumerate(['E5','C5','A4']):
        note(.16+i*.37,'cel',p,.72,.32)
        note(.18+i*.37,'hp',['C4','A3','F3'][i],.8,.27)
    phrase(1.42,'cl',[(.01,'G4',.29),(.41,'A4',.55),(1.14,'C5',.55)],.26)
    brush(a-.64,'F3','A3 C4 G4',.26,.2)
    for j,p in enumerate(['C6','A5','F5','E5','G5','C6','A5']):
        droplet(a+.39+j*.38,p,-29+.62*(j%3))
    phrase(a,'fl',[(.15,'E5',.61),(.88,'C5',.38),(1.38,'A4',.57),(2.35,'G4',.24),(2.65,'A4',.47)],.3)
    for j,(bass,chord) in enumerate([('F3','A3 C4'),('D3','F4 A4'),('Bb2','D4 A4'),('C3','G3 E4')]):
        brush(a+1.5*j,bass,chord,.49,.24)
    phrase(a+2.88,'cl',[(0,'D4',.34),(.48,'F4',.21),(.75,'A4',.38),(1.42,'G4',.45),(2.02,'E4',.74),(3,'D4',.8),(3.96,'A3',.71)],.33)
    music.broken(a+5.83,'cel','A4 F4 D4',.46,.9,.28)
    note(a+6.16,'vc','D3',1.97,.19,swell=.24)
    note(a+7.3,'hp','A3',1,.19)
    brush(b-1.16,'Bb2','F3 D4 C5',.35)
    # A single breath turns into a lifting breeze at the reel.
    q=fx.time(3.08)
    air=desk.air(q,520,1540)*fx.bell(q,1.36,.63)+.25*desk.air(q,179,330)*fx.bell(q,1.8,.64)
    desk.emit(b+2.3,air,-33,[-.32,-.12,.03,.26])
    for j,d in enumerate([.05,.31,.48,.62,.74,.85,.95,1.06,1.17,1.29,1.44,1.64,1.97]):
        desk.emit(b+2.51+d,desk.knock(.36,.35,.22),-34,-.28)
    phrase(b,'cl',[(.04,'F4',.86),(.93,'D4',.53),(1.73,'C4',.33),(2.21,'F4',.22)],.3)
    brush(b+.04,'Bb2','A3 D4 F4',.5)
    note(b+1.64,'paz','C3',.38,.27)
    note(b+2.35,'paz','D3',.6,.32)
    for j,p in enumerate('D4 F4 A4 C5 D5 E5 F5 A5'.split()):
        note(b+2.52+j*.282,'hp',p,.76,.31,pan=-.25+j*.085)
    phrase(b+2.69,'fl',[(0,'A4',.31),(.38,'C5',.24),(.8,'D5',.37),(1.24,'F5',.37),(1.69,'A5',.54)],.3)
    note(b+3.25,'va','F4',1.7,.15,swell=.25)
    note(b+4.8,'cel','E5',.91,.29)
    phrase(b+5.37,'cl',[(0,'C5',.24),(.31,'E5',.53)],.25)
    note(b+6.25,'hp','F3',1.3,.26)
    note(b+6.53,'hp','A3',1.3,.24)
    note(b+6.72,'vi','C5',2.41,.111,swell=.32)
    for j,when in enumerate([8.12,8.87,9.64]):
        pan=[.35,.61,.04][j]
        droplet(b+when,['E5','C5','A4'][j],-21.8,pan)
        note(b+when+.012,'cel',['E5','C5','A4'][j],1.1,.3,pan=pan)
        note(b+when+.047,'paz',['G3','E3','F3'][j],.69,.25)
    # Soft dawn chords. The last note waits for the smallest tulip.
    note(b+10.08,'vc','F3',2.52,.17)
    note(b+10.41,'va','A3',2.61,.13)
    note(c-.61,'hp','C4',1.42,.27)
    for j,(bass,notes) in enumerate([('F3','A4 C5 E5'),('D3','D5 F5 A5'),('Bb2','F5 A5 C6')]):
        center=c+1.09+j*.66
        note(center-.32,'paz',bass,.47,.24)
        for k,p in enumerate(notes.split()):
            note(center+.17*k+(.64 if j==2 and k==2 else 0),'cel',p,.62,.28,pan=[.31,.57,.04][j])
        note(center+.04,'hp',notes.split()[0],1,.24)
    phrase(c+2.96,'fl',[(0,'C5',.37),(.47,'F5',.52),(1.13,'E5',.38),(1.65,'C5',.27),(2.02,'A4',.79)],.31)
    brush(c+3.06,'Bb2','D4 F4',.43,.23)
    brush(c+4.36,'C3','E4 G4',.35,.23)
    brush(c+5.56,'F3','A3 C4 F4',.19,.22)
    note(c+5.55,'cl','A4',.53,.24)
    note(c+6.27,'cl','F4',1.08,.23)
    for j,p in enumerate(['F3','A3','C4','A4','F5']):
        note(c+7.12+.193*j,'hp' if j<4 else 'cel',p,1,.27)
