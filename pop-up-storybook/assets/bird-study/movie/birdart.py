from paint import *
from fledgling import *
def paint(s):
    def choose(fn):return lambda p:fn(p,0)
    layers=[('Ft',choose(feet)),('Key',lambda p:handle(p,213,208,1,0)),('Tail',tailA),('Crest',crestA),('Body',bodyA),('Wing',wingA),('Beak',lambda p:beak(p,493,255,0,False)),('Top',lambda p:beak(p,493,255,0,True)),('Eye',lambda p:eye(p,415,241,12.7,15.9,0)),('Blink',lambda p:eye(p,415,241,12.7,15.9,0,True))]
    for j,(k,f) in enumerate(layers):
        sm=j in [0,6,7,8,9]
        s.put('pi'+k,600,550,f,411+j,rough=.38 if sm else .72,blur=.36 if sm else .53,cotton=.8,var=1.04)
    for j,c in enumerate(['ffd064','fff3bd','dd6246','65b39c','eac48a']):
        def star(p):
            for r in (34,26,16):p.dot(44,44,r,c,.045)
            paperstar(p,44,44,25,c);paperstar(p,44,44,14,'fff5c4')
        s.put('glow'+str(j),88,88,star,j+598)
        s.put('dust'+str(j),32,32,lambda p:p.dot(16,16,8,c),j+498)
        s.put('flick'+str(j),64,28,lambda p:p.stroke([(4,15,.16),(30,12),(53,14,.52)],c,13,1,.21,.19),j+398)
    for j in range(2):
        s.put('piHappy'+str(j),600,550,lambda p:p.stroke([(397,242,.55),(415,230),(431,242,.4)],'342836',6.4,.99,.12),seed=998+j)
    def air(p):
        p.stroke([(125,74,.01),(103,40),(70,27),(32,42),(23,74),(40,95),(67,91),(76,69),(58,57),(45,70)],'ffeab4',5.7,.96,.3)
    s.put('piAir',161,122,air,194)
