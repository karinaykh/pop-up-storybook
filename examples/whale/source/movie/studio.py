"""Brush paintings for the film, made in layers for the multiplane camera."""
from pathlib import Path
import importlib,sys,os,json,random
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'studies'/'sources'))
from paint import Page
from PIL import Image
class Studio:
    def __init__(self,name,s=1.6):
        self.name=name
        self.s=float(s)
        self.dir=ROOT/'build'/name
        self.dir.mkdir(parents=True,exist_ok=True)
        self.db={}
    def save(self,key,im,w,h):
        rect=im.getbbox()
        if not rect:raise ValueError('Empty paint layer: '+key)
        im=im.crop(rect)
        # Padding is retained in the coordinate system, invisible areas need no memory.
        im.save(self.dir/(key+'.png'),compress_level=2)
        sx=round(w*self.s)/w;sy=round(h*self.s)/h
        self.db[key]=dict(x=rect[0]/sx,y=rect[1]/sy,w=im.width/sx,h=im.height/sy,W=w,H=h)
    def put(self,key,w,h,draw,seed=428,rough=.8,blur=.53,cotton=.95,var=1,paper=None):
        p=Page(w,h,self.s,seed,paper,var)
        draw(p)
        im=p.image(rough,blur,cotton)
        self.save(key,im,w,h)
        return key
    def close(self):
        (self.dir/'index.json').write_text(json.dumps(self.db,indent=2))
        print(self.name,str(len(self.db))+' original painted cels at '+str(self.s)+'×',flush=True)
def render(name,s):
    mod=importlib.import_module(name)
    studio=Studio(name,s)
    mod.paint(studio)
    studio.close()
if __name__=='__main__':
    for name in sys.argv[1].split(','):
        render(name,float(sys.argv[2]) if len(sys.argv)>2 else 1.6)
