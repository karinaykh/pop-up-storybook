"""Three separate theatre flats and their footlights."""
from paint import *
from design import spark,dust,honey,cream,ice,night
def circlepoint(x,y,w,h,a,b):
    return (x+w*cos(a)*cos(b)-h*sin(a)*sin(b),y+w*cos(a)*sin(b)+h*sin(a)*cos(b))

def orbit(p,x,y,s=1):
    pts=lambda a:[circlepoint(x,y,152*s,27*s,t*pi/33,-.33) for t in range(a,a+34)]
    p.stroke(pts(33),'c4879b',14*s)
    p.stroke(pts(33),'ffdf8d',6*s)
    p.oval(x,y,81*s,80*s,'f8ba75',jit=.008)
    p.stroke([(x-68*s,y+12*s),(x+9*s,y+6*s),(x+73*s,y-29*s,.13)],'eb7d75',29*s,.87,.33,.57)
    p.stroke([(x-35*s,y+59*s),(x+14*s,y+52*s),(x+64*s,y+26*s)],'cb6177',24*s,.84,.38,.67)
    for count in range(7):
        y1=y+(-42+16*count)*s
        p.stroke([(x-54*s,y1+5*s,.12),(x-15*s,y1+5*s),(x+54*s,y1-17*s,.26)],'fff2bd',p.r.uniform(1,5)*s,.63,.35,.74)
    p.stroke([(x-71*s,y-14*s,.26),(x-48*s,y-60*s),(x-4*s,y-75*s,.3)],'ffe9a2',9*s,.86,.4,.63)
    p.stroke(pts(0),'a14c71',19*s)
    p.stroke(pts(0),'ffbd74',14*s)
    p.stroke(pts(0),'ffeda3',6*s,.96,.31)
    p.dot(x-102*s,y+53*s,5*s,cream)
def skyline(i):
    return [
      [(94,633),(92,368),(119,273),(189,220),(283,223),(381,141),(516,111),(647,136),(733,196),(851,137),(975,147),(1038,187),(1112,184),(1197,123),(1304,110),(1411,163),(1445,220),(1503,261),(1510,384),(1506,633)],
      [(96,633),(95,419),(104,298),(186,243),(238,154),(414,137),(578,172),(654,212),(726,211),(799,138),(890,203),(973,209),(1104,131),(1266,145),(1354,223),(1430,245),(1507,341),(1505,633)],
      [(93,633),(94,372),(124,266),(211,244),(298,157),(451,124),(580,139),(710,78),(818,69),(914,91),(1010,160),(1126,124),(1290,148),(1370,219),(1451,235),(1505,328),(1505,633)]][i]
def sky(p,i):
    r=p.r; b=skyline(i)
    color=['252758','16465a','30265e'][i]
    j,k,h=[('33539b','9e78be','fcacb4'),('18757d','59afad','dfaa75'),('584595','b973b0','f8bc9e')][i]
    contour=spline(b,7)+[(1504,642),(102,642)]
    # The flat is a die-cut sheet, so dry-brushed colour cannot escape its rim.
    mask=Page(p.w,p.h,p.s,711)
    mask.block(contour,cream)
    mask.line(contour+[contour[0]],cream,18,jit=.63)
    old=p.image
    def trim(rough,blur,cotton):
        from PIL import ImageChops
        im=old(rough,blur,cotton)
        im.putalpha(ImageChops.multiply(im.getchannel('A'),mask.image().getchannel('A')))
        return im
    p.image=trim
    p.block([(x+3,y+7) for x,y in contour],'33243f')
    p.line(contour+[contour[0]],'ffefcb',16,.99,.54,.22)
    p.block(contour,color,.999,.1,jit=.41)
    # Keep the darkest blues under the puppet's face. The brightest area is a spiral nebula.
    for m in range(130):
        x,y=r.uniform(145,1230),r.uniform(277,600)
        p.stroke([(x,y,.17),(x+74,y-33),(x+225,y-52,.12)],r.choice([j,'251f54',k]),r.uniform(12,89),.18,.74,.83)
    def band(x):
        if i==0:return 402+105*sin(x*.0048-.43)-63*sin(x*.002+.1)
        if i==1:return 366+113*sin(x*.0063-1.2)
        return 224+312*((x-785)/741)**2+14*sin(.018*x)
    for z in range(118):
        a=r.randint(136,1280);size=r.uniform(68,min(387,1475-a));u=r.gauss(0,42)
        g=[(a+size*m/5,band(a+size*m/5)+u+r.gauss(0,8),(.13,.8,.88,1,.63,.09)[m]) for m in range(6)]
        p.stroke(g,r.choice([j,k,k,h,ice]),r.uniform(20,84),r.uniform(.12,.34),.6,.92,jit=.73)
    for z in range(220):
        a=r.uniform(127,1464);u=r.gauss(0,33);w=r.uniform(3,57)
        p.sl(a,band(a)+u,a+w,band(a+w)+u,r.choice([ice,h,k,cream]),r.uniform(.4,3.7),r.uniform(.3,.79),.58,.47,tip=.3)
    # Restrict the flecks to the actual cut silhouette.
    from bisect import bisect_right
    xs=[x for x,y in contour[2:-4]]
    ys=[y for x,y in contour[2:-4]]
    def within(x,y):
        l=max(0,min(len(xs)-2,bisect_right(xs,x)-1))
        z=(x-xs[l])/max(1,xs[l+1]-xs[l])
        return y>max(117,ys[l]+z*(ys[l+1]-ys[l])+15)
    dust(p,(127,103,1471,608),1320,within)
    for _ in range(740):
        x=r.uniform(135,1468);y=band(x)+r.gauss(0,39)
        if within(x,y):p.dot(x,y,r.uniform(.52,2.17),r.choice([honey,cream,ice]),r.uniform(.58,.89))
    if i==0:
        orbit(p,1252,255,.99)
        for x,y,d in [(416,206,12),(747,271,18),(887,218,9),(919,410,11),(266,331,13),(1072,379,12),(1392,412,9)]:spark(p,x,y,d,honey,.13)
    if i==1:
        for d in (170,185,231):
            pts=[(1135+d*cos(t*.044),376+d*sin(t*.044)) for t in range(145)]
            p.stroke(pts,'ffcc83',1.8,.58,.36,jit=.19)
    if i==2:
        spark(p,800,153,22,cream,.13)
        for x,y,d in [(454,186,11),(1367,293,15),(920,175,8),(1251,225,11),(1387,394,9),(702,195,15)]:spark(p,x,y,d,honey,.13)
        p.stroke([(817,120,.11),(969,153),(1079,182,.05)],cream,3,.51,.27)
    p.line(contour+[contour[0]],'ffefcb',9,.99,.53,.22)

