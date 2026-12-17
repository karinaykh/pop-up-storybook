"""Pond theatre. All painting here uses the studio bristle brush at fixed seeds."""
from paint import *
from design import palette as C, blossom, polar
milk='#fff8df'
ink='#16283b'
teal='#145160'

def edged(p,pts,c,outline=ink,width=4):
    p.shape(pts,c,dry=.15,jit=.29)
    p.stroke(pts+pts[:1],outline,width,.94,.22,.17,jit=.25)

def reed(p,x,y,r,lean=0,c='#31595d',bulb=False):
    dx=r*lean
    p.stroke([(x,y,1.1),(x+.35*dx,y-.53*r,.85),(x+dx,y-r,.15 if not bulb else .67)],c,7 if bulb else 23,.98,.29,.43,jit=.46)
    p.stroke([(x-3,y,.84),(x+.33*dx-3,y-.55*r,.62),(x+dx-3,y-.96*r,.17)],blend(c,'#ebb966',.51),3,.72,.46,.3,jit=.29)
    if bulb:
        q=[(x+.85*dx,y-r*.885),(x+dx,y-r),(x+1.07*dx,y-1.042*r)]
        p.sl(x+dx,y-r,x+dx*1.17,y-r*1.085,ink,4,.85,tip=.3)
        p.stroke(q,'#794441',21,1,.22,jit=.29)
        p.stroke([(u-5,v) for u,v in q],'#da7957',7,.76,.46,.78,jit=.5)

def meadow(p):
    r=p.r
    # A deckled skyline around a strip of blue evening.
    skyline=[(100,525),(128,386),(209,298),(294,200),(419,164),(480,185),(578,125),(710,119),(829,144),(986,126),(1133,158),(1207,224),(1297,197),(1387,258),(1420,351),(1498,402),(1490,541),(1405,561),(203,569)]
    p.shape(skyline,'#cadaaf',1,.15,jit=1.5)
    p.stroke(skyline+skyline[:1],milk,14,.97,.24,.8,jit=.93)
    p.shape(skyline,'#a3d2c1',.93,.18,jit=.68)
    p.stroke([(219,391,.21),(405,328,.84),(653,273,1.15),(1027,283,1),(1211,330,1),(1428,390,.15)],'#cff0cc',159,.69,.36,.94,jit=.94)
    for j in range(15):
        y=314+j*14
        p.stroke([(135+max(0,(405-y)*1.3),y,.13),(437,y-21,.81),(733,y-27,1.11),(1130,y-33,.91),(1391-min(80,max(0,(395-y))),y+22,.36)],blend('#fff1b4','#f7a16c',j/17),49,.71,.43,.87,jit=.58)
    p.oval(966,322,151,151,'#fff4c4',.73,.29,jit=.016)
    p.oval(966,322,138,138,'#fff8d7',.83,.16,jit=.013)
    for i in range(89):
        x=r.uniform(207,1296);y=r.uniform(202,475)
        if x<326 and y<309:continue
        if x>1160 and y<266:continue
        p.sl(x,y,x+r.uniform(11,106),y-r.uniform(-1,4),r.choice(['#fff5da','#fff1bd','#d8e8be']),r.uniform(3,16),r.uniform(.23,.61),.46,.68,tip=.18,jit=.53)
    for j,cc in enumerate(['#8ab297','#59948a','#2e787b']):
        pts=[]
        for i in range(63):
            x=115+22*i;y=401+j*45-93*abs((x-797)/700)**3+15*sin(.01*x+j*3)+13*sin(.026*x+j*2)+r.uniform(-5,5)
            pts.append((x,y))
        pts.extend([(1471,548),(1401,583),(209,571),(111,520)])
        p.shape(pts,cc,.89,.21,jit=.86)
    for x in range(137,1483,14):
        h=r.uniform(12,67)+96*abs((x-800)/700)**3
        p.stroke([(x,503,1.05),(x+r.uniform(-34,33),501-h,.08)],r.choice(['#438477','#286f72','#72a17a']),r.uniform(8,19),.84,.38,.41,jit=.29)
    for side in [1,-1]:
        for j in range(11):
            x=800+side*(648-j*17)
            reed(p,x,530,r.uniform(145,322)-j*8,r.uniform(-.24,.23),r.choice(['#447b6c','#345f61','#206166']),j in [1,5,7])

