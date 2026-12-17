/* A single paper puppet with four independently pinned pieces.
   The body's drawing is 500 by 270 and the body pivot is (270,142). */
const D=require('./draw.cjs'), {overlap}=require('./contacts.cjs')
const {e,span,bump,sin,cos,PI,TAU,clamp}=D
const P={Tail:[99,143,121,108],Far:[327,188,127,38],Near:[294,164,127,38]}
const profile=name=>Object.fromEntries(Object.keys(P).map(j=>[name+j,{pin:.2}]))
const song=(t,beats=[])=>{
  let rise=0,lean=0,voice=0,intake=0,flutter=0
  for (const beat of beats){
    let q=t-beat
    rise+=span(q,1,2.22,2.65,4.34)
    lean+=span(q,.85,1.39,1.67,2.38)-.65*span(q,2.53,3.25,3.43,4.44)
    intake+=bump(q,.82,.35)
    voice+=span(q,-.025,.067,.205,.31)+span(q,.48,.555,.70,.816)+span(q,.975,1.112,2.46,2.71)
    flutter+=bump(q,.12,.17)+bump(q,.62,.17)
  }
  return {rise,lean,voice:clamp(voice),intake,flutter}
}
function whale(g,id,t,x,y,scale,rot,opts={},test=()=>{}){
 const {sky=false,still=false,blink=0,voice=0,look=0,effort=0,joy=0,turn=1,tired=0}=opts
 const name=sky?'sky':'pip',ink='#272042', phase=TAU*t/2.45
 const socket=[270,142]
 const tail=.66+.24*sin(phase-.39)+.27*effort+.11*joy
 const near=-.12+.235*sin(phase-1.55)-.51*effort+.16*tired
 const far=-.69+.185*sin(phase-2.05)-.21*effort
 const tip=(a,b)=>[x+scale*(turn*(a-socket[0])*cos(rot)-(b-socket[1])*sin(rot)),y+scale*(turn*(a-socket[0])*sin(rot)+(b-socket[1])*cos(rot))]
 function part(k,ang){
   const [a,b,px,py]=P[k],idk=id+k
   if(!still)D.supportPin(g,idk,[a,b])
   const size=k==="Far"?.75:1
   D.at(g,a,b,size,()=>{
      g.translate(-px,-py)
      if(!still){
        D.propPin(g,idk,[px,py])
        const X=(u,v)=>[a+(u-px)*cos(ang)-(v-py)*sin(ang),b+(v-py)*cos(ang)+(u-px)*sin(ang)]
        D.pose(idk,{base:[a,b],tip:X(px,py)})
      }
      D.sprite(g,name+k)
   },ang)
   if(!still){
     let shared=overlap(name+'Body',0,0,{},name+k,a,b,{px,py,r:ang,s:size},a,b)
     test(idk+' shares painted root',shared>490,shared)
     test(idk+' angle within stroke',Math.abs(ang)<1.42,ang)
   }
 }
 D.X(g,x,y,rot,scale*turn,scale,()=>{
   g.translate(-socket[0],-socket[1])
   part('Far',far)
   part('Tail',tail)
   D.sprite(g,name+'Body')
   part('Near',near)
   const closed=clamp(blink+joy)
   D.alpha(g,1-D.e(closed,.57,.89),()=>D.sprite(g,'eye',393+look*3,134+3*tired,{px:22,py:24,sy:1-.85*closed}))
   D.alpha(g,D.e(closed,.35,.89),()=>D.L(g,'M377 137 Q392 119 408 136',ink,6))
   D.at(g,385,104,1,()=>D.L(g,'M-10 0 Q0 -6 12 -1',ink,3.4),-.16-.42*tired-.27*voice)
   D.alpha(g,1-voice,()=>D.L(g,'M414 165 Q433 185 471 159',ink,4.6))
   if(voice>.001){
     D.X(g,447,163,-.32,.85+.15*voice,voice,()=>{
       D.E(g,0,0,14.5,16,ink)
       D.E(g,-1,8,9,5,'#e98083')
     })
   }
 })
 return {mouth:tip(461,163),nose:tip(475,136),blow:tip(340,34),pupil:tip(394,134)}
}
module.exports={profile,song,whale}
