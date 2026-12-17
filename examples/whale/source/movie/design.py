"""Moonlit cloth and a clothbound cover. All marks are in painted coordinates."""
from paint import *
import json
C=palette=json.loads(Path(__file__).with_name('design.json').read_text())
G=json.loads(Path(__file__).with_name('geometry.json').read_text())[C['format']]
honey='ffcd78';cream='fff4cf';ice='a4e8e3';night='211d48'

def spark(p,x,y,d,c=cream,a=0,slim=.78):
    pts=[]
    for i in range(8):
        h=a+pi*i/4
        r=d*(.31 if i%2 else 1)
        pts.append((x+slim*r*cos(h),y+r*sin(h)))
    p.block(pts,c,jit=.14)

def dust(p,box,n,mask=lambda x,y:True):
    r=p.r
    for _ in range(n):
        x=r.uniform(box[0],box[2]);y=r.uniform(box[1],box[3])
        if not mask(x,y): continue
        sz=r.uniform(.5,1.15)+r.random()**4*2.52
        p.dot(x,y,sz,r.choice([cream,ice,'ffe8a5','fc9d99']),r.uniform(.4,.94))
        if r.random()<.05:spark(p,x,y,sz*3,honey,r.uniform(-.25,.26))

def strand(p,pts,w,c,edge):
    p.stroke(pts,edge,w+3,.89,.23,.08,jit=.74)
    p.stroke(pts,c,w,.94,.24,.11,jit=.44)
    a=spacing(spline(pts,12),3);d=0
    for (x,y),(xx,yy) in zip(a,a[1:]):
        st=hypot(xx-x,yy-y)
        d+=st
        if d<12 or st==0:continue
        d=0
        for k in [-1,1]:
            b=k*w*.327/st
            p.sl(x-b*(yy-y),y+b*(xx-x),x-b*(yy-y)+2*(xx-x),y+b*(xx-x)+2*(yy-y),edge,2,.9)
        if p.r.random()<.43:
            b=p.r.choice([-.13,.13,0])*w/st
            p.dot(x-b*(yy-y),y+b*(xx-x),w*.08,edge,.94)

def surround(p):
    r=p.r
    for _ in range(460):
        x,y=r.uniform(-270,1600),r.uniform(-75,960)
        p.stroke([(x,y,.28),(x+119,y-33),(x+335,y-41,.38)],r.choice(['2a6469','458080','142b4a','172743','24566b']),r.uniform(15,100),.33,.65,.84,jit=.46)
    # Thread follows the orbit on the printed star chart.
    for rad in [149,216,334,347,510,517,681,710,941,1450,1458]:
        pts=[(309+rad*cos(i*.024),452+rad*sin(i*.024)) for i in range(266)]
        p.stroke(pts,'8dc3b7',1.6,.38,.48,jit=.29)
    for j in range(24):
        u=j*pi/12
        p.sl(309+140*cos(u),452+140*sin(u),309+1430*cos(u),452+1430*sin(u),'9ac3ac',1.3,.21,jit=.32)
    for k in range(16):
        u=k*pi/8
        x,y=309+346*cos(u),452+346*sin(u)
        p.dot(x,y,4,'acdcc5',.76)
    dust(p,(0,0,1600,900),660)
    for a in [0,.79]:spark(p,309,452,58 if a else 104,'6ca59e' if a else '87bbb0',a,1)
    p.dot(309,452,26,'246170');spark(p,309,452,21,honey)
    # A winding strip of paper on the table, left over from the music box.
    for dx,dy,c,e in [(6,9,'122d3f','173349'),(0,0,'e9b87d','86556a')]:
        p.ox=dx;p.oy=dy
        strand(p,[(-28,207),(127,140),(239,170),(300,235),(256,259),(221,218),(265,137),(432,53),(497,-32)],36,c,e)
    p.ox=p.oy=0
    for x,y,s in [(34,595,23),(498,272,21),(675,580,34),(362,51,18),(98,745,15),(526,755,24),(1374,52,14),(986,50,27),(106,42,13),(575,168,11)]:
        spark(p,x+3,y+4,s,'132d40',.14)
        spark(p,x,y,s,honey,.14);p.dot(x-1,y-1,2,cream)
    for j in range(95):
        x,y=r.uniform(52,620),r.uniform(494,947)
        if y<730+.00081*(x-212)**2:continue
        p.sl(x,y,x+12,y-4,'acd4b3',1.7,.39,jit=.2)

def cover(p):
    r=p.r
    p.block([(0,0),(772,0),(772,722),(0,722)],night)
    p.block([(26,6),(755,6),(764,15),(764,703),(755,714),(26,714)],C['board'])
    for i in range(340):
        x=r.uniform(69,668);y=r.uniform(45,687)
        p.sl(x,y,min(x+r.uniform(27,181),752),max(31,y-r.uniform(16,130)),r.choice(['735293','302a65','262458','996499']),r.uniform(7,65),.23,.71,.67,tip=.14)
    for i in range(90):
        x=r.uniform(104,597); y=575-.26*x+r.gauss(0,33)
        p.stroke([(x-40,y+22,.23),(x+42,y-24),(x+137,y-49,.13)],r.choice(['f4a690','e291a1','cfa4db','a091cd','98cfe2']),r.uniform(11,87),.27,.67,.91)
    dust(p,(64,17,745,705),550,lambda x,y:(y>279 and y<597 or x<132 or x>679))
    for n in range(130):
        x=r.uniform(77,718);y=571-.26*x+r.gauss(0,31)
        p.dot(x,y,r.uniform(1,3),r.choice([ice,honey,'fee6dc']),.82)
    for y in (596,605):
        pts=[(x,y+12*sin(x*.0125)) for x in range(144,678,7)]
        p.stroke(pts,'e0a478',1.7,.78,.42,jit=.42)
    for x,y,d in [(134,255,19),(691,211,12),(714,87,19),(87,516,15),(716,516,26),(284,296,11),(624,291,18),(130,88,13),(691,600,11),(108,584,11)]:
        spark(p,x,y,d,'ffd580',.15)
    p.stroke([(27,7),(31,160),(31,491),(30,715)],night,33)
    for i,c,d in [(13,'805789',4),(43,'b98288',5),(50,'d39a85',2)]:
        p.sl(i,10,i,711,c,d,.8,.47,jit=.51)
    for y in [59,69,655,665]:
        p.sl(2,y,46,y+1,'db9874',4,.91,.34)

def margin(p,reverse):
    pass
