const {sprite,center,shade,seed,TAU,PI,sin,cos,abs,max,min,clamp,bump,blinks,alpha,e,X,mix}=require('./draw.cjs')
function bird(g,x,y,s,t,o={}){
 let {face=1,tilt=0,fly=0,flap=sin(24*t),turn=0,talk=0,wing=0,tail=0,crest=0,look=0,up=0,doze=0,squash=0,smile=0,showFeet=true,blink=blinks(t,[.74,2.56,4.61,6.9,7.17,9.13,11.5],.102),hat=null}=o
 const f=sin(3.4*t),v=wing+fly*(.8+.71*flap),q=max(blink,doze)
 const k=clamp(abs(face)),m=1-k,pose=Math.round(k*9)
 X(g,x,y,0,s*(face<0?-1:1),s,()=>{
   g.translate(-344,-468)
   if(showFeet&&o.steps){
     for(let j=0;j<2;j++){
       const [dx,lift]=o.steps[j]
       const side=j?352:234,ankle=j?463:465
       const len=o.walk?ankle-419:48
       g.save()
       g.translate(0,419);g.transform(1,0,dx/len,1-lift/len,0,0);g.translate(0,-419)
       g.beginPath();g.rect(side,405,118,o.walk?ankle-404:91);g.clip()
       sprite(g,'piFt')
       g.restore()
       if(o.walk){
         // Only the shank swings. The little toes keep their shape.
         g.save();g.translate(dx,-lift)
         g.beginPath();g.rect(side,ankle-1.5,118,27);g.clip()
         sprite(g,'piFt');g.restore()
       }
     }
   }else if(showFeet)sprite(g,'piFt',342-4*m,463-21*fly,{px:342,py:463,sy:1-.39*fly,r:-.14*fly,a:1-e(fly,.42,.87)})
   // Pitch projects sideways in profile and into the page straight on.
   g.translate(344,421);g.rotate((tilt+.014*sin(3*t))*e(k,0,.88));g.scale(1+squash*.42,1-squash+.011*f);g.translate(-344,-421)
   // Both shoulders are visible head-on. Let the far wing turn behind the
   // chest as it foreshortens, including when both feet are on the ground.
   const side=e(k,.08,.87),fold=(1-side)*(1-fly)*(1-e(wing,.19,1))
   const angle=v+.023*f-.83*fold,span=(1+max(0,v)*.17)*(1-.21*fold),depth=1+fly*.05-.16*fold
   // Change the direction of the painted feathers only while the whole
   // wing is hidden. The upstroke can then show over the back in profile.
   const air=e(fly,.08,.78)
   if(k<.817){
     const away=mix(e(k,.27,.94),e(k,.47,.852),air)
     sprite(g,'piWing',mix(477,344,away),mix(290,282,k),{
       px:310,py:279,sx:-span*(1-away),sy:depth*(1-.4*away),r:-angle})
   }else if(air>0){
     const over=e(k,.817,1)*air
     sprite(g,'piWing',344+21*over,282,{px:310,py:279,sx:.83*over,sy:.8,r:v+.42})
   }
   sprite(g,'piTail',236+111*m,339-8*m,{px:236,py:339,sx:(.18+.82*k)*(1-.43*(o.tuck||0)),sy:.45+.55*k,a:e(k,.14,.45),r:tail-.792*(o.tuck||0)+.112+.082*sin(4*t)-tilt*.49+.15*fly*flap})
   X(g,249+86*m,244,.77,1,.16+.84*abs(cos(turn+.16*sin(3*t))),()=>{g.rotate(-.77);sprite(g,'piKey',-249,-244)})
   const sweep=crest+.076*sin(5*t)-talk*.12+.35*squash-.12*fly*flap
   sprite(g,'piCrest',347+3*k,154,{px:350,py:154,r:mix(.49,sweep,k)})
   const nearWing=()=>sprite(g,'piWing',211+99*k*(.54+.46*k),279+11*m,{px:310,py:279,r:angle,sx:span,sy:depth})
   if(k<.23)nearWing()
   sprite(g,pose===9?'piBody':'yaw'+pose)
   if(k>=.23)nearWing()
   if(pose<9){
    sprite(g,'snip'+pose,344+160*k,259-4*k,{px:35,py:29})
    for(let dir of [-1,1]){
     const h=dir>0?1-e(k,.35,.625):1
     if(h<.17)continue
     const c=344+dir*62+(dir<0?133*k:98*k+13*e(k,.15,.6))+look*5*k
     const shut=max(q,smile),eye={px:415,py:241,sx:h,sy:.66+.34*h}
     sprite(g,'piEye',c,242+up*8,{...eye,sy:eye.sy*(1-shut*.95),a:1-e(shut,.39,.73)})
     sprite(g,smile>.37?'piHappy0':'piBlink',c,242+up*8,{...eye,a:e(shut,.39,.73)})
    }
    // The folded hat remains perched as the bird turns through the front view.
    if(hat){
      g.save()
      g.translate(344,165)
      g.scale(.83+.17*k,1)
      g.rotate((1-k)*.17)
      g.translate(-344,-165)
      hat(g);g.restore()
    }
    return
   }
   sprite(g,'piBeak',493,255,{px:493,py:255,r:talk*.49})
   if(o.clasp)o.clasp(g)
   sprite(g,'piTop',493,255,{px:493,py:255,r:-talk*.09})
   let O=1-max(smile,q)
   sprite(g,'piEye',415+look*7,241+up*8,{px:415,py:241,sy:.05+.95*O,a:e(O,.08,.51)})
   sprite(g,smile>.37?'piHappy0':'piBlink',415+look*7,241+up*8,{px:415,py:241,a:1-e(O,.28,.68)})
   if(hat)hat(g)
 })
}
function twinkle(g,x,y,r,k=1,a=0,op=1){if(r>.24)center(g,'glow'+k,x,y,{s:r/25,r:a,a:op})}
function sparks(g,x,y,u,r=88,n=12,first=89,k=-1){
 if(u<=0||u>=1)return
 const rnd=seed(first)
 for(let j=0;j<n;j++){
  let a=(j+rnd()*.8)/n*TAU,d=r*(.5+.58*rnd())*Math.pow(u,.68),X=x+d*cos(a),Y=y+d*sin(a)+r*u*u*.28,v=sin(PI*Math.pow(u,.69))*(.31+.8*rnd()),c=k===-1?Math.floor(rnd()*4):k
  center(g,(j%3?'dust':'glow')+c,X,Y,{r:a+.74*u,s:.91*v,a:min(1,v*2)})
 }
}
function chirp(g,x,y,u,dir=1,k=2,s=1){
 if(u<=0||u>=1)return
 let a=sin(PI*u)
 for(let j=-1;j<2;j++){
  let q=.5*j,d=dir*(.24+.82*u)*57*s
  center(g,'flick'+k,x+d*cos(q),y+dir*d*sin(q),{r:dir*q,sx:dir*s*a*(j?.64:.83),sy:s*a*.83})
 }
}
module.exports={bird,twinkle,sparks,chirp}