def water(p):
    r=p.r
    rim=[(106,501),(231,476),(535,487),(859,468),(1167,485),(1394,471),(1492,498),(1503,605),(1477,655),(1420,671),(1209,663),(991,683),(690,669),(464,679),(172,666),(97,640)]
    p.shape(rim,'#236376',jit=.87)
    p.stroke(rim+rim[:1],milk,10,.83,.25,.46,jit=.82)
    p.shape(rim,'#216876',jit=.72)
    for j in range(152):
        x=r.uniform(106,1319);y=r.uniform(491,654)
        w=r.uniform(21,153)
        c=r.choice(['#96ceac','#5d9e8f','#285268','#1c465c','#2f7c83'])
        p.stroke([(x,y,.51),(x+w*.4,y-3,.96),(x+w,y-1,.09)],c,r.uniform(3,24),r.uniform(.29,.78),.51,.89,jit=.41)
    for j in range(28):
        y=480+j*6
        x=970+r.gauss(0,51)
        w=r.uniform(17,99)
        p.sl(x-w,y,x+w,y+r.uniform(-4,3),r.choice(['#f5d784','#fff7c4','#bce5bb']),r.uniform(2,12),.74,.38,.7,tip=.14,jit=.51)

def bank(p):
    for j in range(11):
        x=p.r.uniform(16,205)
        reed(p,x,305,p.r.uniform(95,233)-x*.25,p.r.uniform(-.4,.29),p.r.choice(['#194753','#297c69','#528653']),j in [1,3,6])
    p.shape([(13,304),(106,282),(227,277),(217,302),(102,327),(28,319)],'#104553')
    for x,y,r in [(65,292,41),(186,310,30),(134,298,67)]:
        blossom(p,x,y,r,.2)

def lily(p):
    e=[(21,74),(10,56),(26,36),(111,21),(182,13),(332,17),(390,38),(398,56),(357,79),(193,91),(96,86)]
    p.shape([(x,y+5) for x,y in e],milk,jit=.61)
    p.shape(e,'#2c7058',jit=.63)
    p.shape([(x,y-7) for x,y in e],'#69ac6a',jit=.84)
    p.stroke([(20,42,.24),(72,59,.96),(169,73,1),(296,67,.78),(382,50,.21)],'#dae589',9,.85,.53,.7,jit=.42)
    for j in range(24):
        a=p.r.random()*TAU
        v=polar(202,45,p.r.uniform(127,179),a,.18)
        p.sl(202,44,*v,p.r.choice(['#d7dd72','#85bf71','#255947']),p.r.uniform(4,13),.61,.42,.68,tip=.14,jit=.54)
    for x,y in [(71,53),(85,58),(302,57),(353,48)]:
        p.oval(x,y,7,4,'#275657')
        p.oval(x,y-2,6,4,'#fff4c4',.92)

# skin, deepest, lit side, freckle, throat, cheek
S=[
 ['#5dae62','#1e5e4c','#b0db6e','#328056','#fce99b','#ff9860'],
 ['#bfd344','#4c773a','#e5ea61','#78a03a','#fff4a5','#fa773b'],
 ['#38ac8b','#195966','#83d7a3','#19857b','#ffe6af','#ff8a72']]

def torso(p,i):
    c,d,h,f,a,b=S[i]
    for s in (-1,1):
        x=169+s*105
        p.oval(x,101,48,62,d,a=.51*s)
        p.oval(x-1,100,45,58,c,a=.51*s)
        p.oval(x-3,83,39,42,h,.38,.26,.39*s)
        for u in (0,1,2):
            p.oval(x+s*(22-u*8),94-u*10,7-u*.9,5-u*.7,f)
        p.oval(x+s*17,145,38,13,d,a=.04*s)
        p.oval(x+s*17,141,35,12,c,a=.04*s)
        for j in range(3):p.oval(x+s*(26+7*j),137+j*5,9,4,h)
    p.oval(169,90,101,79,d)
    p.oval(169,88,98,77,c)
    p.oval(169,111,77,50,a)
    p.stroke([(114,124,.21),(160,140,.82),(220,128,.21)],milk,10,.58,.42)
    for j in range(14):
        x=p.r.uniform(105,226)
        p.sl(x,82,x-4,124+(x-158)*.1,h,9,.42,.61,.87,tip=.01)

