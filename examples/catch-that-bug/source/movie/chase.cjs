/* One stage. The three lengths of moving ribbon make the shoe platform together. */
const D=require('./draw.cjs'),A=require('./players.cjs'),C=require('./cues.json')
const {letter,words}=require('./narrative.cjs')
const {e,bump,mix,span,key,L,E,P,X,at,sprite,center,alpha,fold,shade,drop}=D
const {min,max,abs,hypot,sin,cos,PI,atan2}=Math
const knotX=935,knotY=411,top=35
const cream='#fff9da',ink='#182f42'
const track=[
 [0,1005,376],[16,889,338],[41,493,376],[62,479,354],[84,573,306],[101,688,352],
 [107,717,370],[116,883,297],[132,999,339],[144,972,374],[154,638,308],
 [166,586,345],[175,641,379],[183,1064,313],[198,1035,367],[214,1000,354],
 [226,841,323],[239,1086,356],[254,784,317],[269,1104,363],[280,862,308],
 [298,862,384],[310,943,414],[315,947,407],[324,963,293],[340,1030,308],[354,916,294],
 [365,knotX,300],[376,knotX,knotY-top]]
function atFrame(f){
 let j=1
 while(j<track.length-1&&track[j][0]<f)++j
 const a=track[j-1],b=track[j],q=e(f,a[0],b[0])
 return [mix(a[1],b[1],q),mix(a[2],b[2],q)]
}
function blocking(f){
 const [x,y]=atFrame(f)
 const dx=atFrame(f+2)[0]-atFrame(f-2)[0]
 let squash=10*bump(f,377,2.7)-6*bump(f,382,2.3)+7*bump(f,487,2.7)
 for(const [k,s] of C.taps)squash+=5*bump(f,k+.8,1.6)-2.2*bump(f,k+3.4,1.25)
 const spring=sin((f-C.tie)*.43)*Math.exp(-max(0,f-C.tie)/8)*e(f,347,C.tie)
 const kx=knotX+11*spring,ky=knotY+squash+6*spring
 const flight=1-e(f,355,C.land)
 const body={x:mix(kx,x,flight),y:y+flight*3*sin(f*.32)+(1-flight)*(squash+6*spring),bank:flight*(.045*sin(f*.23)+.22*Math.tanh(dx/57)),s:mix(1.012,.802,flight)}
 if(f>=C.land){body.x=kx;body.y=ky-top}
 return {body,kx,ky,squash}
}
function arc(points){
 // Cardinal guide curve. A reveal is measured along the length of the paint, not the x axis.
 const arr=[]
 for(let j=0;j<points.length-1;j++){
   const a=points[max(0,j-1)],b=points[j],c=points[j+1],d=points[min(points.length-1,j+2)]
   for(let k=0;k<10;k++){
     const t=k/10
     arr.push(b.map((v,i)=>v+.5*t*(c[i]-a[i]+t*(2*a[i]-5*v+4*c[i]-d[i]+t*(3*(v-c[i])+d[i]-a[i])))))
   }
 }
 return [...arr,points.at(-1)]
}
const between=(a,b,t)=>[mix(a[0],b[0],t),mix(a[1],b[1],t)]
const gap=(a,b)=>hypot(a[0]-b[0],a[1]-b[1])
function segment(points,t){
 if(t>=1)return points
 const dist=points.slice(1).map((p,i)=>gap(p,points[i]))
 let left=dist.reduce((a,b)=>a+b,0)*t
 const ans=[points[0]]
 for(let k=0;k<dist.length;k++){
    if(left<dist[k]){ans.push(between(points[k],points[k+1],left/dist[k]));break}
    left-=dist[k];ans.push(points[k+1])
 }
 return ans
}
function stroke(g,points,w,c){
 if(points.length<2)return
 g.beginPath()
 g.moveTo(...points[0])
 for(let i=1;i<points.length;i++)g.lineTo(...points[i])
 g.strokeStyle=c;g.lineWidth=w;g.stroke()
}
const palette=[
 ['#8e2442','#d7304e','#f45859','#ffad7a'],
 ['#982649','#df3b67','#fd6c7e','#ffd7a1'],
 ['#8d2541','#de3a59','#fb6a69','#ffb87e']]
