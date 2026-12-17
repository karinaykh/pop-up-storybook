// The front face, lining, bottom and fore edge share four projected corners.
// The back board and sewn paper block never take part in the rotation.
const D=require('./draw.cjs'),B=require('./book.cjs'),C=require('./design.json')
const {PI,sin,cos,abs,e,R,grad,shade,alpha,line,sprite}=D
const {pin,top,edge,boardH:h,thick,lip,foot,leafY,width,height,turnFrames}=B.G
const {spine,ink,board,light}=C
function hinge(q){
 const c=cos(q*PI),s=sin(q*PI)
 const ux=c-.061*s,uy=-.094*s,nx=-s-.061*c,ny=-.094*c
 const at=(u,v=0,z=0)=>[pin+ux*u+nx*z,top+v+uy*u+ny*z]
 return {at,c,s,ux,uy,nx,ny}
}
function panel(g,b,depth,paint){
 const [x,y]=b.at(0,0,depth)
 g.save();g.transform(b.ux,b.uy,0,1,x,y);paint();g.restore()
}
const wide=B.format==='landscape'
// The visible depth of the endpaper backing grows as it comes to rest.
// The flyleaf itself stays rigid on the cover transform throughout.
function insideHeight(b){
 return wide?h+(foot-top-h)*e(-b.ux,0,.94):h
}
function inside(g,b,turned){
 if(b.ux>=-.0001)return
 panel(g,b,0,()=>{
    // Keep the spine square even when the free corners are rounded.
    const extent=insideHeight(b)
    g.beginPath();g.roundRect(-12,0,edge+12,extent,9);g.clip()
    if(wide){
       g.save()
       g.beginPath();g.rect(0,0,edge,extent);g.clip()
       g.fillStyle=spine;g.fill()
       g.scale(1,extent/(foot-top))
       sprite(g,'inner',-pin,-top)
       g.restore()
       g.save();g.translate(0,leafY-top);B.sheet(g,turned);g.restore()
    }else{
       sprite(g,'inner')
       if(turned){
          g.save();g.translate(0,leafY-top)
          D.drop(g,-1,3,4,ink+'49',()=>B.sheet(g,true))
          g.restore()
       }
    }
    alpha(g,b.s,()=>R(g,0,0,edge,extent,0,grad(g,0,0,edge,0,ink+'35',ink+'22',ink+'0a')))
    shade(g,-2,h/2,40,h*.49,ink+'44')
 })
}
function wrap(g,b){
 const k=e(b.ux,-.08,.135)
 if(k<=0)return
 const x=pin-k*(lip*Math.max(0,b.ux)+Math.max(0,-b.nx*thick))
 g.save()
 g.beginPath();g.moveTo(pin+3,top+2);g.lineTo(x+5,top+2)
 g.quadraticCurveTo(x,top+3,x,top+14);g.lineTo(x,top+h-2)
 g.quadraticCurveTo(x,foot-3,pin+2,foot);g.closePath()
 D.drop(g,4,8,9,ink+'77',()=>{
    g.fillStyle=grad(g,x-1,0,pin+1,0,spine,board,spine,ink);g.fill()
 })
 g.clip()
 line(g,x+.27*(pin-x),top+16,x+.27*(pin-x),foot-13,light+'29',Math.max(1,(pin-x)*.12))
 g.restore()
}
function rails(g,b){
 const {at,ux,uy,nx,ny}=b, height=insideHeight(b)
 const [x,y]=at(edge,0,thick), u=ux>0?-lip:0, k=ux>0?thick:0
 if(abs(ux)>.002){
   line(g,...at(u,height,k),...at(edge,height,k),spine,1.5)
   if(nx<0)line(g,...at(edge,1,k),...at(edge,height,k),spine,1.5)
 }
 if(nx<-.0001 && Math.max(x,at(edge)[0])>-1){
   g.save();g.transform(0,height/1340,-nx*thick/22,-ny*thick/22,x,y)
   sprite(g,'coverRail');g.restore()
 }
 g.save()
 g.transform(ux*(edge-u)/1340,uy*(edge-u)/1340,-nx*thick/22,-ny*thick/22,...at(u,height,thick))
 sprite(g,'coverRail');g.restore()
}
function cast(g,b,d){
 const extent=insideHeight(b)
 const s=b.s, x=edge*b.ux+(92*s+6)*e(b.ux,-.26,.12),y=edge*b.uy+61*s
 g.save();g.translate(pin,top);g.globalAlpha*=.48+.52*s
 g.filter='blur('+((4+32*s)*d).toFixed(2)+'px)'
 g.beginPath();g.moveTo(0,7);g.lineTo(x,y+9);g.lineTo(x,y+extent+6);g.lineTo(0,extent+5);g.closePath()
 g.fillStyle=grad(g,Math.min(0,x)-2,0,Math.max(0,x)+2,0,ink+'88',ink+'6c',ink+'6e')
 g.fill();g.restore()
 if(s>.004)alpha(g,s,()=>shade(g,pin+9,top+h*.5,66,h*.55,ink+'61'))
}
function stage(g,b,turned,paintCover,d){
 wrap(g,b)
 // All parts cast a single shadow on the surface beneath the book. No shadow is clipped to a rectangular page.
 D.drop(g,1,5,5,ink+'55',()=>sprite(g,'bindingFoot',pin-24,foot-(foot-top-h+17),{sx:.75,sy:(foot-top-h+17)/36}))
 B.stationary(g)
 cast(g,b,d)
 if(b.ux<-.0001){
    panel(g,b,0,()=>{
       g.save();g.translate(0,-top);g.scale(-1,1);g.translate(-pin,0)
       B.tabs(g,false);g.restore()
    })
 }
 rails(g,b)
 inside(g,b,turned)
 if(b.ux>.0001)panel(g,b,thick,()=>{
    g.translate(-lip,0)
    R(g,0,0,edge+lip,h,10,spine);g.clip()
    paintCover()
    alpha(g,b.s,()=>R(g,0,0,edge+lip,h,10,grad(g,0,0,edge,0,ink+'44',ink+'08',light+'2a')))
 })
}
// Sample the painted silhouette before adding the cast shadow. A correct
// hinge transform alone cannot catch two plates painted at different heights.
function checkHead(ctx,d,test){
 const x=Math.floor((pin-74)*d), y=Math.floor((top-6)*d)
 const w=Math.ceil(148*d),h=Math.ceil(32*d)
 const pixels=ctx.getImageData(x,y,w,h).data
 const heights=[]
 for(let i=0;i<w;i++){
   let row=0
   while(row<h && pixels[4*(w*row+i)+3]<140)row++
   heights.push(row+y)
 }
 const error=Math.max(...heights.map(v=>Math.abs(v-top*d)))
 test('painted edges meet across spine',error<=Math.max(1.8,2*d),error)
}

