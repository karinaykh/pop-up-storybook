// A dry round brush on paper. cap is the actual capital height in paper units.
// All grain is painted once in local space. A turning page takes it along.
const D=require('./draw.cjs'), brush=require('./alphabet.cjs'), C=require('./design.json')
const {GlobalFonts}=require('@napi-rs/canvas')
const cache=new Map()
if(process.env.STORY_FONT && !GlobalFonts.registerFromPath(process.env.STORY_FONT,'StoryLettering'))
  throw Error('Unable to load STORY_FONT. Choose a readable local font file.')
const face=process.env.STORY_FONT?'StoryLettering':C.face
const pad=32
const chars=s=>Array.from(s.normalize('NFC').replace(/'/g,'’').replace(/"([^"]+)"/g,'“$1”'))
const tight=new Set('Ta To Te Tu Ty Ti Yo Ya Va Ve Vo Wa Wo Fa Fe Fi Pa Pe La LT AV AW AT VA Wa ow ro re ra rt ry oo oy TT ff'.split(' '))
function layout(s,opts={}){
 const letters=chars(s)
 const {weight=13,tracking=0,brushwork=1,slant=0,arch=0}=opts
 const print=opts.font || (letters.some(x=>x!=='*'&&x!==' '&&!brush[x])?face:null)
 const runs=[]
 let x=0,bold=false,prev='',last=0
 if(print){
   const ctx=D.surface(1,1).getContext('2d')
   ctx.font=(opts.style||'')+' 100px "'+print+'"'
   const m=ctx.measureText('H'),cap=m.actualBoundingBoxAscent||72
   const font=(opts.style||'')+' '+(10000/cap)+'px "'+print+'"'
   ctx.font=font
   for(const piece of s.split('*')){
     if(piece.length){
       const width=ctx.measureText(piece).width
       runs.push({x,piece,font,bold,width})
       x+=width
     }
     bold=!bold
   }
   return {width:x,runs}
 }
 const rand=D.seed(opts.seed??67)
 for(const c of letters){
   if(c==='*'){bold=!bold;continue}
   if(c===' '){x+=52+weight*.57;prev='';continue}
   const [width,path]=brush[c]
   const kern=(tight.has(prev+c)?-9:0)+(c==='j'?3:0)+(/[“”‘’]/.test(c)?-3:0)
   if(prev)x+=last+kern
   const f=weight*(1+(rand()-.5)*.078*brushwork+(bold ? .09 : 0))
   const turn=(rand()-.5)*.072*brushwork
   const lift=(rand()-.5)*4.3*brushwork
   const scale=1+(rand()-.5)*.043*brushwork
   runs.push({x,width,path,f,turn,lift,scale,slant,bold,c})
   x+=width
   last=weight+10.3+tracking+(c==='l'?-3:0)
   prev=c
 }
 const width=x+weight
 for(const r of runs){
   r.x+=weight/2
   const q=(r.x+r.width/2)/width-.5
   r.lift+=arch*(4*q*q-.5)
   r.turn+=8*arch*q/width
 }
 return {width,runs}
}
function paint(s,o){
 const key=JSON.stringify([s,o])
 if(cache.has(key))return cache.get(key)
 const {width,runs}=layout(s,o)
 const {color=C.ink,accent=C.emphasis,texture=.85,arch=0}=o
 const edge=pad+Math.abs(arch)+Math.abs(o.slant||0)*100
 const top=pad+Math.abs(arch)+12
 const res=o.resolution??1.5
 const c=D.surface(Math.ceil((width+edge*2)*res),Math.ceil((top+167)*res))
 const g=c.getContext('2d')
 g.scale(res,res);g.translate(edge,top)
 g.lineJoin=g.lineCap='round'
 for(const p of runs){
   const hue=p.bold?accent:color
   if(p.font){
     g.font=p.font;g.fillStyle=hue;g.textAlign='left';g.textBaseline='alphabetic'
     g.fillText(p.piece,p.x,100)
     continue
   }
   g.save()
   g.translate(p.x+p.width/2,p.lift+100);g.rotate(p.turn)
   g.transform(1,0,-p.slant,p.scale,-p.width/2+100*p.slant,-100*p.scale)
   D.L(g,p.path,hue,p.f)
   // A second narrow pass catches the lower edge of the stroke.
   g.translate(-.068*p.f,.098*p.f)
   D.L(g,p.path,D.tint(hue,5),p.f*.88)
   g.restore()
 }
 if(texture){
   g.resetTransform()
   const img=g.getImageData(0,0,c.width,c.height),px=img.data,rand=D.seed(o.seed??27)
   for(let j=0;j<px.length;j+=4)if(px[j+3]){
     const d=(rand()-.5)*29*texture
     px[j]+=d;px[j+1]+=d;px[j+2]+=d
     px[j+3]*=1-rand()*.072*texture
   }
   g.putImageData(img,0,0)
 }
 const item={canvas:c,width,edge,top,res}
 if(cache.size>=96)cache.delete(cache.keys().next().value)
 cache.set(key,item)
 return item
}
function measure(s,cap,opts={}){return layout(s,opts).width*cap/100}
// x is the optical centre, y the baseline. Fit the whole word uniformly.
function letter(g,s,x,y,cap,options={}){
 const {limit=Infinity,minCap=0,angle=0,align='center',...opts}=options
 if(!s||!s.trim())return 0
 const p=paint(s,opts)
 const k=Math.min(cap/100,limit/p.width),w=k*p.width
 if(!(k>0)||k*100<minCap-.001)
   throw Error('Lettering is too small. Rebreak this phrase or give it more space: '+s)
 g.save()
 g.translate(x,y);if(angle)g.rotate(angle)
 const left=align==='left'?0:align==='right'?-w:-w*.5
 g.drawImage(p.canvas,left-p.edge*k,-(p.top+100)*k,p.canvas.width*k/p.res,p.canvas.height*k/p.res)
 g.restore()
 return w
}
module.exports={letter,measure}
