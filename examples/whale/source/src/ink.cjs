/* A very small studio for drawing and animating paper. All times in seconds.
   Each miniature is a function of its local clock; no accumulated simulation. */
const {createCanvas,Path2D}=require('@napi-rs/canvas')
const {sin,cos,sqrt,pow,PI,abs,floor,exp,min,max,atan2}=Math, TAU=2*PI
const clamp=(x,a=0,b=1)=>max(a,min(b,x)), mix=(x,y,f)=>x+(y-x)*f
const lin=(t,a,b)=>clamp((t-a)/(b-a)), smooth=u=>u*u*(3-2*u), e=(t,a,b)=>smooth(lin(t,a,b))
const swing=(t,a,b)=>.5-.5*cos(PI*lin(t,a,b))
const span=(t,a,b,c,d)=>e(t,a,b)*(1-e(t,c,d)), bump=(t,x,s)=>Math.exp(-(((t-x)/s)**2))
const out=(t,a,b)=>1-(1-lin(t,a,b))**3
const pop=(t,a=0,b=1,h=1.55)=>{let x=lin(t,a,b)-1;return 1+(h+1)*x*x*x+h*x*x}
const wave=(t,p=1,d=0)=>sin(t*TAU/p+d)
const key=(t,k,curve=e)=>{if(t<=k[0])return k[1];for(let i=2;i<k.length;i+=2)if(t<k[i])return mix(k[i-1],k[i+1],curve(t,k[i-2],k[i]));return k[k.length-1]}
function seed(n){let k=n|0;return ()=>{k=k+0x6d2b79f5|0;let x=Math.imul(k^k>>>15,k|1);x^=x+Math.imul(x^x>>>7,x|61);return ((x^x>>>14)>>>0)/4294967296}}
function tint(c,d){if(typeof c!=='string'||c.length!==7)return c;let v=parseInt(c.slice(1),16),l=x=>clamp((x&255)+d,0,255)|0;return '#'+[l(v>>16),l(v>>8),l(v)].map(k=>k.toString(16).padStart(2,'0')).join('')}
const C={ink:'#263344',dark:'#202039',wine:'#743640',ver:'#e04f3c',red:'#bf3e38',salmon:'#fa8962',lemon:'#ffd577',gold:'#efa13c',cream:'#fff3d8',rice:'#fff9e9',peach:'#efaf77',jade:'#167978',pine:'#16484c',blue:'#235775',mint:'#7fc5ab',sage:'#9db169',sea:'#4a9c97',skin:'#ffca9f'}
const pathCache=new Map()
function path(d){if(typeof d!=='string')return d;if(pathCache.has(d))return pathCache.get(d);let p=new Path2D(d);if(pathCache.size>1400)pathCache.clear();pathCache.set(d,p);return p}
function paint(g,d,f,s,w=1){if(f){g.fillStyle=f;d?g.fill(d):g.fill()}if(s&&w>0){g.lineWidth=w;g.strokeStyle=s;d?g.stroke(d):g.stroke()}}
const P=(g,d,f,s,w)=>paint(g,path(d),f,s,w), L=(g,d,s,w=1)=>paint(g,path(d),null,s,w)
function E(g,x,y,rx,ry,f,s,w=1,a=0){if(!(rx>0&&ry>0))return;g.beginPath();g.ellipse(x,y,rx,ry,a,0,TAU);paint(g,null,f,s,w)}
function ring(g,x,y,r,f,s,w){E(g,x,y,r,r,f,s,w)}
function R(g,x,y,w,h,r,f,s,lw=1){g.beginPath();if(r>0)g.roundRect(x,y,w,h,min(r,abs(w)/2,abs(h)/2));else g.rect(x,y,w,h);paint(g,null,f,s,lw)}
function poly(g,arr,f,s,w=1,close=true){g.beginPath();g.moveTo(arr[0],arr[1]);for(let j=2;j<arr.length;j+=2)g.lineTo(arr[j],arr[j+1]);if(close)g.closePath();paint(g,null,f,s,w)}
const line=(g,x,y,u,v,c,w=1)=>{g.beginPath();g.moveTo(x,y);g.lineTo(u,v);paint(g,null,null,c,w)}
const arc=(g,x,y,r,a,b,c,w=1)=>{g.beginPath();g.arc(x,y,r,a,b);paint(g,null,null,c,w)}
function X(g,x,y,a,sx,sy,fn){if(abs(sx)<.0001||abs(sy)<.0001)return;g.save();g.translate(x,y);if(a)g.rotate(a);g.scale(sx,sy);fn();g.restore()}
const at=(g,x,y,s,fn,a=0)=>X(g,x,y,a,s,s,fn)
function alpha(g,u,fn){if(u<.002)return;g.save();g.globalAlpha*=clamp(u);fn();g.restore()}
function clip(g,d,fn){g.save();g.clip(path(d));fn();g.restore()}
function dash(g,v,fn,start=0){g.save();g.setLineDash(v);g.lineDashOffset=start;fn();g.restore()}
function stops(gr,list){list.forEach((c,j)=>Array.isArray(c)?gr.addColorStop(...c):gr.addColorStop(j/(list.length-1),c));return gr}
function grad(g,x,y,X,Y,...a){return stops(g.createLinearGradient(x,y,X,Y),a)}
function rad(g,x,y,r,...a){return stops(g.createRadialGradient(x,y,0,x,y,r),a)}
function glow(g,x,y,r,c){ring(g,x,y,r,rad(g,x,y,r,c,c.slice(0,7)+'00'))}
function shade(g,x,y,w,h,col='#55271655'){X(g,x,y,0,w,h,()=>ring(g,0,0,1,rad(g,0,0,1,col,col.slice(0,7)+'00')))}
function drop(g,x,y,k,col,fn){g.save();let d=Math.hypot(g.getTransform().a,g.getTransform().b);g.shadowBlur=k*d;g.shadowOffsetX=x*d;g.shadowOffsetY=y*d;g.shadowColor=col;fn();g.restore()}
function text(g,v,x,y,size,color=C.ink,style='',face='Georgia',align='center',limit=0){
 g.font=(style?style+' ':'')+size+'px "'+face+'"';g.fillStyle=color;g.textAlign=align;g.textBaseline='alphabetic'
 if(limit>0&&g.measureText(v).width>limit)g.fillText(v,x,y,limit);else g.fillText(v,x,y)
}
function glint(g,x,y,r,color=C.lemon,a=0,w=.64){
 if(r<.1)return
 X(g,x,y,a,w*r,r,()=>P(g,'M0 -1 C.09 -.21 .23 -.13 1 0 C.26 .13 .12 .23 0 1 C-.12 .25 -.2 .12 -1 0 C-.22 -.12 -.1 -.25 0 -1Z',color))
}
function burst(g,x,y,u,r=45,n=9,col=C.lemon,salt=123){if(u<=0||u>=1)return;let random=seed(salt)
 for(let i=0;i<n;i++){let a=(i+random()*.6)*TAU/n,h=(.5+random()*.55)*r*pow(u,.68),j=x+cos(a)*h,k=y+sin(a)*h+u*u*r*.35,z=(5+random()*10)*sin(PI*pow(u,.75));if(i%2)glint(g,j,k,z,col,a+u);else line(g,j,k,j-z*.9*cos(a),k-z*.9*sin(a),col,z*.36)}
}
function whisk(g,x,y,ang,h,w,col,tip=0){
 let u=cos(ang),v=sin(ang)
 g.beginPath();g.moveTo(x,y)
 g.bezierCurveTo(x+h*.32*u-w*.66*v,y+h*.32*v+w*.66*u,x+h*.81*u-(w*.31+tip)*v,y+h*.81*v+(w*.31+tip)*u,x+h*u-tip*v,y+h*v+tip*u)
 g.bezierCurveTo(x+h*.74*u-(-w*.29+tip)*v,y+h*.74*v+(-w*.29+tip)*u,x+h*.23*u+w*.69*v,y+h*.23*v-w*.69*u,x,y)
 paint(g,null,col)
}
function leaf(g,x,y,a,h,w,col,vein='#fff2b77a',curl=0){
 X(g,x,y,a,h,w,()=>{
  P(g,'M0 0 Q.24 -.79 .73 -.34 Q.95 -.1 1.08 -.21 Q.76 .66 .27 .4 Q.13 .33 0 0Z',col)
  P(g,'M0 0 Q.52 .18 1.07 -.2 Q.74 .64 .27 .39 Q.13 .33 0 0Z','#11243c20')
  if(vein)L(g,'M.06 .02 Q.46 .12 .93 -.13',vein,.036)
 })
}
function flower(g,x,y,r,col,ctr='#ffcd5b',n=6,a=0){
 for(let i=0;i<n;i++){let z=a+TAU*i/n;E(g,x+r*.56*cos(z),y+r*.56*sin(z),r*.54,r*(n<6?.38:.29),col,null,0,z)}
 ring(g,x,y,r*.34,ctr);ring(g,x-r*.07,y-r*.09,r*.14,'#fff5cfac')
}
function sprig(g,x,y,l,a,col,bcol,phase=1,buds=0){
 X(g,x,y,a,l/100,l/100,()=>{
  let bend=-18+8*sin(phase)
  L(g,'M0 0 Q'+bend+' -40 5 -100',col,2.5)
  for(let j=0;j<7;j++){
   let u=.13+j*.122,s=(j%2===1)?-1:1,z=2*u*(1-u)*bend+5*u*u,k=-80*u-20*u*u,Q=-PI/2+s*(1-.44*u)+.1*sin(j+phase)
   leaf(g,z,k,Q,37-13*u,16-5*u,j%3?col:bcol)
   if(buds&&j%2===0)ring(g,z+cos(Q)*30,k+sin(Q)*30,3.9,buds)
  }
  leaf(g,5,-99,-1.17,25,12,bcol)
 })
}
function fold(g,x,y,u,fn,slant=0){
 if(u<.004)return
 // Fade the last sliver into the crease. Run the drawing even edge-on
 // so that pins, declared poses and contact probes still execute.
 g.save();g.globalAlpha*=e(u,.028,.16)
 g.translate(x,y);g.transform(.92+.08*min(u,1),0,(1-u)*slant,u,0,0);g.translate(-x,-y);fn();g.restore()
}
const rise=(u,k=0,b=.86,h=.88)=>pop(u,k,b,h)
function crease(g,x,y,w,h,lr=1){
 poly(g,[x,y,x+w,y+h*.29,x+w*.29,y+h],lr>0?'#ba774f':'#e7b680')
 poly(g,[x,y,x+w*.29,y+h,x,y+h*.69],lr>0?'#edc389':'#c38954')
 line(g,x,y,x+w*.29,y+h,'#fff0c8',1.2)
}
function blinks(t,beats,w=.095){let v=0;for(let a of beats){let u=abs(t-a)/w;v=max(v,1-e(u,.25,1))}return v}
function init(g){g.lineJoin='round';g.lineCap='round';g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';return g}
function surface(w,h){let c=createCanvas(w,h);init(c.getContext('2d'));return c}
module.exports={createCanvas,Path2D,sin,cos,sqrt,pow,PI,abs,floor,exp,min,max,atan2,TAU,clamp,mix,lin,smooth,e,swing,span,bump,out,pop,wave,key,seed,tint,C,path,P,L,E,ring,R,poly,line,arc,X,at,alpha,clip,dash,grad,rad,glow,shade,drop,text,glint,burst,whisk,leaf,flower,sprig,fold,rise,crease,blinks,init,surface}
