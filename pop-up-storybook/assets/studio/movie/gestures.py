"""Small character paintings. Coordinates run from the cuff towards the fingers.

The open palm and the back of the hand have opposite thumb placements. On
the teaching, page, and singing poses the edge of the hand turns towards us.
A grip has two paintings, one to either side of what the character holds.
"""
from math import sin, cos, pi
from paint import blend

skin='ffc793';apricot='f6ac79';line='d77453';honey='f1a16c';light='ffdfae'
def wash(p,shape,colour=skin,edge='df815a',q=1.42):
    if edge:
        p.shape([(x+.42,y+q)for x,y in shape],edge,.98,.2,1.3,.69,.09)
    p.shape(shape,colour,1,.15,1.36,.76,.08)
def crease(p,*points,w=2.1,col=line,opacity=.91):
    p.stroke([(x,y,.19 if i==0 else 1 if i==1 else .51) for i,(x,y) in enumerate(points)],col,w,opacity,.26,.18,.61)
def sheen(p,*points,w=3.1):
    crease(p,*points,w=w,col=light,opacity=.94)
def nail(p,x,y,r=0,w=2.1):
    p.oval(x,y,w,2.4,'ffe7bb',.85,.32,a=r)
def repose(p,stretch=0):
    # Back of the left hand as seen by the reader. Soft, uneven fingertips.
    c=stretch
    wash(p,[(-12,-9),(11,-8),(12,4),(17,15),(17,28),(16,36+c),
            (14,40+c),(10,40+c),(7.8,37+c),(7,43+c),(4,47+c),(0,46+c),(-2,43+c),
            (-4,48+c),(-8,49+c),(-11,46+c),(-11.7,43+c),(-15,45+c),(-19,43+c),
            (-19.6,37+c),(-19,21),(-23.4,27),(-28,29),(-32,26),(-31,20),
            (-24,11),(-15,6)])
    crease(p,(-16,15),(-18,19),(-19,25))
    for x,y in [(7.8,37),(-2,43),(-11.7,43)]:
        crease(p,(x+.4,y-14+c),(x,y-7+c),(x,y+1+c),w=1.9)
    sheen(p,(-15,12),(-5,9),(6,13),w=4.8)
    for x,y in [(13,35),(3,41),(-7,43),(-16,39)]:nail(p,x,y+c)
    p.sl(12,17,14,29,'f9b17f',3,.76,tip=.21)
def rest(p):
    wash(p,[(-11,-11),(11,-11),(12,2),(15,11),(16,20),(14,32),
            (10,37),(5,35),(2,41),(-2,43),(-6,42),(-7,40),(-12,43),(-16,41),
            (-16,38),(-18,34),(-15,20),(-22,26),(-26,26),(-29,22),(-26,17),
            (-20,11),(-14,5)])
    p.stroke([(-16,37,.52),(-13,40),(-8,37),(-3,41),(2,38),(6,34,.16)],apricot,3.4,.87)
    crease(p,(-13,14),(-15,21),(-17,29))
    crease(p,(8,22),(7,30),(5,35))
    crease(p,(-3,25),(-5,32),(-7,41))
    crease(p,(-9,27),(-11,34),(-15,37),w=1.52)
    sheen(p,(-11,11),(-2,8),(8,13),w=4.2)
    sheen(p,(-14,22),(-14,27),(-15,31))
def hello(p):
    # Palm showing, thumb to the reader's left when raised.
    wash(p,[(-11,-10),(11,-10),(13,3),(17,10),(26,15),(31,20),(30,24),
            (26,26),(17,23),(20,40),(17,46),(12,46),(9,41),(7,48),(3,52),
            (-2,52),(-4.6,49),(-6,45),(-10,48),(-15,46),(-16,41),(-15.5,34),
            (-20,39),(-24,38),(-26,34),(-23,25),(-20,15),(-15,6)])
    crease(p,(7,11),(9,16),(17,23))
    crease(p,(7,26),(9,34),(9,43))
    crease(p,(-3,27),(-4,36),(-6,46))
    crease(p,(-12,24),(-14,30),(-16,37))
    crease(p,(-16,27),(-9,25),(-3,25),w=2,col='e99165')
    p.oval(9,10,5,5,'f7a477',.49)
    sheen(p,(18,13),(25,16),(29,20))
    sheen(p,(13,28),(15,36),(15,43))
    sheen(p,(-20,23),(-18,15),(-16,12))
