/* A single paper proscenium keeps the cutout tubes, knot and tap shoes together. */
const D=require('./draw.cjs'),A=require('./players.cjs'),C=require('./cues.json')
const B=require('./chase.cjs')
const {letter,words}=require('./narrative.cjs')
const {e,bump,mix,span,key,L,E,P,X,at,sprite,center,alpha,fold,shade,drop}=D
const {min,max,abs,hypot,sin,cos,PI}=Math
const groups=['paper','jacket','art']
// Cache only the dry paint that has already reached its resting angle.
const plates=new Map()
function plate(g,name,draw){
 const scale=g.getTransform().a,id=name+scale
 if(!plates.has(id)){
  const c=D.surface(Math.round(1600*scale),Math.round(900*scale))
  const ctx=D.init(c.getContext('2d'))
  ctx.scale(scale,scale)
  draw(ctx)
  plates.set(id,c)
 }
 g.drawImage(plates.get(id),0,0,1600,900)
}
function decor(g){plate(g,'pond',c=>sprite(c,'ground'))}

const cream='#fff3c7',gold='#ffc34b',ink='#17263a'
function cover(g,t,end){
 sprite(g,'front')
 const title=(str,y,cap,w,c,a,k)=>{
  const opts={color:c,limit:w,minCap:54,weight:k,arch:a,tracking:1,slant:.05,seed:7}
  letter(g,str,405,y+6,cap,{...opts,color:'#102338'})
  letter(g,str,402,y,cap,opts)
 }
 title(end?'It’s a':'Catch That',128,end?97:88,632,cream,9,16)
 title(end?'Feature!':'Bug!',273,end?111:126,end?621:448,gold,8,19)
 A.bug(g,520,{x:410,y:643,s:1.49},()=>{},true)
}
function stage(g,{u,local},test) {
 const f=Math.round(24*local),l=min(C.hold,max(0,f))
 const k=D.clamp(u*1.22),a=e(u,.1,.93),w=e(u,.29,1)
 alpha(g,u,()=>shade(g,805,617,760,94,'#3e3b389e'))
 fold(g,800,568,k,()=>{
   D.paperPin(g,'marsh fold',[800,568],[800,568])
   const show=c=>drop(c,4,6,4,'#39291655',()=>sprite(c,'sky'))
   if(k===1)plate(g,'hills',show);else show(g)
 },.06)
 fold(g,800,665,a,()=>{
   if(a===1)plate(g,'water',c=>sprite(c,'water'));else sprite(g,'water')
   // A few glints lengthen under the reflections when the singer lands.
   for(let j=0;j<8;j++){
     let pos=957+42*sin(17*j)+6*sin(l*.06+j*.78)
     let lev=517+18*j+sin(.08*l+j*.4)
     let len=10+5*sin(.091*l-j)+8*bump(l,378+j,3)
     D.line(g,pos-len,lev,pos+len,lev-1,'#ffe5a493',2.8)
   }
 },-.04)
 fold(g,800,667,u,()=>{
   D.paperPin(g,'pond fold',[800,667],[800,667])
   if(u===1)D.paperPin(g,'near bank',[302,618],[302,618])
   const scene=B.blocking(l),bug=scene.body
   const cast=A.frogs.map((z,i)=>A.frogState(l,i,bug))
   for(const b of cast){
     shade(g,b.x,b.y+4,220,25,'#101d36cf')
     sprite(g,'pad',b.x,b.y,{px:205,py:62,s:.94})
     shade(g,b.x,b.y-5,157,16,'#13353faf')
     A.frog(g,b,l,test)
   }
   B.chase(g,l,cast,scene,test)
 },.04)
 fold(g,800,672,w,()=>{
   const show=c=>drop(c,2,4,4,'#392c2044',()=>{
    sprite(c,'bank',69,359,{sx:.81,sy:.94})
    sprite(c,'bank',1530,376,{sx:-.73,sy:.88})
   })
   if(w===1)plate(g,'foreground',show);else show(g)
 },-.08)
 if(u===1)B.captions(g,l)
}
module.exports={groups,decor,cover,lead:C.lead,hinge:C.hinge,tail:C.tail,shut:C.shut,pages:[
  {name:'Pond',rise:C.rise,hold:C.hold,fold:C.fold,draw:stage,rig:({u})=>u>=.004?A.rig:{},
  moments:[[14,'Meet the contestants'],[85,'Fable calculates'],[118,'Just out of reach'],[156,'Neon lunges'],[243,'Astra swerves'],[318,'Three at once'],[355,'A bow'],[405,'Heel and toe'],[451,'Tap break'],[503,'One last bow']]}
]}