def frogface(p,i):
    c,d,h,f,a,b=S[i]
    # Head pivot at (166, 191). Centre of the smile at (166, 158).
    q=[(28,141),(44,111),(54,84),(55,55),(74,29),(108,25),(140,46),(182,48),(203,37),(228,22),(256,28),(276,51),(279,86),(290,110),(303,141),(299,165),(281,184),(240,201),(168,210),(90,202),(44,185),(28,166)]
    edged(p,q,c,d,5)
    p.stroke([(39,137,.21),(64,110,.92),(146,78,1.07),(245,82,.83),(284,123,.18)],h,48,.45,.46,.71,jit=.66)
    p.stroke([(251,58,.45),(270,117,.87),(284,150,.63),(239,190,.44)],d,30,.38,.51,.81,jit=.56)
    for j in range(53):
        x=p.r.uniform(63,262);y=p.r.uniform(63,157)
        p.sl(x,y,x+p.r.uniform(-31,21),y+p.r.uniform(-13,13),p.r.choice([c,h,f]),p.r.uniform(5,19),.26,.49,.75,tip=.19)
    # Golden chin
    p.shape([(39,147),(93,141),(149,146),(235,139),(293,145),(286,172),(246,189),(187,200),(97,195),(51,173)],a,jit=.47)
    p.stroke([(63,165,.12),(129,185),(216,182),(267,164,.27)],milk,11,.71,.56,.81,jit=.8)
    for s in (-1,1):
        x=166+96*s
        p.oval(x,136,24,13,b,.86,.33,.02)
        for xx,yy,z in [(-13,-9,4),(-6,-15,3),(2,-4,3)]:
            p.dot(x+s*xx,136+yy,z,h)
        for xx,yy,rx in [(111,109,8),(38,121,4),(122,125,5),(26,58,7),(15,73,4.8),(2,63,4)]:
            p.oval(166+xx*s,yy,rx,rx*.67,f,.82)
        p.oval(166+17*s,132,4.85,3.9,d,a=.21*s)
        p.sl(166+s*12,128,166+s*20,127,h,2,.9)
        p.oval(166+65*s,83,46,51,d)
        p.oval(166+65*s,80,43,48,h)
        p.oval(166+65*s,85,41,45,c)
        p.stroke([(166+98*s,67,.21),(166+78*s,43),(166+53*s,43,.12)],milk,6,.83,.34,.53)
    if i==1:
        # Headband with a butter-yellow racing stripe
        pts=[(52,66),(100,46),(163,51),(237,44),(276,60)]
        p.stroke(pts,'#a23832',23,.98,.16,jit=.27)
        p.stroke([(x,y-2) for x,y in pts],'#ed5036',19,.99,.15,jit=.2)
        p.stroke([(x,y-4) for x,y in pts],'#ffdf61',5,.95,.29,jit=.28)
        p.dot(53,62,14,'#ec572d')
    if i==2:blossom(p,265,46,42,.2,False)

def specs(p):
    for s in (-1,1):
        x=166+65*s
        p.sl(x+43*s,83,x+55*s,102,ink,8)
        p.oval(x,87,47,48,'#e4efe0',.09)
        rim=[polar(x,87,47,j*TAU/40,1.019) for j in range(41)]
        p.stroke(rim,ink,9,.94,.16,.23,jit=.25)
        p.stroke([(u-2,v-2) for u,v in rim[18:35]],'#fbba35',4,.91,.2,.23,jit=.13)
        p.stroke([(x-31,72),(x-27,64),(x-21,60)],milk,4,.85,.35,.21)
    p.stroke([(148,89),(165,81),(184,89)],ink,9)
    p.stroke([(150,86),(165,79),(182,86)],'#f5b554',3.4)