def invite(p):
    # Palm up, in three-quarter view. The raised thumb is foreshortened.
    wash(p,[(-10,-10),(11,-10),(12,3),(18,14),(20,23),(16,28),(11,26),
            (7,21),(6,26),(10,41),(8,46),(4,47),(1,45),(-2,50),(-7,51),
            (-10,48),(-12,43),(-16,41),(-19,32),(-18,19),(-13,6)])
    crease(p,(-4,8),(3,13),(6,22),w=2.4)
    crease(p,(-3,26),(-1,35),(1,46),w=2)
    crease(p,(-11,24),(-10,35),(-7,42),w=1.97)
    crease(p,(-17,23),(-16,32),(-13,41),w=1.6)
    p.oval(4,13,7.2,6.9,'f09a65',.29)
    sheen(p,(12,8),(16,16),(16,23),w=3.7)
    sheen(p,(3,29),(5,35),(6,43),w=3.4)
def keys(p,reach):
    # A foreshortened hand with a rolled index finger. Tip is (0,46).
    u=reach
    wash(p,[(-12,-12),(11,-12),(12,0),(21,9),(25,17),(28,24),
           (27,29),(23,30),(21,28),(20,33),(17,35),(14,34),(13,32),
           (12,37),(9,39),(6,38),(5,36),(4,41+u),(1,44.6+u),
           (-3,44.5+u),(-6,41+u),(-6,33),(-9,24),(-15,28),(-18,34),
           (-23,35),(-26,31),(-25,26),(-17,13),(-12,4)])
    crease(p,(-12,16),(-11,20),(-8,25),w=2.2)
    p.stroke([(-23,28,.49),(-21,32),(-18,31,.34)],apricot,3.6,.83)
    crease(p,(-5,16),(3.5,25),(5,37),w=2.46)
    crease(p,(4,14),(11,22),(13,34),w=2.19)
    crease(p,(13,13),(19,20),(21,29),w=2)
    sheen(p,(-17,15),(-8,8),(4,8),w=4.3)
    sheen(p,(-7,17),(-3,22),(-1,31))
    sheen(p,(4,18),(8,23),(9,28))
    nail(p,-1,39+u)
    nail(p,9,34,w=1.78)
def ponder(p):
    # Fingertips folded under, one knuckle a little higher to rest the chin.
    wash(p,[(-10,-10),(10,-10),(12,4),(18,12),(20,23),(17,31),(13,33),
            (9,32),(5,36),(-1,35),(-4,34),(-8,38),(-14,37),(-18,31),
            (-17,26),(-23,27),(-25,23),(-21,14),(-15,8)])
    p.stroke([(-18,30,.15),(-13,34),(-6,30),(-1,31),(6,27),(12,29),(17,23,.29)],apricot,5.9,.69)
    crease(p,(-14,15),(-18,20),(-18,27))
    crease(p,(-7,24),(-5,29),(-4,35))
    crease(p,(4,21),(7,26),(9,34))
    sheen(p,(-12,18),(-11,23),(-10,29),w=4)
    sheen(p,(-12,7),(-3,6),(10,13),w=4)
def pinch(p):
    # The gold thread exits at (0,46) where finger and thumb meet.
    wash(p,[(-10,-10),(11,-10),(12,2),(16,10),(20,22),(19,29),
            (15,31),(11,28),(10,34),(6,36),(0,34),(-3,29),(-8,36),
            (-5,40),(1,40),(4,43),(1,47),(-8,47),(-17,41),(-21,31),(-18,18),(-13,7)])
    crease(p,(2,13),(10,19),(12,29))
    crease(p,(-11,19),(-5,24),(-1,33))
    wash(p,[(-4,6),(9,11),(15,20),(13,30),(7,42),(2,47),(-3,47),(-5,43),(-2,36),(1,29),(1,22),(-6,15)],'ffc68d',line,1.05)
    crease(p,(-7,13),(0,20),(1,27),w=2.1)
    sheen(p,(3,11),(9,19),(10,27),w=3.5)
    nail(p,2,40,.4)


def cradle(p):
    # The far side of a handle or page. The wrist joins along a
    # short flared band even when the hand turns away from the forearm.
    wash(p,[(-11,-11),(11,-11),(12,3),(18,10),(21,22),(18,33),(12,38),
            (-1,40),(-14,37),(-18,29),(-18,16),(-13,6)],'f3a577')
    p.shape([(-11,-12),(10,-12),(13,8),(6,16),(-12,17)],skin)
