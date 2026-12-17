"""Registration wash only. Design new surroundings, cloth and print for each story."""
from paint import *
import json
palette=json.loads(Path(__file__).with_name('design.json').read_text())
C=palette
G=json.loads(Path(__file__).with_name('geometry.json').read_text())[C.get('format','landscape')]

def surround(p):
    w,h=G['width'],G['height']
    for _ in range(49):
        x,y=p.r.uniform(-250,w-50),p.r.uniform(-5,h+50)
        p.sl(x,y,x+460,y-118,p.r.choice([C['light'],C['spine']]),94,.06,.58,.9)

def board(p):
    w,h=G['edge']+G['lip'],G['boardH']
    p.block([(-3,0),(w-10,0),(w,10),(w,h-10),(w-10,h),(-3,h)],C['spine'])
    p.block([(19,8),(w-16,8),(w-8,17),(w-8,h-15),(w-15,h-8),(20,h-8)],C['board'])
    for i in range(102):
        x,y=p.r.uniform(45,w-38),p.r.uniform(51,h-61)
        p.sl(x,y,x+6,min(y+206,h-25),p.r.choice([C['light'],C['spine']]),
             p.r.uniform(11,48),.06,.61,.79,tip=.46)
    p.sl(25,13,26,h-10,C['spine'],27,.98,.17,.74)
    p.sl(41,16,43,h-14,C['light'],4,.24,.41,.5)

def cover(p):
    board(p)

def margin(p,reverse):
    # Optional portrait print in leaf coordinates. Its reverse faces left.
    # The wide spread keeps both leaves plain.
    pass
