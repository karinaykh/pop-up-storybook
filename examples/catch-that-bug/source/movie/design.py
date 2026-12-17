"""A dark pond made of brushstrokes. The book lies between floating lilies."""
from paint import *
import json
palette=json.loads(Path(__file__).with_name('design.json').read_text())
C=palette
G=json.loads(Path(__file__).with_name('geometry.json').read_text())[C.get('format','landscape')]

def polar(x,y,r,a,ratio=1):
    return x+r*cos(a),y+r*sin(a)*ratio

def pad(p,x,y,r,a,depth=0):
    ratio=.76
    col=['#207169','#316b60','#19545b','#2b8271'][depth]
    d=pi*.11
    edge=[polar(x,y,r*p.r.uniform(.97,1.03),a+d+(TAU-2*d)*j/46,ratio) for j in range(47)]
    shape=[(x,y)]+edge
    p.block([(u+5,v+12) for u,v in shape],'#082939',.65,jit=.56)
    p.block(shape,col,.97,jit=.42)
    p.stroke(edge[:30],blend(col,'#d5dc7e',.55),3.2,.67,.26,.35,jit=.58)
    for j in range(15):
        theta=a+d+.1+j*(TAU-2*d-.2)/14
        st=polar(x,y,r*p.r.uniform(.06,.2),theta+.03,ratio)
        mx=polar(x,y,r*.53,theta+.06*sin(j*.72),ratio)
        ed=polar(x,y,r*.94,theta,ratio)
        p.stroke([(*st,.24),(*mx,.85),(*ed,.8)],p.r.choice(['#6c9c6a','#0a2c47','#a2c57d']),r*.138,.27,.56,.9,jit=.8)
        if j%2:
            p.stroke([(*st,.88),mx,(*ed,.1)],'#c1db87',r*.019,.42,.32,.42,jit=.43)
    p.dot(x,y,r*.035,'#c9d67c',.67)
    for xx,yy,k in [(-.28,-.39,.09),(-.4,-.28,.043),(.33,.22,.053)]:
        X=x+r*xx;Y=y+r*yy;R=r*k
        p.oval(X+2,Y+4,R,R*.78,'#153745',.72)
        p.oval(X,Y,R,R*.78,'#73bfa5',.78)
        p.dot(X-R*.4,Y-R*.25,R*.3,'#fdffe2',.91)

def blossom(p,x,y,s,phase=-.05,coral=True):
    rose=['#d94b5a','#f98c72','#ffd6a5','#fff7d8'] if coral else ['#83589f','#aa88c9','#d3bddb','#fff9e4']
    for i in range(2):
        for j in range(10-i*3):
            a=phase+TAU*j/(10-i*3)+.36*i
            r=s*(1-i*.32)*p.r.uniform(.91,1.07)
            pts=[polar(x,y,r*d,a+u,.76) for u,d in [(-.35,.17),(-.29,.55),(-.18,.78),(-.02,.96),(0,1.04),(.2,.8),(.3,.53),(.21,.17)]]
            p.shape(pts,rose[i],jit=.36)
            p.stroke([(*polar(x,y,r*.11,a-.15,.76),.5),(*polar(x,y,r*.57,a-.056,.76),1),(*polar(x,y,r*.94,a,.76),.11)],rose[i+2],s*.18,.79,.35,.35)
    p.oval(x,y,s*.22,s*.18,'#e77c32')
    for _ in range(17):
        p.dot(*polar(x,y,s*p.r.uniform(.04,.22),p.r.random()*TAU,.76),p.r.uniform(.019,.056)*s,p.r.choice(['#ffda64','#ffeaaa','#ffc541']))

def ripple(p,x,y,r,k=1):
    for j in range(3):
        a=p.r.random()*TAU
        pts=[polar(x,y,r*(.78+.14*j),a+.16*n,.54) for n in range(26)]
        p.stroke([(*u,sin(pi*i/25)**.66) for i,u in enumerate(pts)],['#89d7b9','#75c8bb','#c5ce91'][j],3.5*k,.63,.36,.58,jit=.5)

