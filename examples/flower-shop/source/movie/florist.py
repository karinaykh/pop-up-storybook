"""Flowers, rain and little packages shared by the table, jacket and pop-ups."""
from paint import *
ink='223648';snow='fff9e3';pine='1c5750';red='ca3757';gold='ffc34f'
roses=[('b32150','ee4966','ff9382'),('b3275d','fa7182','ffc2a3'),('b73246','ff6365','ffaf7d'),('cf721e','ffb127','ffe27d')]
def roto(x,y,t=0,s=1):
    c=cos(t)*s;d=sin(t)*s
    return lambda u,v:(x+c*u-d*v,y+c*v+d*u)
def path(m,points):return [m(*v) for v in points]
def tulip(p,x,y,s=1,a=0,col=0):
    """Wrap a fluted outer petal over two cupped inner petals. Origin is calyx."""
    dp,md,lt=roses[col]
    m=roto(x,y,a,s)
    def patch(q,c,o=1):p.shape(path(m,q),c,o,.19,a+.6,jit=.2*s)
    def br(q,c,z,o=1,d=.31):p.stroke(path(m,q),c,s*z,o,d,.45)
    patch([(-2,1),(-17,-4),(-28,-20),(-30,-46),(-27,-57),(-16,-52),(-11,-54),(0,-65),(13,-51),(28,-59),(31,-44),(26,-16),(16,-5)],dp)
    patch([(-15,-30),(-10,-48),(0,-64),(10,-52),(15,-29),(7,-10)],lt)
    patch([(-1,-4),(-6,-26),(3,-40),(26,-58),(26,-25),(12,-7)],md)
    patch([(2,-2),(-16,-7),(-26,-22),(-29,-55),(-14,-46),(0,-33),(12,-9)],md)
    patch([(-8,-1),(-2,-25),(8,-35),(19,-42),(30,-54),(29,-29),(23,-11),(11,-3)],blend(md,dp,.29))
    br([(-19,-45),(-16,-29),(-7,-17)],lt,6,.68,.29)
    br([(25,-42),(20,-32),(11,-24),(7,-14)],lt,7,.58,.52)
    br([(27,-29),(19,-16),(10,-7)],dp,3,.66)
    br([(-18,-50),(-6,-42),(-2,-36)],snow,2,.52)
    br([(1,-58),(-4,-51),(-5,-47)],snow,3,.58)
    for _ in range(round(7*s)):
        u=p.r.uniform(-21,18);v=p.r.uniform(-37,-18)
        p.sl(*m(u,v),*m(.84*u,v+4),p.r.choice([dp,lt]),s*p.r.uniform(.8,2.4),.56,.57,.8,tip=.16)
def leaf(p,x,y,u,v,w,c='3f9365',lt='a7c95e',bend=.15):
    d=hypot(u-x,v-y);a=atan2(v-y,u-x)
    m=roto(x,y,a)
    b=w*bend
    p.shape(path(m,[(0,0),(.28*d,-.36*w+b),(.65*d,-.38*w+2*b),(d,0),(.81*d,.2*w+b),(.44*d,.47*w+b),(.18*d,.32*w)]),c,.99,.17,a)
    p.shape(path(m,[(.04*d,0),(.45*d,b+w*.08),(.65*d,b*1.5),(.95*d,.07*w),(.54*d,.37*w+b)]),lt,.63,.35,a)
    p.stroke(path(m,[(.04*d,0),(.37*d,b),(.66*d,1.42*b),(.98*d,0)]),lt,w*.062,.79,.29,.35)
    if w>=24:
        for j in (1,-1):
            p.stroke(path(m,[(.29*d,j*w*.18+b),(.47*d,j*w*.28+b),(.69*d,j*w*.19+b)]),blend(c,lt,.55),w*.08,.69,.56,.63)
def daisy(p,x,y,r,col=snow,eye='ec8c21',n=8):
    for i in range(n):
        a=i*TAU/n+p.r.uniform(-.13,.13)
        m=roto(x,y,a,r)
        p.oval(*m(.59,0),r*p.r.uniform(.41,.58),r*.23,p.r.choice([col,col,tone(col,-10)]),1,.22,a)
        if r>=12:p.sl(*m(.3,0),*m(.77,.01),blend(eye,col,.58),r*.13,.83,tip=.3)
    p.dot(x,y,r*.37,tone(eye,-26))
    p.dot(x-r*.05,y-r*.08,r*.3,eye)
    p.oval(x-r*.09,y-r*.19,r*.15,r*.09,'ffe984')