def page(p):
    # Thumb laying a leaf down while the other fingers support it below.
    wash(p,[(-11,-9),(10,-9),(14,2),(12,16),(6,23),(-3,35),(-10,38),
            (-15,35),(-15,30),(-10,22),(-18,16),(-16,6)])
    crease(p,(-9,28),(-7,22),(0,14))
    nail(p,-10,31,.5,w=2.89)
    sheen(p,(-12,20),(-6,14),(4,7),w=4)

def crook(p):
    # Index and middle fingers seen in the opening of the handle.
    wash(p,[(-11,-10),(10,-10),(11,0),(16,8),(16,24),(15,31),
            (12,36),(7,38),(3,37),(-3,40),(-12,36),(-15,27),(-15,14),(-11,1)],
            'ffb47e','bf644d',1.24)
    crease(p,(2,36),(3,31),(-1,26),w=1.9,col='da7954')
    sheen(p,(9,35),(10,33),(10,30))
def handle(p):
    # The first cup, reached from the side. The soft downward curves
    # of the bent fingers follow one another into the hollow of the ear.
    wash(p,[(-12,-10),(11,-10),(12,0),(18,9),(20,17),(20,25),
            (17,34),(14,39),(9,39),(6,35),(8,25),(4,22),(2,26),
            (3,35),(0,40),(-5,40),(-8,37),(-14,37),(-18,33),
            (-21,27),(-21,17),(-18,10),(-12,2)],skin,'ce7854',1.49)
    crease(p,(4,12),(8,17),(8,25),w=2.18)
    crease(p,(-4,15),(-1,21),(2,33),w=2.13,col='df8759')
    crease(p,(-10,18),(-8,25),(-8,37),w=2.1)
    crease(p,(-17,17),(-14,23),(-14,35),w=1.86)
    nail(p,13,33,.17,3.11)
    sheen(p,(12,7),(17,17),(15,31),w=3.66)
    sheen(p,(-13,8),(-10,4),(2,5),w=4.41)
    sheen(p,(-6,28),(-4,32),(-4,36),w=2.67)
def toast(p):
    # The second grip approaches from above. It is her other hand.
    # The thumb is on the cup side as the fingers close from outside.
    wash(p,[(-11,-11),(11,-11),(12,3),(18,9),(20,19),(18,29),
            (14,33),(10,32),(8,36),(3,37),(0,35),(-1,38),(-5,38),
            (-10,34),(-10,26),(-13,25),(-16,30),(-21,32),(-25,29),(-25,24),
            (-20,14),(-17,10),(-12,3)],skin,'c8714b',1.74)
    crease(p,(-12,13),(-13,19),(-13,25),w=1.96)
    crease(p,(-5,18),(-1,24),(0,36),w=2.18)
    crease(p,(4,16),(8,23),(10,32),w=2.06)
    crease(p,(12,13),(16,21),(17,28),w=1.75,col=apricot)
    nail(p,-20,25,.54,2.81)
    sheen(p,(-19,16),(-11,8),(-5,6),w=4.14)
    sheen(p,(-10,20),(-6,26),(-5,33),w=3.86)
    sheen(p,(1,16),(4,22),(5,33),w=3.1)
def grasp(p):
    # Curled fingers wrapped over the shaft of the magnifying glass.
    wash(p,[(-12,-10),(12,-10),(14,2),(19,9),(23,21),(21,31),
            (20,39),(16,43),(10,42),(8,39),(5,44),(0,45),(-5,43),
            (-9,46),(-16,43),(-18,37),(-22,36),(-25,31),(-22,15),(-16,7)])
    p.stroke([(-23,27,.36),(-19,34),(-12,34),(-6,39),(6,36),(12,37),(19,29,.29)],'f1a06e',9,.71,.35)
    for x in (-14,-5,6):
        crease(p,(x-2,16),(x+1,28),(x+1,39),w=2.6)
    wash(p,[(-16,17),(-11,8),(-5,7),(4,12),(11,20),(10,26),(5,28),(-7,20),(-14,21)],'ffc48c',line,1.2)
    sheen(p,(-5,10),(1,13),(7,19),w=3.87)
    nail(p,6,22,.81,2.74)