def swells(p,i,near):
    r=p.r
    colors=[['524580','e494b5','404f9c','899de2'],['694267','e2897e','216476','6fc7bb'],['ac5983','ffbe98','453f79','e8a0cb']][i]
    a,b=colors[2*int(near):2*int(near)+2];rim=blend(b,cream,.37)
    offset=31*near
    values=([528,511,556,596,610,615,608,589,612,597,601,585,540,561,506] if near else [454,490,478,556,577,573,543,577,546,557,564,481,507,436,434])
    xs=[85,122,205,281,400,551,646,793,936,1051,1174,1284,1352,1441,1515]
    points=[(x,v-7*i+7*sin(x*.008+i)) for x,v in zip(xs,values)]
    base=635+offset
    edge=spline(points,8)
    pts=edge+[(1516,base-5),(1508,base),(1034,base-1),(801,base+3),(410,base-3),(87,base),(84,base-9)]
    p.block([(x+3,y+6) for x,y in pts],night)
    p.line(pts,cream,11,1,.43)
    p.block(pts,a,.998,.13)
    p.stroke(points,b,13,.83,.36,.55,jit=.4)
    p.stroke([(x,y+11) for x,y in points],rim,3,.67,.29,jit=.51)
    for d in range(7):
        dy=9+d*(6 if near else 8)
        p.stroke([(x,min(base-6,y+dy+r.uniform(-7,7))) for x,y in points],r.choice([a,b,rim]),r.uniform(1.2,9),.55,.54,.76,jit=.73)
    for (x,y) in edge:
        for d in range(r.randrange(1,4)):
            q=min(base-12,y+r.uniform(7,58))
            p.sl(x,q,x+r.uniform(2,13),q-r.uniform(-3,4),r.choice([cream,b,'ffb89b']),r.uniform(.8,3.3),r.uniform(.4,.83),.38,.64,tip=.39)
    if near:
        for x,y,d in [(140,564,19),(224,615,9),(1321,603,13),(1454,598,21),(804,627,8)]:spark(p,x,y,d,honey,.13)
        if i==1:
            p.stroke([(1030,614),(1130,609),(1230,612),(1331,585),(1390,596)],b,7,.7,.35,jit=.35)
        # Little sea grass in the foreground, its veins following individual cut leaves.
        for x,s in ([(108,1)] if i==1 else [(108,1),(1468,-1)]):
            for q in range(6):
                a0=1.67-q*.29
                L=118+105*sin(a0*1.8+.7)
                u=x+s*cos(a0)*L;v=626-sin(a0)*L
                if u<76 or u>1522:continue
                curve=[(x,634,.52),((x+u)/2-7*s,(v+625)/2-9),(u,v,.03)]
                p.stroke(curve,'203d5a',33,.98,.22,.08)
                p.stroke(curve,r.choice(['498aa2','2a8a8d','37828a','226273']),27,.99,.34,.27)
                p.stroke(curve,'f8d884',2.7,.88,.39)
                p.oval(u,v,6,12,'ffab7a',a=s*(pi/2-a0))
    p.sl(99,base-5,1500,base-2,rim,2.9,.66,jit=.71)
def paint(s):
    for i in range(3):
        s.put('sea'+str(i),1600,670,lambda p:sky(p,i),588+i)
        for layer in range(2):
            s.put(('bank' if layer else 'shoal')+str(i),1600,690,lambda p:swells(p,i,layer),382+i+layer)
