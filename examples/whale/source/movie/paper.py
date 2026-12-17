"""The back board, book block, single lining and two faces of a leaf.
Every part uses the same head and hinge. Only the free corners are rounded.
"""
from paint import *
from design import palette as C, surround, margin
import json

FORMAT=C.get('format','landscape')
G=json.loads(Path(__file__).with_name('geometry.json').read_text())[FORMAT]
tall=FORMAT=='portrait'
W,H=G['width'],G['height']
pin,top,foot=G['pin'],G['top'],G['foot']
edge,height=G['edge'],G['boardH']
ox,oy,sx=G['leafX'],G['leafY'],G['sx']
lw,lh=G['leafW'],G['leafH']
paper,light,cloth,ink=(C[k] for k in ['paper','light','spine','ink'])
cut=blend(paper,'#965a29',.57)
# A loose sheet and the sections below it use the very same outline.
def contour():
    if tall:
        return [(14,G['leafHead']),(42,62),(89,54),(164,45),(235,40),(381,38),(555,45),(719,53),(746,55),
                (754,61),(757,116),(757,420),(758,868),(762,1190),(763,1294),(760,1309),
                (747,1313),(569,1306),(439,1298),(332,1290),(213,1287),(136,1292),(86,1300),(47,1313),(14,1334)]
    return [(10,G['leafHead']),(61,38),(139,29),(240,22),(328,21),(447,27),(536,34),(659,39),(697,41),
            (718,43),(726,165),(730,310),(734,420),(740,535),(740,671),(739,681),
            (726,682),(565,682),(490,679),(314,671),(198,669),(158,669),(66,677),(40,690),(10,701)]

def page(p,reverse=False):
    q=contour()
    p.shape(q,paper,1,.10,-.04,.54,.42,1)
    for i in range(78 if tall else 43):
        x=p.r.uniform(41,lw-87);y=p.r.uniform(116,lh-128)
        p.sl(x,y,min(x+p.r.uniform(49,354),lw-49),y-9,p.r.choice([light,blend(paper,cut,.4),light]),
             p.r.uniform(10,70),.18,.63,.73,tip=.21)
    for j in range(37):
        f=j/37;x=ox+f*f*112
        p.stroke([(x,q[0][1]-(20 if tall else 14)*f),(x+2,lh*.35),(x+1,lh*.7),(x,q[-1][1]-38*f)],
                 ink,8+17*f*f,.047*(1-f)**.77,.37,.88,.92,.58)
    p.stroke([(x,y+1) for x,y in q[:10]],blend(cut,paper,.44),2,.55,.32,.79,.72,.27)
    p.stroke([(x+1,y+3) for x,y in q[:10]],light,3.6,.61,.36,.72,.74,.31)
    p.stroke([(x-4,y) for x,y in q[9:15]],light,5,.95,.21,.87,.6,.42)
    p.stroke(q[15:],cut,4,.79,.33,.71,.87,.39)
    p.stroke([(x,y-4) for x,y in q[15:]],light,4,.94,.27,jit=.56)
    # Portrait alone has a printed facing page. Landscape uses unprinted
    # stock on both sides, in flight as well as at rest.
    if tall:margin(p,reverse)

def block(p,front=False):
    def board(x0,y0,x1,y1,r,c):
        p.block([(x0,y0),(x1-r,y0),(x1-2,y0+3),(x1,y0+r),(x1,y1-r),
                 (x1-3,y1-3),(x1-r,y1),(x0,y1)],c,jit=.37)
    end=pin+edge+(1 if front else -5)
    board(pin-7,top+4,end,foot,11,tone(cloth,-14))
    board(pin-7,top+2,end,foot-6,10,C['board'])
    board(pin-7,top,end-1,foot-11,10,cloth)
    board(pin-6,top+11,end-12,foot-18,10,cut)
    board(pin-7,top+13,end-21,foot-75,9,blend(paper,cut,.29))
    p.sl(pin,top+15,pin+250,top+15,light,2,.51,jit=.36)
    for j in range(18,-1,-1):
        t=(j+1)/19
        def coord(x,y):
            u=(x-ox)*sx
            v=oy+y
            x=pin+u*(1+.018*t)+.52*sin(1.9*j+y/310)
            low=foot-22+1.3*sin(u/80+t*.6)-9*(1-ease(u,-20,58))
            c=ease(v,foot-300,foot-103)
            v+=t*(c*(low-v)+(1-c)*7)
            return x,v+.45*sin(u/49+1.7*j)
        pts=[coord(x,y) for x,y in contour()]
        col=blend(cut,light,[.16,.82,.64,.02,.95,.51][j%6])
        p.block(pts,col,1,jit=.39)
        if j%3==1:p.stroke(pts[16:],paper,1.8,.9,.29,.62,1,.3)
        x,y=pts[11];p.sl(x,y,x+4,foot-193,blend(col,ink,.18),1.76,.65,jit=.55)
        for _ in range(3):
            u=p.r.randrange(16,23);a,b=pts[u];c,d=pts[u+1]
            p.sl(a,b,a+.74*(c-a),b+.74*(d-b),p.r.choice([cut,light]),1.2,.54,jit=.46)
    p.sl(pin,top+14,pin,foot-20,cut,5,.44,jit=.48)
    p.sl(pin+20,foot-10,end-8,foot-10,blend(cloth,light,.25),2,.76,jit=.4)