// Approximate the visible eyes with their full, unblinking silhouettes.
// Sample each coloured stroke as it extends, winds and lands on the stage.
function checkEyes(b,points,width,tip,test) {
 let clearance=Infinity
 for(const {x,y,rx,ry} of b.eyeBounds) {
   for(let j=0;j<points.length;j++){
     const [px,py]=points[j]
     const radius=width*(tip && j===points.length-1 ? .64 : .5)+3
     const gap=(hypot((px-x)/rx,(py-y)/ry)-1)*min(rx,ry)-radius
     clearance=min(clearance,gap)
   }
 }
 test('tongue clears eyes '+b.i,clearance>2,clearance)
}
function ribbon(g,b,f,test,path,reach,thick=23,tip=true){
 if(reach<=.001)return
 if(b.lips){
   test(b.n+' tongue through open lips',b.lips.open>.995 && b.lips.roof<-14 && b.lips.floor>15,b.lips.open)
 }
 const c=palette[b.i],all=segment(arc(path),reach)
 const offset=(dx,dy,k=0,u=0,v=all.length)=>all.slice(u,v).map(([x,y],j)=>[x+dx+k*sin(j*2.71),y+dy+k*cos(j*.86)])
 const solid=thick*min(1,reach*6)
 checkEyes(b,all,solid,tip,test)
 stroke(g,offset(2,3),solid+5,c[0])
 stroke(g,offset(0,0,.32),solid+2,c[1])
 stroke(g,offset(-1,-3,.4),solid*.71,c[2])
 const dry=all.length>6
 if(dry){
   stroke(g,offset(-1,-.29*solid,.5,2,Math.ceil(all.length*.72)),max(1.4,solid*.12),c[3])
   stroke(g,offset(-2,-.3*solid,.56,Math.floor(all.length*.83),all.length-1),solid*.084,c[3])
 }
 const [tx,ty]=all.at(-1)
 if(tip){
   E(g,tx+1,ty+1,.64*solid,.57*solid,c[1],c[0],2)
   E(g,tx-1,ty-3,.61*solid,.51*solid,c[2])
   E(g,tx-3,ty-8,.26*solid,.1*solid,c[3],null,0,-.46)
 }
 test('tongue leaves '+b.n,gap(b.root,all[0])<.25,gap(b.root,all[0]))
 test('tongue stays on stage '+b.n,tx<1440&&tx>161&&ty<665&&ty>174,[tx,ty])
}
function forecast(g,f){
 const op=span(f,56,66,119,132)
 if(op<.002)return
 // A chalked prediction, made visible a few beats before the actual flight.
 alpha(g,op,()=>{
  for(let n=0;n<13;n++){
   const q=n/12,x=478+251*q,y=353+49*q-86*4*q*(1-q)
   const z=e(f,56+n*1.75,60+n*1.75)
   if(z>0)E(g,x,y,5.6*z,5.2*z,'#2c5662',cream,2)
  }
  const s=e(f,78,88)
  at(g,760,398,s,()=>{
   E(g,0,0,33,16,'#fff2c1bc','#8a3736',5)
   E(g,0,0,17,8,'#dc5541')
   D.line(g,-42,0,-20,0,ink,4);D.line(g,20,0,42,0,ink,4)
   D.line(g,0,-25,0,-11,ink,4);D.line(g,0,11,0,25,ink,4)
  })
 })
}
function trails(g,f,b){
 const speed=span(f,142,148,154,159)+span(f,174,178,184,188)+.75*span(f,315,320,324,329)
 if(speed<.01)return
 const d=atFrame(f-3),vx=b.x-d[0],vy=b.y-d[1],theta=atan2(vy,vx)
 alpha(g,.83*speed,()=>at(g,b.x,b.y-90,1,()=>{
   for(let j=0;j<3;j++){
    const l=72+j*11
    const yy=(j-1)*16
    D.line(g,-l,yy,-l-46-7*j,yy,cream,4.7)
    D.line(g,-l,yy+2,-l-35-7*j,yy+2,'#bd7034',2.4)
   }
 },theta))
}
function attempts(g,f,cast,test){
 const [a,b,c]=cast
 if(f>=101&&f<138){
    const [x,y]=a.root
    ribbon(g,a,f,test,[[x,y],[x+91,y+8+75*sin(a.roll)],[x+143,y-32],[605,418],[760,398]],span(f,101,115,123,136))
 }
 if(f>=144&&f<203){
    const [x,y]=b.root
    if(f<172)ribbon(g,b,f,test,[[x,y],[x+89*sin(b.roll),y-89],[x+171*sin(b.roll),y-161],[882,386],[969,350]],span(f,145,151,157,167))
    else ribbon(g,b,f,test,[[x,y],[x+89*sin(b.roll),y-89],[x+173*sin(b.roll),y-160],[637,399],[608,344]],span(f,174,180,186,199))
 }
 if(f>=213&&f<295){
    const [x,y]=c.root
    const [tx,ty]=atFrame(f-6)
    const [px,py]=atFrame(f-11)
    const h=36*sin((f-218)*PI/14)
    // Her tongue steers at two bends. Each follows the position one beat before.
    const reach=span(f,214,224,277,292)
    ribbon(g,c,f,test,[[x,y],[x-94,y-70*sin(c.roll)+3],[x-150,y-27],[min(1051,(x+px)*.5-15),425+h*.44],[px*.66+tx*.34-43,ty+50+h],[tx,ty+12]],reach,21)
 }
}
function tie(g,f,cast,o,test){
 const reach=e(f,310,324)
 if(reach<=.001)return
 const {kx:x,ky:y}=o
 const squeeze=e(f,342,353)
 const k=e(f,324,349)
 const pulse=1+.062*bump(f,350,4.5)-.035*bump(f,355,3)
 const bob=sin((f-335)*.37)*10*(1-e(f,350,369))+o.squash*.57
 // The left tongue passes through the knot and loops on the right. The right
 // tongue goes the other way. Their loose ends form the two descending tails.
 for(const i of [2,0,1]){
    const b=cast[i],m=1-i
    const [u,v]=b.root
    const start=i===0?[[u,v],[u+94,v+7+74*sin(b.roll)],[u+146,v-22],[596,416],[685,391],[785,405],[x,y]]:
      i===2?[[u,v],[u-97,v-65*sin(b.roll)+1],[u-153,v-24],[1030,450],[x,y]]:[[u,v],[u+86*sin(b.roll),v-86],[u+136*sin(b.roll)+3,v-139],[827,412],[x,y]]
    ribbon(g,b,f,test,start,reach,24+i,reach<1)
    if(reach===1){
      D.propPin(g,'woven '+i,start.at(-1))
      at(g,x,y,1,()=>D.supportPin(g,'woven '+i,[0,0]))
    }
 }
 for(const i of [2,0,1]){
    const b=cast[i],m=1-i
    if(k<=.0001)continue
    const sec=i===1 ? [[0,0],[34,-20],[11,-27],[-27,-21],[-29,10],[-5,20],[16,12],[5,0]]:
       [[0,0],[77,-42],[136,-70],[151,-53],[142,-20],[110,-7],[50,-6],[0,0],
        [-28,46],[-46,84],[-71,104+9*sin(.31*f)*e(f,344,348)*(1-e(f,368,390))]]
    const twist=(1-squeeze)*sin(PI*k)*.085
    const path=sec.map(([a,b],j)=>{
     const fac=m===0?1:m
     const v=j>7?.2:j>1&&j<7?1:0
     return [x+fac*(a*pulse*cos(twist)-b*sin(twist)),y+b*cos(twist)+a*sin(twist)+bob*v]
    })
    const q=i===1?e(f,324,350):e(f,324+i,347+i)
    ribbon(g,{...b,root:[x,y]},f,test,path,q,i===1?26:32,true)
 }
 const knot=e(f,335,352)*(1+.085*bump(f,352,4))
 if(knot>.001){
    at(g,x,y,knot,()=>center(g,'knot',0,0,{sx:1.03,sy:1}))
    if(f>=C.land) {
      test('shoe platform on knot',abs(o.body.y-y+top)<.001,o.body.y-y+top)
      D.supportPin(g,'knot top',[x,y-top])
    }
 }
}
function tap(g,f,o){
 for(const [k,s] of [[C.land,0],...C.taps]){
    const q=D.lin(f,k,k+5)
    if(q===0||q===1)continue
    for(const d of (s===0?[-1,1]:[s])){
     alpha(g,1-q,()=>at(g,o.kx+d*53,o.ky-top-1,1,()=>{
       for(const j of [0,1,2]){
         const a=.41+j*.39,h=9+22*q
         const x=d*cos(a),y=-sin(a)
         D.line(g,x*h,y*h,x*(h+11),y*(h+11),'#a34b1e',4.8)
         D.line(g,x*h-1,y*h-1,x*(h+11)-1,y*(h+11)-1,'#ffc735',3.1)
       }
     }))
    }
 }
}
function chase(g,f,cast,o,test){
 const bounds=cast.flatMap(({i,x,y,turn,scale,roll})=>[-1,1].map(s=>{
   const u=s*65,v=i===1?-67:-73
   return {x:x+scale*(turn[0]+u*cos(roll)-v*sin(roll)),
           y:y+scale*(turn[1]+v*cos(roll)+u*sin(roll)),
           rx:(i?39:51)*scale,ry:(i?42:52)*scale}
 }))
 for(const b of cast)b.eyeBounds=bounds
 forecast(g,f)
 trails(g,f,o.body)
 attempts(g,f,cast,test)
 tie(g,f,cast,o,test)
 if(f>=C.land)at(g,o.body.x,o.body.y,1,()=>D.propPin(g,'knot top',[0,0]))
 tap(g,f,o)
 A.bug(g,f,o.body,test)
}
function captions(g,f){
 const opt={side:'spread',y:756,cap:45,weight:14,minCap:35,margin:84,gutter:37}
 words(g,f/24,[
  [0,2.19,'Three frogs.~One bug.',55,{...opt}],
  [2.28,5.49,'*Fable 5.2*~plotted the landing.',55,{...opt,accent:'#166048'}],
  [5.61,8.37,'*Neon*~went for speed.',55,{...opt,accent:'#b83a27'}],
  [8.52,12.04,'*Astra 6.3*~followed each turn.',55,{...opt,accent:'#116467'}],
  [12.13,14.33,'Then all three~went for it.',55,{...opt}]
 ])
}
module.exports={blocking,chase,captions}
