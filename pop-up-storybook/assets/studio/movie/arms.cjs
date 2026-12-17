// Optional sleeve study. Add 'gestures' to the paint groups for this example.
// Adapt the art and pivots for a new character. Hand heading is measured from +x.
const D=require('./draw.cjs')
const {pose,reach}=require('./posture.cjs')
const {hypot,atan2,PI}=Math
function paint(g,id,p,{tag='ka',hand=tag==='pa'?'Free':'Rest',flip=1,scale=1}={}){
 D.pose(id,p)
 const {shoulder:a,elbow:b,wrist:c}=p
 function sleeve(name,u,v){
   const x=v[0]-u[0],y=v[1]-u[1],r=atan2(y,x)-PI/2
   D.sprite(g,tag+name,u[0],u[1],{px:41,py:35,r,sx:flip*scale,sy:hypot(x,y)/100})
   return r
 }
 sleeve('Upper',a,b)
 const r=sleeve('Lower',b,c)
 D.sprite(g,tag+(tag==='pa'?'Paw':'Hand')+hand,c[0],c[1],
          {px:48,py:24,r:p.hand-PI/2,sx:flip*scale,sy:scale})
 D.sprite(g,tag+'Cuff',c[0],c[1],{px:33,py:33,r,sx:flip*scale,sy:scale})
}
module.exports={pose,reach,paint}