def upper(p,fox):
    p.ox=41;p.oy=35
    c,hi,rim,lit=(('ffebbc','fff3d1','ca9159','fffae1') if fox else ('dc5136','e45a37','c34332','ff8248'))
    p.shape([(-25,2),(-19,-20),(-6,-28),(12,-25),(25,-7),(24,39),(22,96),(16,114),(-3,122),(-19,115),(-23,93)],rim,jit=.36,direction=1.59)
    p.shape([(-23,1),(-16,-19),(-2,-26),(15,-21),(23,-3),(21,51),(16,104),(1,116),(-15,105),(-21,78)],c,jit=.32,direction=1.63)
    p.stroke([(-15,75,.25),(-12,16),(-5,-12,.5),(13,-12,.1)],hi,16,.96,.33,.77)
    p.stroke([(-13,69,.13),(-11,21),(-4,-12,.21)],lit,7,.81,.45,.75)
    p.sl(18,28,16,79,rim,4.2,.52,.48,tip=.35)
    if not fox:
        p.stroke([(12,85,.07),(8,78),(-3,75,.08)],'c04030',4.8,.64)
        p.stroke([(12,89,.25),(8,81),(-4,80,.11)],'f37643',3.4,.73)
def lower(p,fox):
    p.ox=41;p.oy=35
    c,hi,rim,lit=(('ffebbc','fff3d1','cf975a','fffae2') if fox else ('da5036','e95e3a','b73b31','f87a40'))
    p.shape([(-20,-2),(-14,-15),(4,-20),(18,-8),(22,34),(18,89),(13,98),(-13,98),(-18,82),(-21,24)],rim,jit=.38,direction=1.44)
    p.shape([(-20,-7),(-13,-18),(2,-20),(18,-11),(19,2),(15,37),(12,93),(-13,94),(-20,48)],c,jit=.29,direction=1.48)
    p.stroke([(-11,-11,.45),(-9,21),(-11,78,.27)],hi,17,.94,.34,.81)
    p.stroke([(-11,-9,.1),(-9,8),(-7,48),(-11,83,.16)],lit,8,.84,.44,.64)
    p.stroke([(-18,19,.22),(-12,10),(-3,8,.04)],rim,5,.57,.39,.83)
    p.stroke([(-19,25,.11),(-13,15),(-2,11,.07)],lit,4.2,.76,.36)

def cuff(p,fox):
    p.ox=33;p.oy=33
    p.shape([(-21,-19),(-11,-22),(15,-22),(22,-19),(22,1),(15,4),(-17,4),(-21,2)],'bc6c40',jit=.35,n=2)
    p.shape([(-21,-19),(-10,-21),(13,-21),(21,-19),(20,0),(15,2),(-17,2),(-21,0)],'efbc73' if fox else 'ffe8b9',jit=.12,n=2)
    p.sl(-19,-15,18,-16,'b57040' if fox else 'f9b264',3.8,.98,.33,.78)
    p.sl(-17,-9,3,-9,'fbd284' if fox else 'fff8d5',6.1,.96,.29,.86)
    p.sl(15,-13,15,-1,'d68d55' if fox else 'ffc980',5.9,.94,.33)
    p.dot(11,-8,4.2,'a26239' if fox else 'd7804b')
    p.dot(10.3,-8.8,2.9,'ffe6aa' if fox else 'fdb340')
    p.dot(9.4,-9.8,1.4,'fff1c8')
def paint(s):
    hands={'Rest':rest,'Ease':repose,'Hello':hello,'Open':invite,'Key':lambda p:keys(p,0),
           'Think':ponder,'Pinch':pinch,'Under':cradle,'Glass':grasp,'Page':page,'Cup':handle,'Loop':crook,'Toast':toast}
    for name,fn in hands.items():
        def single(p):p.ox=48;p.oy=24;fn(p)
        s.put('kaHand'+name,96,88,single,seed=207+len(name),rough=.42,blur=.36,cotton=.8)
    for key,fn in [('Free',lambda p:toe(p,'free')),('Hold',lambda p:toe(p,'loose')),('Hook',pawhook),('Offer',paw_offer)]:
        def one(p):p.ox=48;p.oy=24;fn(p)
        s.put('paPaw'+key,96,87,one,seed=363+len(key),rough=.51,blur=.38)
    for tag,fox in [('ka',False),('pa',True)]:
        s.put(tag+'Upper',82,170,lambda p:upper(p,fox),114,rough=.79,blur=.53)
        s.put(tag+'Lower',82,170,lambda p:lower(p,fox),72,rough=.79,blur=.53)
        s.put(tag+'Cuff',66,57,lambda p:cuff(p,fox),520,rough=.51,blur=.37)


