"""Bake one turn for the chosen format. Use the actual printed resting plates."""
from paper import *
import subprocess,os,ctypes as ct

def bend(t):
    # Normal and tangent of the rolling lower corner. The tangent starts
    # outside the free edge and finishes parallel to the binding.
    def smooth(u):
        u=max(0,min(1,u))
        return u*u*(3-2*u)
    r=94*sin(t*pi)*smooth((1-t)/.196)
    angle=(.39-.29*t)*smooth((1-t)/.52)
    nx,ny=cos(angle),sin(angle)
    gap=(727*nx+12)*(1-t)**2*(1-.36*t)
    offset=pin*nx+1438*ny+gap
    def project(x,y):
        dist=x*nx+y*ny-offset
        if dist<=0:return [x,y]
        projected=r*sin(dist/r) if dist<=pi*r else pi*r-dist
        shift=projected-dist
        return [x+nx*shift,y+ny*shift]
    rim=[project(pin+sx*(740+i*2.6),oy+111+167*i) for i in range(8)]
    return np.array([t,pin,ox,oy,sx,r,offset,nx,ny],np.float64),rim

def paint(s):
    cpp=Path(__file__).with_name('curl.cpp')
    dll=s.dir/'leaf.so'
    subprocess.run([os.getenv('CXX','c++'),'-O3','-std=c++17','-fPIC','-shared',cpp,'-o',dll],check=True)
    lib=ct.CDLL(str(dll.resolve()))
    ptr,num=ct.c_void_p,ct.c_int
    project=lib.corner if tall else lib.curl
    project.argtypes=[ptr,num,num,ptr,ptr,num,num,ptr if tall else ct.c_double]
    project.restype=None
    def sheet(reverse):
        p=Page(lw,lh,1.5,854)
        page(p,reverse)
        return np.ascontiguousarray(p.image(.79,.5,.94))
    front=sheet(False);back=sheet(True)
    steps=G['turnFrames']
    scale=s.s
    w,h=round(W*scale),round(H*scale)
    for i in range(1,steps):
        t=i/steps
        angle=pi*(t if tall else .54*t+.46*(.5-.5*cos(pi*t)))
        if tall:
            params,rim=bend(t)
            arg=params.ctypes.data
        else:
            arg=angle
            c=cos(angle);lift=sin(angle)
            rim=[]
            for j in range(8):
                y=oy-117*lift+(74+78*j)*(1+.088*lift)
                x=pin+728*(c+lift*lift*(.876-.378*(y-423)/710-1.07))
                rim.append([x,y])
        layer=np.zeros((h,w,4),np.uint8)
        project(layer.ctypes.data,w,h,front.ctypes.data,back.ctypes.data,front.shape[1],front.shape[0],arg)
        key='flipped'+str(i)
        # Studio.save converts pixel bounds to the chosen design space.
        s.save(key,Image.fromarray(layer),W,H)
        s.db[key].update(edge=rim,angle=angle)
