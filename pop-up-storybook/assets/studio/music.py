"""A short binding rehearsal. Compose the film’s own music against its frame plan."""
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
    rehearsal(plan)
    base=music.render(0,length)
    summed=base+desk.dry+music.room(desk.send)*.53
    tail=round(fx.SR*min(length*.1,.46))
    summed[-tail:]*=np.linspace(1,0,tail)[:,None]
    assert np.isfinite(summed).all() and np.max(np.abs(summed))>.01
    out=np.tanh(1.28*summed)*.86
    music.write(Path(dest),out)
    print('Synchronized',desk.events,'paper and hinge sound events')

def rehearsal(plan):
    """Replace this function and its call when writing the score."""
    print('Rehearsal music is playing. Compose the story’s own theme before delivery.')
    fps=plan['fps']
    # One timing reference per spread. There is no starter tune or metre.
    for page in plan['spreads']:
        music.play(page['ready']/fps,'hp','D4',.26,.32)