def eye(p):
    p.oval(46,48,39,42,ink,jit=.009)
    p.oval(46,48,36,39,milk,jit=.009)
    p.stroke([(19,55,.25),(29,75),(55,82,.26)],'#f2ba6e',7,.6,.39,.44)
def pupil(p):
    p.oval(23,26,20,22,ink,jit=.013)
    p.oval(18,18,5.4,6,milk)
    p.dot(28,33,2.4,'#82cbbb')

def fingers(p,i):
    c,d,h,f,a,b=S[i]
    for j in [-1,0,1]:
        a=31+j*22; b=28+(1-abs(j))*7
        path=[(36,12),(34+(j*13),19),(a+6,b)]
        p.stroke(path,d,12,.96,.16,.1)
        p.stroke(path,c,10,.98,.19,.08)
        p.oval(a+6,b,9,7,d)
        p.oval(a+6,b-2,8,6,h)
        p.oval(a+4,b-4,4,2,milk,.61)
    p.oval(37,14,21,10,c)
def limb(p,i):
    c,d,h,*_=S[i]
    p.stroke([(23,21),(58,22),(103,21)],d,34,1,.15,jit=.17)
    p.stroke([(23,20),(58,21),(103,20)],c,31,1,.16,jit=.17)
    p.stroke([(23,14,.17),(48,12,.93),(95,15,.26)],h,11,.78,.36,.54,jit=.18)

def paint(s):
    s.put('sky',1600,620,meadow,508)
    s.put('water',1600,712,water,517)
    s.put('bank',255,343,bank,566)
    s.put('pad',410,103,lily,245)
    s.put('specs',338,161,specs,43)
    s.put('eye',92,96,eye,856)
    s.put('pupil',46,52,pupil,857)
    for i in range(3):
        for key,W,H,draw in [('cheeks',332,225,frogface),('chest',338,184,torso),('hand',75,51,fingers),('limb',125,45,limb)]:
            s.put(key+str(i),W,H,lambda p:draw(p,i),381+i*10+H)
    for seed,(name,w,h,fn) in enumerate([
        ('waistcoat',112,95,waistcoat),('beetle',140,144,beetle),('wing',130,82,wing),
        ('shoe',62,47,shoe),('mitt',51,46,mitt),('knot',110,90,knot),
        ('race',111,75,race)]):
        s.put(name,w,h,fn,976+seed,rough=.6,blur=.43)

def waistcoat(p):
    # Hip at (56,77). Sunflower waistcoat and a little pair of red coat tails.
    for s in [-1,1]:
        pts=[(56+s*x,y) for x,y in [(12,15),(29,24),(34,57),(47,85),(19,72),(11,45)]]
        edged(p,pts,'#b9253c',ink,3)
        p.sl(56+24*s,40,56+38*s,76,'#ff6431',6,.88,tip=.1)
    p.oval(56,47,31,37,ink)
    p.oval(56,46,27,33,'#fea62e')
    p.oval(53,39,23,30,'#ffd441')
    p.stroke([(34,57),(49,63),(65,63),(79,56)],ink,7)
    p.stroke([(32,43),(46,48),(67,48),(80,43)],ink,6)
    for s in [-1,1]:
        p.shape([(56+s*x,y) for x,y in [(8,16),(28,19),(30,42),(20,65),(13,62),(16,39)]],'#ef4426')
        p.block([(56+s*8,21),(56+s*27,23),(56+s*19,33),(56+s*25,34),(56+s*14,45)],milk)
    p.dot(56,36,3,ink)
    p.dot(56,54,2.6,ink)

