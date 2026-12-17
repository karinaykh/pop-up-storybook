"""Flat hog brush, round mop and chalk, on sized cotton. No input bitmaps."""
from pathlib import Path
from math import sin,cos,pi,sqrt,hypot,atan2,exp,floor
import sys,os,random,ctypes as ct,subprocess,hashlib
import numpy as np
from PIL import Image
base=Path(__file__).resolve().parents[1]
dst=base/'tests'/'pigment.so'
src=Path(__file__).with_name('pigment.cpp')
dst.parent.mkdir(exist_ok=True)
if not dst.is_file() or src.stat().st_mtime>dst.stat().st_mtime:
    subprocess.run([os.getenv('CXX','c++'),'-std=c++17','-O3','-ffast-math','-shared','-fPIC','-o',str(dst),str(src)],check=True)
lib=ct.CDLL(str(dst))
F=ct.c_float;I=ct.c_int;U=ct.c_uint32;P=ct.c_void_p
for name,rest,args in [('create',P,[I,I,F]),('release',None,[P]),('solid',None,[P]+[F]*4),('stroke',None,[P,P,I]+[F]*7+[U]),('mass',None,[P,P,I]+[F]*7+[U]),('pixels',None,[P,P,F,F,F,U])]:
    fn=getattr(lib,name);fn.restype=rest;fn.argtypes=args
TAU=2*pi
def clamp(x,lo=0,hi=1):return min(hi,max(lo,x))
def rgb(c):
    if isinstance(c,str):
        s=c.strip('#')
        return tuple(int(s[i:i+2],16) for i in range(0,6,2))
    return c
def blend(a,b,u=.5):return tuple(i*(1-u)+j*u for i,j in zip(rgb(a),rgb(b)))
def tone(c,r,g=None,b=None):return tuple(clamp(i+j,0,255) for i,j in zip(rgb(c),(r,g if g!=None else r,b if b!=None else r)))
def near(a,b,t):return a+(b-a)*t
def ease(t,a,b):
    x=clamp((t-a)/(b-a));return x*x*(3-2*x)
def spline(points,n=5,cycle=False):
    # Cardinal centreline: the third coordinate is pressure.
    if len(points)<3 or n<=1:return points
    pts=(points[-1:]+points+points[:2]) if cycle else (points[:1]+points+points[-1:])
    out=[]
    for i in range(1,len(pts)-2):
        p,a,b,q=pts[i-1:i+3]
        for j in range(n):
            t=j/n
            out.append(tuple(a0+.5*t*(b0-p0+t*((2*p0-5*a0+4*b0-q0)+t*(3*(a0-b0)+q0-p0))) for p0,a0,b0,q0 in zip(p,a,b,q)))
    if not cycle:out.append(points[-1])
    return out
def spacing(points,k=9,cycle=False):
    out=[]
    for a,b in zip(points,points[1:]+(points[:1] if cycle else [])):
        count=max(1,round(hypot(a[0]-b[0],a[1]-b[1])/k))
        out.extend(tuple(near(p,q,i/count) for p,q in zip(a,b)) for i in range(count))
    if not cycle:out.append(points[-1])
    return out
