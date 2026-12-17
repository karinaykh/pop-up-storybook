"""Astrip of 35 mm, two keys, two bells, and one small brass star."""
from paint import *
from design import spark,dust,honey,cream,ice,night
copper='b65351'; ochre='da844b'; bronze='7a445e'; blue='467e94'; teal='244458'; gold='ffca64'
def panel(p,x,y,w,h,d,c):
    pts=[(x+d,y),(x+w-d,y),(x+w,y+d),(x+w,y+h-d),(x+w-d,y+h),(x+d,y+h),(x,y+h-d),(x,y+d)]
    p.block(pts,c,jit=.64)

def strip(p):
    panel(p,8,6,604,354,18,'ef9070')
    panel(p,5,3,602,348,17,'ffdc99')
    panel(p,11,8,592,338,16,'392f59')
    for q in [15,320]:
        for x in range(27,591,33):
            panel(p,x,q,20,15,2,'ffdf9e')
        p.sl(22,q-3,593,q-3,'a04962',2,.89,.28,jit=.35)
    panel(p,29,37,555,275,14,'bc6073')
    panel(p,34,43,545,262,14,'32265f')
    for j in range(75):
        x=p.r.uniform(56,498);y=p.r.uniform(106,273)
        p.sl(x,y,x+59,y-43,p.r.choice(['5475bf','71418b','b381b5']),p.r.uniform(8,39),.31,.67,.71)
    dust(p,[46,58,569,286],200)
    p.stroke([(40,279),(132,248),(265,281),(384,277),(481,253),(578,268)],'a27fc1',9,.71,.48)
    p.stroke([(40,289),(139,263),(269,286),(393,288),(492,269),(574,279)],'7bbcde',7,.72,.52)
    # A small amber moon in the corner of the moving picture.
    p.dot(517,86,24,honey)
    p.dot(508,81,22,'3c3466')
    spark(p,471,96,8,cream)

def brass(p):
    # The projected flight of the tune card fits between the fixed rails.
    for x in (28,453):
        p.oval(x+20,226,31,27,night)
        p.oval(x+20,227,28,22,ochre)
        p.sl(x+4,237,x+37,238,gold,5,.74)
    panel(p,21,26,477,201,17,night)
    panel(p,28,29,462,189,18,bronze)
    panel(p,35,34,448,155,13,copper)
    for j in range(65):
        x=p.r.uniform(49,432);y=p.r.uniform(49,171)
        p.sl(x,y,x+35,y+2,p.r.choice([bronze,'fc936d']),p.r.uniform(6,17),.51,.61,.8)
    panel(p,5,6,510,46,14,'6c3c51')
    panel(p,8,4,501,35,13,ochre)
    p.sl(18,11,502,11,gold,11,.94,.41,.38,jit=.53)
    panel(p,47,62,425,132,21,teal)
    panel(p,57,69,406,107,17,blue)
    p.stroke([(63,164),(101,171),(359,171),(454,164)],'9ad8cb',3.2,.79,.45)
    p.sl(82,89,436,89,night,17,.96,.24)
    p.sl(84,98,434,98,ice,3,.7,.48,jit=.21)
    for x in (26,492):
        p.sl(x,45,x+1,207,'ef9f61',9,.95,.32)
        p.sl(x-4,45,x-1,204,gold,3,.82,.53)
    panel(p,9,187,502,35,10,bronze)
    p.sl(21,189,502,189,gold,11,.91,.4,jit=.37)
    p.sl(20,199,503,199,ochre,9,.92,.36,jit=.37)
    for j in range(11):
        x=48+42*j
        p.dot(x,203,6,gold)
        p.dot(x,201,2.7,cream)
    # Clockwork keys.
    for j in range(11):
        x=95+31*j
        panel(p,x,120,26,40,4,night)
        panel(p,x+1,116,25,38,4,cream)
        p.sl(x+4,149,x+22,149,'e8a674',3,.73)
        if j not in (0,3,7):panel(p,x-4,113,11,19,2,night)

def bell(p):
    p.dot(63,25,16,bronze);p.dot(63,24,12,honey)
    p.dot(63,24,6,teal)
    p.dot(65,107,13,bronze);p.dot(65,106,9,gold)
    q=[(11,101),(19,89),(31,58),(42,38),(63,31),(85,40),(93,61),(102,87),(114,101),(65,106)]
    p.stroke(q+[q[0]],cream,6.5)
    p.shape(q,ochre,jit=.2)
    p.stroke([(21,91,.16),(48,50),(72,41,.21)],gold,19,.91,.45)
    p.stroke([(34,76,.34),(45,53),(54,47,.16)],cream,4,.93,.38)
    p.stroke([(101,92,.12),(84,75),(77,47,.12)],copper,15,.65,.47,.62)
    p.stroke([(16,96),(58,96),(111,96)],gold,9,.99,.34)
    p.sl(17,102,114,102,copper,4,.75,.27)
    spark(p,65,73,12,cream)
def star(p):
    x=y=136
    v=[]
    for j in range(10):
        a=-pi/2+pi*j/5
        r=115 if j%2==0 else 64
        v.append((x+r*cos(a),y+r*sin(a)))
    p.stroke(v+[v[0]],'ffefb6',13,.97,.18,.23,jit=.5)
    p.shape(v,'f39453',jit=.31)
    p.shape([(x+(a-x)*.965,y-4+(b-y)*.941) for a,b in v],gold,jit=.59)
    for j in range(0,10,2):
        a,b=v[j]
        p.sl(a,b,(a+x)/2,(b+y)/2,cream,9,.87,.41,.44,tip=.15)
    p.stroke([(45,107,.12),(102,93),(133,33,.08)],cream,12,.71,.42)
    for cx in (87,185):
        p.oval(cx,155,16,8,'f7876f')
        p.sl(cx-5,155,cx+5,155,'ffd396',3)
    p.stroke([(126,158),(135,164),(147,157)],night,5,.98,.21)

def tape(p):
    path=[(8,8),(499,8),(510,26),(507,164),(492,158),(481,166),(468,158),(454,166),(436,159),(421,166),(403,158),(391,164),(364,158),(342,166),(314,162),(296,166),(279,159),(251,164),(220,162),(190,166),(151,163),(129,166),(111,161),(89,166),(53,160),(39,166),(23,161),(9,166)]
    p.block([(x+1,y+5) for x,y in path],bronze,.93)
    p.block(path,'ffeab8')
    for x in range(23,495,20):
        for y in [22,146]:p.dot(x,y,4.6,bronze)
    p.sl(15,7,501,7,copper,4,.79,.45)
    for j in range(35):
        x=p.r.uniform(30,434);y=p.r.uniform(35,130)
        p.sl(x,y,x+56,y,'ffcd7b',8,.29,.66,.72,tip=.19)

def paint(s):
    for key,w,h,f in [('movie',619,361,strip),('machine',520,260,brass),('bell',126,128,bell),('astra',272,272,star),('tape',520,180,tape)]:
        s.put(key,w,h,f,637+w)
