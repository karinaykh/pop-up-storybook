"""Paint the cast and scenery here. A swatch tests the hinge before art is ready."""
from paint import *
from design import palette as C

def swatch(p):
    for i in range(11):
        x=12+i*20
        p.stroke([(x,189,.85),(x+1,103),(x+17,31+15*sin(i*.6),.76)],
                 blend(C['ink'],C['accent'],i/10),27,.98,.39,.87)

def paint(s):
    s.put('swatch',242,205,swatch,57)