def bow(p,x,y,s,a=0,c='e94854',lt='ff8d72'):
    m=roto(x,y,a,s)
    for i in (-1,1):
        p.block(path(m,[(i*3,0),(i*14,6),(i*37,44),(i*24,41),(i*20,51)]),tone(c,-20))
        p.shape(path(m,[(0,0),(i*25,-19),(i*42,-22),(i*44,-4),(i*40,11),(i*25,10)]),c)
        p.stroke(path(m,[(i*5,0),(i*26,-13),(i*39,-19)]),lt,s*4,.81)
        p.oval(*m(i*29,2),s*12,s*4,tone(c,-35),a=a+.1*i)
    p.oval(x,y,s*11,s*12,lt)
    p.sl(*m(-6,-7),*m(-5,6),snow,s*3,.6)
def bouquet(p,x,y,s=1,a=0,daisies=False):
    m=roto(x,y,a,s)
    for j in range(8):
        t=j*2/7-1
        leaf(p,*m(0,12),*m(t*86,-72+abs(t)*28),s*27,['387859','266755','488855'][j%3],'aacc71',t*.45)
    for j,(dx,dy,t) in enumerate([(-45,-64,-.44),(0,-82,.025),(47,-57,.48)]):
        p.sl(*m(-dx*.39,28),*m(dx,dy-9),'155045',s*8)
        p.sl(*m(-dx*.36,28),*m(dx+2,dy-9),'80b154',s*3)
        if daisies:daisy(p,*m(dx,dy-15),s*33,n=9)
        else:tulip(p,*m(dx,dy),s*.87,t+a,[0,1,2][j])
    p.block(path(m,[(-71,-53),(3,-24),(72,-49),(12,35),(-17,34)]),'ebac5a')
    p.block(path(m,[(-70,-53),(11,-18),(-15,36)]),'ffda8b')
    p.block(path(m,[(70,-49),(-29,-19),(-15,34),(12,35)]),'fff1bd')
    p.sl(*m(62,-44),*m(-23,-18),snow,4*s)
    bow(p,x,y,s*.88,a,'c22d43','ff6d57')
def cloud(p,x,y,s=1,pink=False):
    """Offset bumpy lobes with a scallop beneath the mouth."""
    m=roto(x,y,0,s)
    base,lo,hi,edge,shine=('ffa9aa','e68090','ffd3bf','c96579','ffe7d2') if pink else ('b8d6eb','84a8ca','daebf4','507497','fffdf2')
    points=[(-155,56),(-178,34),(-181,7),(-166,-20),(-141,-30),(-124,-27),(-113,-53),(-91,-65),(-68,-66),(-54,-58),(-41,-82),(-13,-99),(19,-101),(51,-90),(75,-65),(79,-48),(101,-59),(125,-57),(146,-41),(150,-16),(169,-11),(187,12),(184,42),(166,64),(135,73),(112,72),(97,89),(72,95),(37,92),(17,80),(-2,93),(-35,98),(-66,88),(-77,75),(-103,80),(-129,75)]
    for k,dy,col in ((1.044,3,snow),(1.014,3,edge),(1,0,lo)):
        p.shape(path(roto(x,y+dy*s,0,s*k),points),col,1,.14,.26,jit=.35*s)
    p.shape(path(m,[(u,v-(min(20,v*.46) if v>0 else 0)) for u,v in points]),base,1,.14,.19)
    for u,v,r in [(-133,13,46),(-79,-25,39),(11,-28,71),(109,-17,41),(143,22,39)]:
        p.oval(*m(u,v),r*s,(r-1)*s,hi,.94,.3)
    p.oval(*m(0,19),127*s,55*s,hi,.99,.24)
    p.oval(*m(-18,8),94*s,53*s,hi,.87,.34)
    for u,v,r in [(-130,11,34),(-81,-25,34),(9,-26,64),(105,-16,34)]:
        p.stroke([m(u+r*cos(t),v+r*sin(t)) for t in [3.2,3.74,4.2,4.71,5.03]],shine,10*s,.92,.38,.68)
        p.sl(*m(u-19,v-9),*m(u-7,v-15),shine,s*5,.68,.54,.42)
    for j in range(19):
        u=p.r.uniform(-104,112);v=p.r.uniform(50,77)-abs(u)*.088
        p.sl(*m(u,v),*m(u+12,v-6),p.r.choice([lo,hi]),5*s,.6,.48,.75,tip=.22)
    for sg in [-1,1]:
        p.oval(*m(sg*86,28),25*s,13*s,'f48185',.78,.48)
        for j in range(3):
            u=sg*85-10+j*10
            p.sl(*m(u,26),*m(u-4,32),'e06463',s*2.7,.82)
def rain(p,x,y,s,col='447fa4',angle=0):
    m=roto(x,y,angle,s)
    p.shape(path(m,[(0,-24),(7,-11),(12,2),(10,12),(0,17),(-9,14),(-12,2),(-7,-10)]),col)
    p.stroke(path(m,[(-2,-10),(-6,1),(-5,7)]),snow,3.5*s,.93)