class Page:
    def __init__(self,w,h,s=1,seed=211,paper=None,var=1):
        self.ox=0;self.oy=0;self.s=s;self.w=w;self.h=h;self.W=int(round(w*s));self.H=int(round(h*s));self.ptr=lib.create(self.W,self.H,s);self.r=random.Random(seed);self.seed=seed;self.var=var
        if paper:lib.solid(self.ptr,*rgb(paper),1)
    def __del__(self):
        if getattr(self,'ptr',None):lib.release(self.ptr);self.ptr=None
    def stamp(self,xy,c,w=4,op=1,dry=.2,flat=.0,var=1,jit=.0,n=5):
        if len(xy)<2 or op<=0 or w<=0:return
        pp=[(a[0],a[1],max(.02,w*(a[2] if len(a)>2 else 1.))) for a in xy]
        pp=spline(pp,n)
        if jit:
            pp=spacing(pp,8)
            pp=[(x+self.r.gauss(0,jit),y+self.r.gauss(0,jit),z*(self.r.uniform(.91,1.08))) for x,y,z in pp]
        pts=np.array(pp,dtype=np.float32)
        if self.ox:pts[:,0]+=self.ox
        if self.oy:pts[:,1]+=self.oy
        lib.stroke(self.ptr,pts.ctypes.data,len(pp),*rgb(c),op,dry,flat,var*self.var,self.r.getrandbits(32))
    def stroke(self,xy,c,w=4,op=1,dry=.2,flat=.0,var=1,jit=.0,n=5):
        self.stamp(xy,c,w,op,dry,flat,var,jit,n)
    def sl(self,x,y,a,b,c,w=2,op=1,dry=.28,flat=.42,var=1,tip=1,jit=0):
        self.stamp([(x,y,1),(a,b,tip)],c,w,op,dry,flat,var,jit,1)
    def shape(self,xy,c,op=1,dry=.17,direction=0,var=1,jit=0,n=5):
        if len(xy)<3 or op<=0:return
        pts=spline(xy,n,True)
        if jit:pts=[(x+self.r.gauss(0,jit),y+self.r.gauss(0,jit)) for x,y in spacing(pts,max(5,jit*5),True)]
        v=np.zeros((len(pts),3),dtype=np.float32);v[:,:2]=pts
        if self.ox:v[:,0]+=self.ox
        if self.oy:v[:,1]+=self.oy
        lib.mass(self.ptr,v.ctypes.data,len(pts),*rgb(c),op,dry,direction,var*self.var,self.r.getrandbits(32))
    def block(self,xy,c,op=1,dry=.15,direction=0,var=1,jit=.23):
        self.shape(xy,c,op,dry,direction,var,jit,1)
    def oval(self,x,y,rx,ry,c,op=1,dry=.15,a=0,var=1,jit=.025,direction=None):
        m=12 if min(rx,ry)>8 else 9
        if min(rx,ry)<.13:return
        v=[]
        for j in range(m):
            d=TAU*j/m;cx=rx*cos(d)*(1+self.r.gauss(0,jit));cy=ry*sin(d)*(1+self.r.gauss(0,jit))
            v.append((x+cx*cos(a)-cy*sin(a),y+cy*cos(a)+cx*sin(a)))
        self.shape(v,c,op,dry,a if direction is None else direction,var,0,4)
    def dot(self,x,y,r,c,op=1,jit=.065):
        self.oval(x,y,r,r*self.r.uniform(.94,1.08),c,op,jit=jit)
    def line(self,xy,c,w=2,op=1,jit=.25,dry=.23):
        self.stamp(xy,c,w,op,dry,.15,.77,jit,1)
    def image(self,rough=.77,blur=.42,cotton=1):
        ar=np.empty((self.H,self.W,4),np.uint8)
        lib.pixels(self.ptr,ar.ctypes.data,rough,blur,cotton,self.seed)
        return Image.fromarray(ar)
def sample():
    p=Page(960,590,1.35,146,'fff2dc')
    r=p.r
    for i,c in enumerate(('186b71','ed865e','7b879c')):
        for j in range(4):
            x=35+i*320;y=35+j*65
            p.stroke([(x,y,.8),(x+60,y+5,1.2),(x+140,y-6,.85),(x+242,y-5,1.02)],c,54,1,[.15,.46,.7,.86][j],1,1.28,.15)
    for i in range(3):
        x=156+i*320
        p.oval(x,431,130,115,'476a78',dry=[.13,.3,.4][i],a=-.34,var=1.4)
        p.stroke([(x-82,383),(x-20,351),(x+53,376),(x+76,450)],'78afa1',45,.9,.55,1)
        p.stroke([(x-83,473,.3),(x-52,506),(x+27,489,.56),(x+90,429,.65)],'fde0b0',48,1,.33,.3)
        for j in range(11):
            y=r.random()*79
            p.sl(x-55+j*12,375+y,x-86+j*12,394+y,'f6bd69',9,.86,.47,.89,tip=.15)
    p.image(1,.58,1).save(base/'tests'/'swatches.png')
if __name__=='__main__':sample()
