"""Pip is layered turquoise. Her partner is a chart of fixed stars in amber leaf."""
from paint import *
from design import C,cream,honey,spark,dust,ice,night

def twine(p,pts,w=2.2,k=4):
    p.line(pts,'ffdc80',w,.94,.22)
    for j,(x,y) in enumerate(pts):
        p.dot(x,y,k+(j%3)*.8,'fff6ca')
        if j%3==1:spark(p,x,y,2.2*k,'fff2c7',.07)

def whales(p,sky):
    r=p.r
    upper=[(83,126),(112,132),(161,120),(209,92),(245,62),(304,36),(360,34),(417,47),(455,80),(475,125),(473,161)]
    lower=[(462,186),(436,210),(396,228),(355,236),(299,231),(248,214),(205,191),(160,175),(107,164),(83,148)]
    edge=upper+lower
    a,b,c,d,e=(('ffcf73','a65b82','e28c83','ffe59b','ffeab0') if sky else ('bbeee1','187591','2fa5b5','8adcca','fff2c7'))
    shadow='903f65' if sky else '2f4780'
    p.shape(edge,shadow,jit=.33)
    p.stroke(edge+[upper[0]],a,9,.95,.19,.1,jit=.45)
    p.shape(edge,b,jit=.42)
    p.shape(upper+[(428,177),(329,178),(250,172),(187,147),(125,153),(86,144)],c,jit=.39)
    p.stroke([(97,136,.25),(166,131),(215,102),(288,64,1.05),(366,52),(409,63,.4),(451,79,.05)],d,26,.74,.53,.55,jit=.41)
    p.stroke([(169,154,.15),(245,138,.82),(324,117),(411,107,.17)],a,54,.23,.66,.81)
    for i in range(113):
        x=r.uniform(162,435);y=148-.107*(x-140)+r.uniform(-12,10)
        if x>251:y-=8
        p.sl(x,y,x+r.uniform(5,24),y-r.uniform(1,13),r.choice([d,a,c,shadow]),r.uniform(1.4,9),r.uniform(.12,.38),.65,.87,tip=.13)
    # The lower lip and the folded pleats of a baleen whale.
    lip=[(170,159),(253,172),(306,181),(377,188),(433,181),(470,163)]
    p.shape(lip+[(458,186),(432,210),(399,224),(357,234),(299,229),(251,212),(208,188)],e,jit=.43)
    p.stroke([(220,181,.01),(284,200),(366,220),(415,208,.31)],'eb9895',16,.34,.61,.84)
    p.stroke([(200,181,.12),(283,218),(365,231),(438,207,.18)],'fff6de',6,.88,.34)
    for j in range(7):
        x=252+j*30
        p.stroke([(x,175+11*sin(j*.47),.28),(x+17,197+6*sin(j*.44),1),(x+31-j,[213,219,226,230,224,215,191][j],.27)],'c38182' if sky else '579fb2',2.3,.66,.35)
    p.stroke([(295,178,.07),(368,188),(412,187),(451,176,.04)],'fff5d7',6,.8,.22)
    for i in range(28):
        t=r.random()
        x=178+t*181;y=140-60*t+r.uniform(-9,8)
        p.oval(x,y,r.uniform(1.4,5),r.uniform(1.4,3.9),r.choice([a,cream,e]),.69,a=-.48)
    p.stroke([(225,89,.25),(274,54),(341,36,.64),(397,45,.16)],a,5,.83,.34,jit=.48)
    if sky:
        twine(p,[(108,145),(174,140),(227,101),(290,80),(316,45),(374,75),(419,65),(460,110)],2.8,5.1)
        twine(p,[(174,140),(231,154),(290,80),(342,123),(374,75)],2,4.5)
        twine(p,[(253,190),(300,208),(370,217),(415,197)],1.9,4)
        for i in range(36):
            p.dot(r.uniform(254,412),r.uniform(66,153),r.uniform(.9,2.45),cream,.8)
    else:
        for x,y,h in [(270,92,9),(307,77,5),(326,100,4),(187,135,5),(350,62,7)]:spark(p,x,y,h,cream,.12)
    p.oval(365,164,24,12,'fa87a1' if sky else 'ff9695',.92, a=-.06)
    p.sl(352,165,378,161,'ffb399',5,.95,.42,tip=.63)
    for x in (352,361,370):p.sl(x,167,x+3,161,'fff4cb',2,.77,.26)

def tip(p,sky):
    pts=[(139,99),(103,76),(84,43),(50,19),(13,17),(21,42),(35,72),(56,94),(84,104),(61,111),(29,133),(14,162),(11,186),(52,182),(95,158),(113,131),(141,117)]
    col='e59475' if sky else '2993a7'
    p.stroke(pts+[pts[0]],'ffd079' if sky else 'aceedc',9,.97,.23,jit=.34)
    p.shape(pts,col,jit=.31)
    for side in [1,-1]:
        p.stroke([(130,109,.25),(88,109+side*17),(61,108+side*39),(20,104+71*side,.12)],'b6697b' if sky else '235a88',24,.64,.52,.61)
        for j in range(6):
            p.stroke([(96,106+side*(6+j*2),.14),(57,106+side*(24+j*5)),(22+j*3,102+side*68,.14)],'ffdc94' if sky else '99e4df',2.8,.64,.44)
    if sky:twine(p,[(29,34),(64,50),(92,89),(119,108),(78,136),(57,164),(27,168)],2.2,4)
    else:
        for x,y in [(37,44),(58,56),(88,99),(64,138),(34,167)]:p.dot(x,y,3,'eaffd8',.95)

def flipper(p,sky,far):
    c,a,b=(('c76e79','ffdc8d','894778') if sky else ('269bae','9cecdf','324979'))
    q=[(142,19),(111,16),(76,29),(41,67),(22,108),(14,139),(39,135),(94,106),(131,72),(148,39)]
    p.stroke(q+[q[0]],a,8,.92,.21,jit=.22)
    p.shape(q,b if far else c,jit=.44)
    p.stroke([(135,21,.02),(91,36),(51,79),(20,132,.21)],a,9,.76,.46,.47)
    p.stroke([(124,53,.2),(79,95,1.2),(30,128,.4)],b,23,.52,.5,.82)
    if sky:twine(p,[(129,36),(88,53),(54,105),(26,126)],2.4,4)
    else:
        for j in range(4):
            p.stroke([(131,37+5*j,.2),(83,51+9*j),(32,120,.05)],a,2.7,.75,.45)
        for x,y in [(54,96),(67,85),(81,72)]:p.dot(x,y,2.8,'ffedce')

def gaze(p):
    p.oval(22,24,16.2,18,'fff2cf')
    p.oval(23,23,14.9,17,'222246')
    p.stroke([(16,34,.32),(23,37),(32,32,.19)],'595489',3)
    p.dot(28,16,5.2,'fff8d9')
    p.dot(16,26,2.6,'fff3d4')

def paint(s):
    for i,prefix in enumerate(('pip','sky')):
        for key,w,h,f in [('Body',500,270,whales),('Tail',166,203,tip),('Far',173,158,lambda p,a:flipper(p,a,True)),('Near',173,158,lambda p,a:flipper(p,a,False))]:
            s.put(prefix+key,w,h,lambda p:f(p,i),723+i+w)
    s.put('eye',45,48,gaze,418)