def lining(p):
    for d,c in [(11,cut),(13,blend(paper,cut,.17))]:
        p.block([(-3,d),(edge-d-7,d),(edge-d,d+6),(edge-d,height-d-6),
                 (edge-d-6,height-d),(-4,height-d)],c,1,jit=.51)
    for _ in range(110):
        x=p.r.uniform(-70,edge-120);y=p.r.uniform(53,height-55)
        p.sl(x,y,min(x+p.r.uniform(50,391),edge-39),y-9,p.r.choice([light,blend(paper,cut,.36),light]),
             p.r.uniform(15,61),.128,.6,.83,tip=.3)
    for j in range(23):
        u=j/23
        p.sl(38*u,14,38*u+1,height-14,ink,12,.07*(1-u),tip=.97,jit=.35)
    p.sl(0,15,edge-20,15,light,2,.51,jit=.5)
    p.sl(0,height-15,edge-22,height-15,light,3,.9,jit=.45)

def rail(p):
    for i in range(72):
        u=p.r.uniform(0,1211);y=p.r.uniform(0,22)
        p.sl(u,y,u+p.r.uniform(60,327),y-.9,p.r.choice([C['board'],tone(cloth,-25),blend(cloth,light,.42)]),
             p.r.uniform(3,11),.34,.39,.68,jit=.52)
    for y,c,w in [(1,tone(cloth,-20),3.8),(4,blend(cloth,light,.31),2.8),(18,tone(cloth,-14),2.4)]:
        p.sl(-1,y,1365,y,c,w,.86,jit=.48)
    p.sl(-2,6,1345,6,C['accent'],1,.5,jit=.41)

def joint(p):
    for i,c in [(0,tone(cloth,-16)),(4,C['board']),(7,cloth)]:
        p.shape([(6,14),(40,9),(61,16),(62,26),(45,35-i),(25,34-i),
                 (11,26-i),(6,23-i)],c,jit=.33)
    p.stroke([(11,23),(19,28),(36,30),(56,26)],blend(cloth,light,.32),2.2,.7,jit=.28)
    for j in range(12):
        x=19+30*j/11;y=13+4*sin(j*2.8/11)
        p.sl(x,y-5,x+1,y+2,[cut,light,C['accent']][j%3],2.6,.89,jit=.21)
    p.stroke([(6,14),(20,16),(32,20),(60,20)],cloth,3,.96,jit=.34)

def bookmark(p,c):
    p.shape([(9,11),(65,11),(85,13),(91,30),(86,63),(70,67),(6,72)],tone(c,-39),jit=.44)
    p.shape([(7,9),(67,8),(86,11),(89,29),(82,56),(69,61),(9,65)],c,jit=.68)
    p.sl(26,16,74,14,tone(c,28),4,.92,.39,.91)

def paint(s):
    s.put('ground',W,H,surround,1702,paper=C['ground'],rough=.8,blur=.5)
    s.put('bindingFoot',72,44,joint,842,rough=.72)
    s.put('coverRail',1340,22,rail,2367,rough=.73,paper=cloth)
    s.put('steady',W,H,block,1286,rough=.78)
    if tall:
        s.put('inner',edge,height,lining,3321,rough=.76,paper=cloth)
    else:
        # Bound endpaper and its support. Keep the rear sections stationary.
        s.put('inner',W,H,lambda p:block(p,front=True),3321,rough=.78)
    for key,reverse in [('bdPage',False),('bdReverse',True)]:
        s.put(key,lw,lh,lambda p:page(p,reverse),854,rough=.79,blur=.5,cotton=.94)
    for i,tab in enumerate(C.get('tabs',[])):
        if tab['side'] not in ('left','right') or not top+90<=tab['y']<=foot-100 or (tall and tab['side']=='left'):
            raise ValueError('Place index marks on a visible outer edge within the book.')
        s.put('index'+str(i),102,80,lambda p:bookmark(p,tab['color']),seed=27+i)