def surround(p):
    r=p.r
    for j in range(285):
        x=r.uniform(-430,1630); y=r.uniform(-28,944)
        p.stroke([(x,y,.25),(x+243,y-19,.95),(x+461,y-28,.38)],r.choice(['#1d6464','#14304b','#0c303f','#4c9180']),r.uniform(5,95),.28,.48,.86,jit=.9)
    for j in range(115):
        x=r.uniform(-20,1600);y=r.uniform(-25,955)
        p.sl(x,y,x+r.uniform(10,184),y-r.uniform(-2,10),r.choice(['#59958f','#268388','#17394a']),r.uniform(2,10),r.uniform(.3,.65),.49,.81,tip=.11,jit=.67)
    for a in [(343,437,268),(574,148,100),(71,583,123),(683,794,165),(1386,13,128),(1579,745,128)]:
        ripple(p,*a)
    for xx,yy,rr,aa,dd in [(3,48,215,.36,2),(212,84,139,1.56,1),(53,225,94,.82,0),(784,-24,127,.89,3),(640,24,68,.67,2),(1560,60,129,2.57,1),(1610,206,99,3.85,0),(43,905,245,-.61,2),(299,830,130,-1.89,0),(476,902,83,-.51,1),(1368,967,137,-2.18,1),(1534,924,135,3.84,0),(378,441,173,-.32,3),(539,582,77,-.79,1),(206,521,77,.44,2)]:
        pad(p,xx,yy,rr,aa,dd)
    for a in [(123,168,95,.25,False),(178,794,90,.53),(1504,16,79,.1,False),(330,405,122,.2)]:
        blossom(p,*a)
    # A narrow ring of first stars, reflected away from the binding.
    for x,y,k in [(628,342,3),(514,283,5),(550,332,2),(437,640,3),(279,614,4),(173,327,4),(193,371,2),(674,567,6),(657,603,3),(532,79,4),(1307,54,4),(1490,874,3),(765,895,4)]:
        p.dot(x,y,k*2.4,'#e8bd59',.18)
        p.dot(x,y,k,'#ffd57c',.89)

def cover(p):
    w,h=772,722
    p.block([(-3,0),(w-12,0),(w,11),(w,h-9),(w-11,h),(-2,h)],C['spine'])
    p.block([(19,6),(w-17,6),(w-7,16),(w-7,h-15),(w-16,h-7),(20,h-7)],C['board'])
    for j in range(210):
        x=p.r.uniform(46,w-46);y=p.r.uniform(19,h-25)
        p.sl(x,y,max(46,x-p.r.uniform(-20,45)),min(y+p.r.uniform(30,220),h-20),p.r.choice(['#265577','#526b83','#102342','#1a7c77']),p.r.uniform(10,38),.21,.54,.85,tip=.21)
    # Ultramarine wash and sewn spine.
    p.sl(22,8,23,h-9,C['spine'],36,1,.15,.6)
    p.sl(42,14,43,h-17,'#64a79d',3,.85,.37,.45)
    for y in range(27,h-19,22):
        p.sl(25,y,26,y+10,'#dca957',2.8,.83,.23,.44)
    for y in range(375,682,19):
        x=p.r.uniform(87,395)
        p.sl(x,y,805-x,y+p.r.uniform(-3,5),'#499296',p.r.uniform(9,40),.5,.63,.78,tip=.22)
    for x,y,r in [(406,472,231),(422,505,201)]:
        ripple(p,x,y,r,.97)
    for a in [(127,628,70,-.7,2),(257,662,129,-1.1,0),(557,667,118,-1.75,1),(695,619,65,-2.4,2)]:
        pad(p,*a)
    for xx,yy in [(115,319),(668,308),(166,418),(618,497),(230,323),(579,369),(316,572),(518,542),(215,502),(652,385),(92,502),(286,411)]:
        p.dot(xx,yy,p.r.uniform(3,7),'#ffcd67',.85)
    for side in [1,-1]:
        for j in range(6):
            x=391+side*(315-p.r.uniform(9,80));y=678
            h=p.r.uniform(130,338)
            p.stroke([(x,y,1),(x+side*30,y-75),(x+side*p.r.uniform(-35,91),y-h,.045)],p.r.choice(['#549676','#72b58c','#2d7a72']),p.r.uniform(16,35),1,.38,.33)
    for a in [(131,638,79,.1),(665,638,83,0)]:
        blossom(p,*a)
    # Return the cover to the same board outline at the fore-edge.
    p.block([(764,2),(773,4),(773,722),(764,722)],C['spine'])
    p.block([(0,714),(774,714),(774,724),(0,724)],C['spine'])

def margin(p,reverse):
    pass
