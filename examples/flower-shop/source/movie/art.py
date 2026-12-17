"""Plates for Fern's street. Paper edges and brushwork stay with each hinge."""
from florist import *
def rect(p,x,y,w,h,c,o=1,j=.48):
    p.block([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c,o,jit=j)
def sky(p,dusk=False):
    r=p.r
    bg,lu,lo=('ffbc91','ffe9a7','f29991') if dusk else ('9fdad4','f4f5c4','79bdc9')
    pts=[(136,567),(151,392),(227,339),(380,314),(552,229),(613,227),(664,205),(738,201),(816,170),(935,157),(1076,168),(1215,177),(1338,199),(1413,267),(1441,351),(1485,397),(1481,565)]
    p.block([(139,572)]+[(x+(5 if x>900 else -5),y-10) for x,y in pts[1:-1]]+[(1486,572)],snow)
    p.block(pts,bg)
    for i in range(53):
        y=209+6.1*i;x=r.uniform(660-1.5*i,1090)
        p.sl(x,y,min(x+r.randint(119,461),1326+i*2),y-r.uniform(-14,12),r.choice([lu,lo,snow]),r.uniform(7,58),.28,.54,.76,tip=.51,jit=.51)
    p.stroke([(484,448),(795,412),(1155,420),(1401,450)],lu,151,.58,.56,.72)
    p.dot(865,292,54,snow,.42)
    p.dot(866,291,38,'fff3c1' if dusk else 'fff4a3',.95)
    for x,y,s in [(770,281,.58),(1450,370,.38),(990,312,.46),(899,369,.42)]:
        for u,v,w,h in [(-81,3,61,10),(-31,-14,43,27),(17,-9,35,24),(74,0,54,13)]:
            p.oval(x+s*u,y+s*v,w*s,h*s,snow,.78)
        p.sl(x-159*s,y+12*s,x+127*s,y+9*s,snow,s*13,.81,.46,.8)
    for j in range(2):
        c=['93b2a0','779c86'][j] if not dusk else ['c18289','aa7980'][j]
        pts=[(195,575)]+[(205+i*60,432+j*32+28*sin(i*.64+j*.3)+r.uniform(-9,11)) for i in range(22)]+[(1467,562)]
        p.block(pts,c,.76,.27)
        for i in range(28):
            x=r.uniform(560,1441); y=456+j*35+27*sin((x-205)*.011+j*.3)
            p.oval(x,y,r.uniform(14,38),r.uniform(43,108),c,.82)
    # A distant row of neighbours, with a clock tower on the bend.
    walls=['e8bd99','fff1c8','dcaa8d','ffdfae','e8baa9']
    for j,x in enumerate([537,661,762,894,1022,1129,1247,1370]):
        w=r.uniform(98,150);y=r.uniform(444,481)
        c=walls[j%5];roof=['aa6454','5b7785','b66954','6b7982'][j%4]
        if j==2:y,w=397,63
        rect(p,x,y,w,566-y,c)
        rect(p,x+w*.74,y,w*.24,566-y,blend(c,roof,.39))
        rect(p,x+7,y-38,11,41,roof)
        p.block([(x-9,y+7),(x+w*.38,y-(70 if j==2 else 33)),(x+w*.85,y-28),(x+w+5,y+6)],roof)
        if j==2:
            p.block([(x-6,y+6),(x+26,y-83),(x+66,y+6)],roof)
            p.dot(x+26,y-84,6,gold)
            p.dot(x+24,y+29,17,snow)
            p.line([(x+25,y+18),(x+25,y+29),(x+33,y+31)],roof,3)
        else:
            for k in range(3):
                for v in (15,54):
                    xx=x+12+k*w*.28
                    rect(p,xx,y+v,12,21,blend(roof,pine,.58))
                    rect(p,xx+2,y+v+2,7,14,'ffcf72' if dusk else 'a8d3c8')
    for j in range(59):
        x=r.uniform(439,1455);y=r.uniform(525,557)
        p.oval(x,y,r.uniform(16,48),r.uniform(19,53),r.choice(['59937a','497e6c','a8b962','82a65e']))
    for j in range(223):
        x=r.uniform(493,1478);y=r.uniform(518,557)
        p.sl(x,y,x+5,y-8,r.choice(['305f57','ffc553','ec826b',snow,'d5d886']),r.uniform(1,6),.84,.38,.53)
    p.sl(148,564,1474,564,'477063',11)
def stones(p):
    r=p.r
    p.block([(115,548),(1474,547),(1501,640),(1420,669),(1009,663),(858,674),(444,656),(218,666),(98,633)],'a48f82')
    for j,y in enumerate([549,578,615]):
        for n in range(13):
            x=103+112*n+(18 if j==1 else 0)
            d=[27,33,44][j]
            x1=x+109;v=y+r.uniform(-2,3)
            c=r.choice(['ebcca7','efd7b6','eac39c','e3c2a3','d9b89a'])
            p.block([(x+3,v),(x1,v),(x1+2,y+d-2),(x-3,y+d)],c,1,.19,jit=1)
            p.sl(x+10,v+3,x1-6,v+4,snow,4,.83,.3,.8,tip=.5)
            for z in range(6):
                u=r.uniform(x+4,x1-12);b=r.uniform(y+6,y+d-1);p.sl(u,b,u+13,b+1,r.choice(['fff4da','a68166']),r.uniform(1,5),.55,.52,.71)
    for x,y in [(836,635),(1118,652),(1352,627)]:
        p.stroke([(x-43,y-24),(x-7,y-14),(x-15,y-8),(x,y),(x+19,y-2),(x+44,y+5)],'77594b',4,.97,.31,.33,jit=.6)
        p.line([(x,y),(x+1,y+7),(x-13,y+11)],'846350',4)
def shop(p):
    r=p.r
    p.block([(109,570),(122,187),(212,181),(301,178),(332,153),(388,152),(432,175),(567,177),(617,187),(612,576)],snow)
    rect(p,138,195,475,368,'193c4a')
    rect(p,122,186,473,383,'24736d')
    rect(p,143,199,432,348,'104751')
    rect(p,151,292,218,208,'619f97')
    rect(p,159,305,207,198,'bbd9c2')
    rect(p,379,297,180,219,'ffc980')
    rect(p,393,326,166,157,'e89959')
    for j in range(13):
        x=155+j*14
        p.sl(x,398,x+54,330,snow,r.uniform(8,19),.41,.44,.72)
    for x,w in [(146,11),(248,11),(354,10),(370,11),(555,10)]:
        rect(p,x,302,w,226,'276b67')
        p.sl(x+2,347,x+3,510,'92bda3',3,.81)
    rect(p,151,395,209,9,'316c6b')
    # In the window, tiny jars and sprigs.
    for x,y,k in [(192,491,.71),(264,489,.87),(320,500,.67)]:
        for i in range(6):
            a=x+r.uniform(-36,28);b=y-r.uniform(84,142)*k
            p.sl(x,y,a,b,'39734c',3.5)
            daisy(p,a,b,k*r.uniform(11,21),r.choice([snow,'e45452','ffac22']))
        p.oval(x,y-12,k*31,k*38,'44818a')
        rect(p,x-17,y-48,34,32,'467784')
        p.sl(x-14,y-39,x-16,y-12,'aad2bd',6,.95)
    # Scalloped signboard and deep brass lip
    p.shape([(126,259),(127,192),(270,191),(315,188),(342,169),(386,169),(413,190),(590,191),(589,256)],'103b46')
    rect(p,131,194,452,62,'195b5c')
    p.sl(132,193,582,193,'edb45e',5,.9)
    p.sl(113,257,605,257,'18424c',15)
    p.sl(115,251,603,251,'efb65a',6)
    for x,y in [(155,224),(565,224)]:
        daisy(p,x,y,14,'ffe69a','f09934',7)
    for x in [127,583]:
        p.sl(x,316,x-1,552,'6ba28a',7,.8,.37,.6)
    rect(p,123,492,468,82,'1c615f')
    for j in range(6):
        u=131+j*76
        rect(p,u,509,69,51,'113f45')
        rect(p,u+3,513,64,44,'307b72')
        p.sl(u+2,561,u+65,561,'a3bf91',3,.7)
    # Twelve cotton stripes. Their folds hang over the window frames.
    for i in range(12):
        a=130+38*i;b=103+42.7*i
        c=['e74947','fff0c0'][i%2]
        p.block([(a,262),(a+39,262),(b+44,319),(b,319)],c)
        p.shape([(b,310),(b+42,310),(b+42,333),(b+29,345),(b+13,345),(b,334)],tone(c,-22))
        p.stroke([(b+3,320),(b+6,333),(b+21,340),(b+34,335),(b+40,321)],tone(c,26),3.6,.97,.35)
        p.sl(a+6,264,b+6,310,snow,6,.43,.29,.68)
        p.sl(a+33,268,b+39,309,'a85849',6,.33,.42,.5)
    p.sl(104,309,614,309,'a45239',4,.74)
    p.sl(108,315,611,315,'ffceb1',3,.8)
    # A climbing rose winds around the far post.
    for j in range(30):
        x=127+17*cos(.61*j);y=508-10.9*j
        if j>19:x+=(j-19)*4
        leaf(p,x,y,x+(-1)**j*r.uniform(17,39),y-r.uniform(8,25),17,'256b55','8bbb6d',.3)
        if j%4==1:
            daisy(p,x+3,y,14,r.choice(['ffb399','ffd592','fc7a79']),gold,5)
def counter(p):
    rect(p,302,500,308,18,'0a3941')
    rect(p,301,494,308,13,'c57f45')
    p.sl(300,495,608,495,'ffcc81',7)
    # Paws lie still on the sill throughout the story.
    for x in [387,509]:
        p.oval(x,499,29,10,'6a4036',.56)
        p.oval(x,488,24,17,ink)
        p.oval(x,494,21,12,'fff6dd')
        for u in (-7,4):p.sl(x+u,499,x+u,505,'c59e88',2.4)
def bucket(p,seed=0):
    r=p.r
    c=['c75e3c','3c7781','d27753','528c90'][seed]
    p.oval(96,126,83,26,pine)
    for j in range(30):
        t=r.uniform(-1,1)
        leaf(p,96,139,98+86*t,r.uniform(30,94),r.uniform(15,27),r.choice(['2b6647','316d51','397444']),r.choice(['89bc60','abc761']),.33*t)
    for j in range(14):
        x=r.uniform(27,167);y=31+r.uniform(0,64)+abs(x-98)*.27
        p.sl(99,153,x,y,'35734f',4)
        if seed==1:tulip(p,x,y+24,.57,(x-96)*.007,3)
        else:daisy(p,x,y,r.uniform(13,20),[(snow,'fff0b5'),('fce992','fff8de'),('ff7a70','ffa366'),('ffedc9','fff9e9')][seed][j%2],r.choice(['db8525','fbb634']),7)
    p.block([(32,134),(159,134),(145,219),(46,219)],tone(c,-29))
    p.block([(32,144),(146,140),(130,218),(46,216)],c)
    p.oval(95,212,49,11,c)
    p.oval(98,132,67,11,tone(c,-46))
    rect(p,28,132,135,20,c)
    p.sl(28,132,161,132,tone(c,48),7)
    p.sl(35,153,159,153,tone(c,-36),5)
    p.sl(50,161,59,205,tone(c,57),11,.81,.35,.62)
    p.sl(61,174,67,206,tone(c,39),4,.7)
    p.sl(85,214,124,214,tone(c,-32),4,.7)
    if seed==1 or seed==3:p.stroke([(46,155),(71,185),(133,182),(151,150)],'ffe3a6',4)
def head(p):
    # Fern, a black-and-white cat who works under a striped awning.
    pts=[(30,106),(28,65),(25,16),(35,13),(79,41),(132,41),(177,13),(182,22),(176,91),(188,119),(170,151),(111,169),(59,162),(23,143)]
    p.shape(pts,ink,jit=.49)
    for j in [0,1]:
        m=lambda x,y: (210-x,y) if j else (x,y)
        p.shape(path(m,[(37,27),(64,48),(40,60)]),'f49282')
        p.stroke(path(m,[(37,16),(48,23),(72,37)]),'476370',5,.8,.31)
    p.shape([(110,88),(134,111),(168,127),(181,125),(157,152),(111,166),(60,153),(69,122),(95,110)],'fff2d1')
    p.shape([(100,117),(128,117),(116,131)],'e97770')
    p.stroke([(116,130),(112,137),(104,138),(96,134)],ink,3.8)
    p.stroke([(116,130),(121,136),(128,137),(134,133)],ink,3.8)
    for i in [-1,1]:
        p.oval(109+i*60,119,12,6,'f98f84',.9)
        for j in range(3):
            p.sl(110+i*49,131+j*5,107+i*(95+3*j),117+j*17,snow,2.6,.86)
    daisy(p,42,59,24,'ffec9d','f5992c')
    for j in range(12):
        x=p.r.uniform(60,139)
        p.sl(x,48,x+4,55,'577081',p.r.uniform(2,5),.5,.4,.66,tip=.21)
def apron(p):
    p.shape([(43,528),(56,473),(105,458),(152,471),(173,520)],ink)
    p.oval(107,490,44,34,'efe3bf')
    p.stroke([(52,466),(108,479),(163,463)],'c94241',14,.99)
    p.dot(111,480,12,gold)
    p.dot(108,477,4,snow)
def snail(p):
    # A shell doubles as a flower basket. Everything travels on the foot.
    p.shape([(9,173),(50,156),(88,141),(129,146),(162,143),(173,106),(167,89),(181,71),(208,69),(227,83),(228,105),(206,119),(201,158),(185,180),(121,182),(35,182)],'e19845')
    p.stroke([(12,174),(75,174),(154,174),(188,167),(191,140)],'ffe7a1',11,.92,.24)
    p.oval(198,95,34,23,'ffcf78')
    for i in (182,214):
        p.sl(i,82,i+(i-198)*.4,51,ink,4)
        p.dot(i+(i-198)*.4,51,7,ink)
    p.dot(212,88,5.4,ink)
    p.stroke([(211,104),(219,107),(227,102)],ink,3)
    p.dot(197,99,7,'ef7952')
    p.oval(99,121,67,56,'902f3c')
    p.oval(97,117,61,53,'cc5738')
    p.stroke([(148,144),(145,95),(106,72),(60,83),(44,125),(75,158),(122,148),(131,117),(104,97),(79,116),(92,135),(109,123)],'ffb65a',10)
    p.stroke([(83,63),(102,95),(116,102),(139,93)],'174e46',12)
    bow(p,125,96,.5,.12,'266359','5aac76')
def kite(p):
    # Golden bamboo ribs and saffron linen. The bridle terminates at (120,153).
    p.block([(120,7),(231,112),(120,271),(8,112)],snow)
    p.block([(120,13),(225,112),(120,263),(15,112)],'cd652e')
    for poly,c in [([(120,17),(120,111),(20,111)],'ffe895'), ([(120,17),(120,110),(218,110)],'ffb32f'), ([(22,114),(120,114),(120,255)],'ffa126'), ([(120,115),(219,115),(120,256)],'ffdf6c')]:
        p.block(poly,c)
    for a,b,c,d in [(121,17,120,259),(20,111,220,112),(121,21,216,110),(29,120,117,251)]:
        p.sl(a,b,c,d,'fff5bc',3.4)
    for x,y in [(119,34),(40,116),(197,115),(120,231)]:
        daisy(p,x,y,10,snow,'e28831',6)
    p.dot(120,262,7,red)
def wheel(p):
    for r,c in [(35,ink),(31,'b7763d'),(27,'ffdb96'),(24,'e8a550'),(18,'ffda8a'),(15,'ac623c')]:p.dot(40,40,r,c)
    for i in range(3):
        t=TAU*i/3;p.sl(40,40,40+22*cos(t),40+22*sin(t),'fff2bf',6,.95)
    p.dot(40,40,7,'79402c')
    p.dot(38,38,3,snow)
def paint(s):
    for j in range(2):
        s.put(['morning','dusk'][j],1530,605,lambda p:sky(p,j==1),901)
        s.put(['rain','blush'][j],410,236,lambda p:cloud(p,205,118,1,j==1),335)
        s.put(['blue','pink'][j],50,60,lambda p:rain(p,25,32,1,['487a9c','e8345c'][j]),37)
        s.put(['tulips','bunch'][j],210,226,lambda p:bouquet(p,105,164,1,.02,j==1),534)
    s.put('shop',652,605,shop,445)
    s.put('stones',1520,705,stones,333)
    s.put('counter',644,579,counter,9)
    s.put('fern',216,192,head,57)
    s.put('apron',229,555,apron,59)
    s.put('snail',253,199,snail,43)
    s.put('kite',240,290,kite,53)
    s.put('wheel',80,80,wheel,66)
    s.put('bow',105,90,lambda p:bow(p,52,31,1,.01),93)
    for j in range(4):
        s.put('pot'+str(j),200,235,lambda p:bucket(p,j),355+j)
    for j in range(3):
        s.put('bud'+str(j),92,97,lambda p:tulip(p,46,81,1,0,j),120+j)
    s.put('leaf',129,64,lambda p:leaf(p,7,36,122,30,44,'176e53','7cae4b',-.29),47)