def beetle(p):
    # The head moves about the cravat at (70,125).
    for s in [-1,1]:
        p.stroke([(70+15*s,60),(70+36*s,34),(70+46*s,33)],ink,4)
        p.dot(70+46*s,33,6,ink)
    p.oval(70,83,45,43,ink,jit=.02)
    p.oval(70,82,41,40,'#e67527')
    p.oval(68,80,39,37,'#ffbe2b')
    p.stroke([(37,80,.26),(44,61),(77,52,.16)],'#ffe567',11,.8,.29,.32)
    for s in [-1,1]:
        p.oval(70+s*28,94,7.8,5.6,'#ed5229')
    p.stroke([(56,99,.65),(69,106),(78,104),(84,98,.64)],ink,4)
    p.sl(64,103,74,104,milk,2.1)
    # Silk hat with a fleck of reflected light
    pts=[(48,50),(38,14),(40,9),(58,6),(81,6),(86,11),(89,47)]
    edged(p,pts,ink,'#192437',2)
    p.stroke([(49,15,.84),(50,25),(55,38,.6)],'#345672',10,.91,.32,.65)
    p.sl(50,39,85,35,'#ed4e28',11,1,.1,.3)
    p.sl(50,42,85,39,'#ff9228',3)
    p.oval(68,48,43,8,ink,a=-.1)
    p.stroke([(29,51,.18),(37,48),(54,46,.25)],'#618391',3)
    p.oval(70,122,10,5,ink)

def wing(p):
    q=[(12,41),(38,17),(80,7),(110,11),(121,24),(114,46),(79,64),(44,64),(12,51)]
    edged(p,q,'#f4ffea','#243b54',4)
    p.stroke([(17,42,.66),(63,26,1.23),(106,25,.75)],'#98d9de',20,.77,.45,.82,jit=.35)
    for j in range(3):
        p.stroke([(16,44),(61,31+j*9),(110,17+12*j,.32)],'#428397',2.5,.89,.43,.49,jit=.34)
    p.stroke([(44,27,.18),(80,18,.91),(110,19,.26)],milk,6,.92,.38,.62)

def shoe(p):
    # Ankle (19,22), heel and toe contact at y=35.
    p.shape([(10,3),(27,3),(26,23),(12,25)],milk)
    p.sl(10,6,27,6,ink,3)
    p.dot(23,11,2,ink)
    q=[(9,14),(21,16),(28,11),(32,17),(49,15),(56,23),(53,32),(31,34),(9,33),(7,28)]
    edged(p,q,ink,ink,2.5)
    p.sl(11,32,51,32,'#ffb429',3)
    p.stroke([(35,21,.26),(43,19),(48,21,.36)],milk,3.4,.91,.27)
    p.sl(10,19,24,19,'#cc332a',4)
    p.sl(10,23,26,23,'#f15b3f',3)

def mitt(p):
    q=[(7,17),(14,16),(17,8),(23,7),(26,14),(32,9),(38,11),(38,16),(44,19),(42,25),(43,32),(34,35),(21,36),(11,29),(5,29)]
    edged(p,q,milk,ink,3.2)
    p.sl(14,15,14,28,'#da945a',3)
    for j in range(2):p.sl(31,18+6*j,38,16+6*j,'#685a48',1.9)

def knot(p):
    q=[(14,23),(29,13),(58,9),(88,13),(99,34),(94,61),(84,75),(48,81),(23,72),(12,55)]
    edged(p,q,'#c52b52','#7f263c',5)
    p.shape([(16,22),(46,10),(68,10),(85,20),(80,40),(70,62),(38,69),(23,56)],'#fb5260')
    p.stroke([(29,62,.27),(25,42),(33,22),(72,16,.34)],'#ff8974',12,.93,.25,.53)
    p.stroke([(38,32,.21),(47,23),(68,19,.16)],'#ffdfaf',6,.93,.36,.47)
    p.stroke([(60,73,.16),(84,65),(92,39,.3)],'#921943',7,.92,.4,.47)
def race(p):
    for j in range(2):
        p.shape([(101,27),(74,15),(34,11+29*j),(5,8+52*j),(35,30+31*j),(62,39+7*j),(101,36)],'#be382d')
        p.stroke([(101,29),(71,23+9*j),(38,19+j*35),(9,10+j*50,.14)],'#f55a2f',15)
        p.stroke([(99,27),(64,24+11*j),(15,13+46*j,.17)],'#ffe455',3)