# Small teacher, dark plum fur like the ear tips. No palm markings on
# the backs of the paws. Little separated knuckles, a turned-in thumb.
plum='422737';umber='64353a';russet='8d4b3b';glint='ce7950'
def toe(p,mode):
    if mode=='loose':
        shape=[(-15,-6),(15,-6),(19,5),(23,14),(22,26),(17,33),
              (12,34),(10,38),(3,42),(-4,41),(-8,38),(-13,39),
              (-19,35),(-21,28),(-24,22),(-24,15),(-20,9)]
    else:
        shape=[(-15,-7),(14,-6),(18,3),(19,9),(25,16),(25,22),
               (20,26),(16,28),(13,36),(7,41),(-2,41),(-7,39),
               (-10,36),(-17,34),(-21,26),(-22,13),(-18,4)]
    wash(p,shape,plum,'352234',1.6)
    p.shape([(x*.94-1,y*.94-.33)for x,y in shape],'613239',jit=.21,direction=1.6)
    p.shape([(-16,2),(-3,-4),(12,-1),(17,11),(11,24),(1,29),(-14,25),(-20,13)],'733b37',.83,jit=.21,direction=1.4)
    crease(p,(-6,23),(-8,33),(-10,37),col=plum,w=3.6)
    crease(p,(9,22),(10,30),(10,37),col=plum,w=3.47)
    crease(p,(-15,29),(-13,32),(-11,32),col=russet,w=3.9)
    crease(p,(-5,32),(1,36),(6,34),col=russet,w=3.7)
    crease(p,(-19,13),(-14,3),(-3,-1),col='a95a3b',w=4.1)
    for x,y in [(-12,14),(-7,10),(-4,14)]:
        p.sl(x,y,x+1,y-4,glint,2.2,.9,.32,.21,tip=.28)
    if mode=='free':
        crease(p,(14,7),(14,17),(19,25),col=plum,w=3.7)
        crease(p,(16,9),(20,13),(22,19),col=russet,w=4.7)
def pawhook(p):
    # On the near face of the sheet. Origin is the actual paper edge.
    p.shape([(-13,-12),(-2,-14),(10,-10),(17,-5),(17,3),(12,9),(1,10),(-6,13),(-13,10)],'be7754',.64,jit=.31)
    p.shape([(-16,-14),(-10,-16),(0,-16),(11,-13),(18,-6),(16,3),(10,8),(0,7),(-7,11),(-15,9)],plum,jit=.25)
    p.shape([(-15,-13),(-12,-15),(-1,-15),(11,-11),(14,-6),(11,0),(4,3),(-4,3),(-15,6)],umber,jit=.24)
    p.shape([(-16,-13),(-6,-15),(7,-12),(12,-9),(10,-6),(-4,-3),(-14,-1)],'763936')
    crease(p,(-14,-11),(-1,-12),(10,-9),col='a7583e',w=3.27)
    crease(p,(6,-8),(11,-6),(11,-3),col=glint,w=2.55)


def paw_offer(p):
    # Side of a mitten-like paw opening towards the chalkboard.
    wash(p,[(-15,-8),(13,-7),(16,2),(24,13),(25,19),(21,23),(16,22),
            (10,19),(12,32),(11,42),(6,46),(-1,45),(-7,47),(-15,42),(-19,36),
            (-23,22),(-21,7)],'4a2834','302233',1.7)
    p.shape([(-15,-6),(12,-6),(15,4),(22,13),(22,18),(19,20),(10,16),
             (5,16),(9,35),(5,42),(-4,43),(-14,38),(-20,23),(-18,7)],'693535',direction=1.12,jit=.18)
    p.shape([(-13,-2),(8,-4),(19,11),(13,12),(3,10),(-3,14),
             (-4,32),(-13,29),(-17,10)],'763a38',.92,jit=.24,direction=1.63)
    crease(p,(14,19),(6,14),(1,9),w=3.1,col=plum)
    crease(p,(1,25),(1,36),(-2,45),w=3.43,col=plum)
    crease(p,(-13,24),(-12,32),(-9,42),w=3.35,col=plum)
    crease(p,(9,21),(8,30),(7,39),w=4.2,col=russet)
    crease(p,(11,3),(16,9),(19,14),w=3.1,col='b86544')
    for x,y in [(-14,10),(-11,13),(-8,8)]:
        p.sl(x,y,x+1,y-4,glint,2,.82,.33,.38,tip=.23)