// Before drawing any insert, compare the open halves away from the shaded
// gutter and the painted edges. Check both the first spread and a landing.
function checkSpread(ctx,d,test){
 const span=Math.round(125*d), bottom=Math.round(foot*d), center=Math.round(pin*d)
 const strip=ctx.getImageData(center-span,bottom-3,2*span,3).data
 let gap=0
 for(let i=0;i<2*span;i++){
   if(strip[4*i+3]<128)gap++
 }
 test('paper sections meet at foot',gap<=1,gap)
 const w=Math.round((edge-67)*d), h=Math.round(530*d)
 const image=ctx.getImageData(center-w,Math.round(208*d),2*w,h).data
 let marks=0, count=0
 for(let y=0;y<h;y+=2)for(let x=Math.round(d*140);x<w;x+=2){
   const a=4*(2*w*y+w+x), b=4*(2*w*y+w-1-x)
   const change=Math.max(abs(image[a]-image[b]),abs(image[a+1]-image[b+1]),abs(image[a+2]-image[b+2]))
   if(change>23)marks++
   count++
 }
 test('matching unprinted landscape leaves',marks/count<.001,marks/count)
}

// Cache the empty book only. The setting, the pop-ups, their shadows and
// time-dependent cover painting remain seekable at any frame.
const rest=new Map()
function binding(g,q,turned,paintCover,test){
 const b=hinge(q),d=g.getTransform().a
 const [x,y]=b.at(0,h),head=b.at(edge),cap=b.at(edge,0,thick)
 test('sewn hinge stays fixed',Math.hypot(x-pin,y-top-h)<.001)
 test('rigid cover',abs(Math.hypot(head[0]-pin+.061*b.s*edge,edge*b.s)-edge)<.001)
 test('visible board at crossing',abs(b.ux)>.13||abs(head[0]-cap[0])>.95*thick)
 test('head stays clear',Math.min(head[1],cap[1])>16&&head[0]<width)
 test('level open cover',q!==1||abs(head[1]-top)<.001)
 const key=d+'-'+Number(turned)
 let layer=q===1?rest.get(key):null
 if(!layer){
   layer=D.surface(Math.round(width*d),Math.round(height*d))
   const ctx=layer.getContext('2d')
   D.init(ctx);ctx.scale(d,d)
   stage(ctx,b,turned,paintCover.bind(null,ctx),d)
   if(q===1){
      checkHead(ctx,d,test)
      if(wide)checkSpread(ctx,d,test)
   }
   // The open book and the contact shadow are stationary for a whole spread.
   const withShadow=D.surface(layer.width,layer.height)
   const plane=withShadow.getContext('2d')
   plane.scale(d,d)
   D.drop(plane,10,18,18,ink+'91',()=>plane.drawImage(layer,0,0,width,height))
   layer=withShadow
   if(q===1)rest.set(key,layer)
 }
 g.drawImage(layer,0,0,width,height)
}
function turn(g,f,j,t,onTurn){
 const half=turnFrames/2
 if(abs(f)>=half)return
 const key='flipped'+(half+f),{angle,edge:rim}=D.bank[key],lift=sin(angle)
 if(B.format==='landscape'){
   const x=rim[4][0]-pin
   alpha(g,e(lift,.024,.48),()=>{
     shade(g,pin+.61*x,521,Math.max(201,190+abs(.57*x)),454,ink+'8d')
     shade(g,rim[7][0],730,207,95,ink+'63')
   })
 }
 sprite(g,key)
 if(onTurn)onTurn(g,{edge:rim,angle,lift,t,j})
}
module.exports={binding,turn,hinge}
