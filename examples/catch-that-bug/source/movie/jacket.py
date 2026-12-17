"""Letter masks and a single painted jacket."""
from paint import *
from design import cover
from PIL import ImageFont,ImageDraw,ImageFilter
def print_letters(st,key,w,h,string,sz,face,index,color,baseline,seed=22,curve=0,shadow=False,spacing=0):
    s=st.s
    H=round(h*s);W=round(w*s)
    rr=random.Random(seed);mask=Image.new('L',(W,H))
    fontfile=Path('/System/Library/Fonts/Supplemental')/face
    if not fontfile.exists():
        fontfile=Path(os.getenv('STORY_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'))
        index=0
    f=ImageFont.truetype(str(fontfile),round(sz*s),index=index)
    length=f.getlength(string)+(len(string)-1)*s*spacing
    left=(W-length)*.5
    for j,k in enumerate(string):
        u=left+f.getlength(string[:j+1])-f.getlength(k)/2+spacing*j*s
        q=u/W-.5
        cy=(baseline+curve*q*q+rr.uniform(-.013,.013)*sz)*s
        a=Image.new('L',(round(sz*2*s),round(sz*2*s)))
        layer=ImageDraw.Draw(a)
        layer.text((a.width*.5,a.height*.76),k,font=f,fill=255,anchor='ms')
        angle=-q*curve*.17+rr.uniform(-1.14,1.14)
        a=a.rotate(angle,Image.Resampling.BICUBIC,center=(a.width*.5,a.height*.76))
        xy=(round(u-a.width*.5),round(cy-a.height*.76))
        mask.paste(255,xy+(xy[0]+a.width,xy[1]+a.height),mask=a)
    # Lift a small amount of the ink on the paper tooth.
    peak=Page(w,h,s,seed,color,var=1.41)
    for j in range(12):
        y=rr.random()*h
        peak.sl(0,y,w,y+rr.uniform(-27,20),tone(color,rr.choice([-19,11,-7])),rr.uniform(4,21),.63,.49,.99)
    im=peak.image(.75,.42,1.39)
    mask=mask.filter(ImageFilter.GaussianBlur(max(.18,s*.27)))
    im.putalpha(mask)
    if shadow:
        under=Image.new('RGBA',im.size,'#122f3c');under.putalpha(mask)
        out=Image.new('RGBA',im.size);out.alpha_composite(under,(int(2*s),int(4*s)));out.alpha_composite(im);im=out
    st.save(key,im,w,h)
def paint(s):
    from paper import G
    s.put('front',G['edge']+G['lip'],G['boardH'],cover,614)
