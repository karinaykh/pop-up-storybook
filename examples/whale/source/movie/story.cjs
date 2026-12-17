/* When the Sky Sang Back • a paper theatre for two singing whales */
const D=require('./draw.cjs'), {whale,profile,song}=require('./swim.cjs')
const {words,letter}=require('./narrative.cjs'), tune=require('../tune.json')
const {sin,cos,PI,TAU,e,span,bump,clamp,mix,alpha,at,X,sprite,center,slide,fold,shade,glow,glint,line,L,ring,E,blinks}=D
const gold='#ffdb85',ivory='#fff5cf',petal='#ef918a',ink='#282043',teal='#6ad9c5'
const groups=['paper','jacket','curl','art','sea','box']
function decor(g){sprite(g,'ground')}
function cover(g){
 sprite(g,'front')
 const a={limit:614,weight:14.2,arch:10,slant:.055,color:ivory}
 letter(g,'When the Sky',404,125,72,{...a,seed:68})
 letter(g,'Sang Back',405,245,112,{...a,seed:29,arch:3,color:gold})
 whale(g,'print',.59,406,422,1.02,-.19,{still:true,blink:.0,look:.94})
 glint(g,660,335,38,gold,.17)
 glint(g,631,357,13,ivory,.03)
 glint(g,687,301,9,ivory,.15)
 letter(g,'Meet GPT-6.3 Astra',409,673,38,{limit:561,minCap:33,color:ivory,weight:12.1,tracking:1,arch:-3})
}
const label={cap:44,minCap:32.5,weight:13.2,side:'spread',y:747,gutter:34,margin:90,tracking:-1}
function script(g,o,arr){if(o.u===1)words(g,o.local,arr.map(([a,b,c])=>[a,b,c,54,label]))}

function stage(g,o,test,play){
 const {i,u,local:t}=o
 const f=e(u,0,.81),v=e(u,.04,.92),w=e(u,.18,1)
 shade(g,806,648,770,65,'#46315277')
 shade(g,813,667,716,23,'#46203878')
 const board=()=>{
   D.paperPin(g,'back hinge',[800,640],[800,640])
   if(f===1)D.paperPin(g,'nebula edge',[172,421],[172,421])
   sprite(g,'sea'+i)
   const R=D.seed(801+i)
   for(let j=0;j<21;j++){
     let x=229+R()*1142,y=259+R()*245,a=.5+.5*sin(t*(1+.7*R())+23*R())
     glint(g,x,y,3+8*a*a,j%3?ivory:gold,-.17+R()*.46)
   }
 }
 fold(g,800,640,f,board,-.062)
 fold(g,800,636,v,()=>{D.paperPin(g,'following sea',[800,636],[800,636]);sprite(g,'shoal'+i)},.053)
 let pos=e(u,.124,.986)
 slide(g,99,625,pos,()=>play(t),{drift:3})
 fold(g,800,666,w,()=>{
   D.paperPin(g,'breaking wave',[800,666],[800,666])
   if(w===1)D.paperPin(g,'sea grass',[1374,625],[1374,625])
   sprite(g,'bank'+i)
 },-.097)
 test('actors return before sky',pos<=f+.001,pos)
}
function note(g,x,y,s=1,color=gold,angle=.12){
 at(g,x,y,s,()=>{
    E(g,-5,0,10,7,color,null,0,-.36)
    L(g,'M3 0 L3 -30 Q5 -26 15 -24',color,4.6)
 },angle)
}
function breath(g,t,beats,tip,dir=1,size=1,col=ivory){
 for(const at of beats)for(let j=0;j<3;j++){
   const a=t-at-j*.5,v=clamp(a/(j===2?2.12:1.42)),beat=span(v,0,.19,.66,1)
   if(beat<=0)continue
   const x=tip[0]+dir*(21+v*129)*size,y=tip[1]-(7+v*70+10*sin(v*5.7+j))*size
   alpha(g,beat,()=>note(g,x,y,(j===2?1.4:1.04)*size,col,.21+.19*sin(v*4)))
 }
}
function trail(g,t,x,y,s,dir=1,c=teal){
  // Wake that folds back into the paper with its swimmer.
  for(let i=0;i<9;i++){
    let q=(i/9+Math.max(0,t)*.43)%1
    let xp=x-(195+122*q)*s*dir,yp=y-(24*sin(q*6.1+t*1.7)+q*24)*s
    alpha(g,.77*sin(PI*q),()=>ring(g,xp,yp,s*(4+5*q),null,c,2.5))
  }
}
function headspace(test,p,id){
 test(id+' nose in sky',p.nose[0]>92 && p.nose[0]<1509 && p.nose[1]>100 && p.nose[1]<553,p.nose)
 test(id+' crest inside sky',p.blow[1]>114,p.blow[1])
}
function solo(g,o,test){
 stage(g,o,test,t=>{
   let a=song(t,tune.solo),hope=span(t,5.7,6.7,8.1,9.35)
   let x=425+247*e(t,-.35,6.4)+26*e(t,6.4,9.75)
   let y=392-127*a.rise+12*a.intake+8*a.flutter+8*sin(t*2.1)+28*e(t,6.5,9.4)
   let r=.054*sin(t*2.65)-.35*a.lean-.14*hope+.11*e(t,8.1,9.43)
   shade(g,x+28,564,254,38,'#211f4581')
   trail(g,t,x,y,1.07)
   const p=whale(g,'pip',t,x,y,1.07,r,{blink:blinks(t,[.8,3.43,5.65,8.21,8.48],.135),
     joy:span(t,2.75,3.13,4,4.45),look:hope,tired:e(t,5.6,7.2),effort:a.lean,voice:a.voice},test)
   breath(g,t,tune.solo,p.mouth,1,1.18)
   headspace(test,p,'solo')
   if(t>6.2){
     const f=span(t,6.28,7.43,7.55,8.81)
     alpha(g,f,()=>{glow(g,1145,394,57,'#ade5de54');glint(g,1145,394,18*f,ivory)})
   }
 })
 script(g,o,[
   [0,5.7,'Pip sang and danced~through the Milky Way.'],
   [5.77,9.85,'“I wish I had~a partner.”']])
}
function star(g,t,x,y,s=1,focus=0,smile=0){
 at(g,x,y,s,()=>{
   glow(g,0,0,171,'#ffbc6388')
   sprite(g,'astra',-136,-136)
   const close=Math.max(blinks(t,[1.18,4.1,4.34,8,12.44,14.8,19.93],.132),smile)
   for(let sign of [-1,1]){
    const m=sign*29-6*focus
    E(g,m,-7,8,Math.max(0,12*(1-close)),ink)
    if(close<.6)ring(g,m+2,-11,2.84,ivory)
    if(close>.25)alpha(g,close,()=>L(g,'M'+(m-10)+' -6 q10 -12 20 0',ink,4.7))
   }
 },-.17*focus+.041*sin(t*2.21))
}
function chime(g,x,y,r,s,id){
 D.supportPin(g,id,[x,y])
 at(g,x,y,s,()=>{D.propPin(g,id,[0,0]);sprite(g,'bell',0,0,{px:63,py:24})},r)
}
function workshop(g,o,test){
 stage(g,o,test,t=>{
   const a=song(t,tune.recording), attention=span(t,1,3.2,13.8,15.66)
   const x=436+27*sin(t*.88),y=401-61*a.rise+3.4*sin(2*t)+6*a.flutter
   const movieX=163
   shade(g,494,570,301,33,'#271637a6')
   sprite(g,'movie',movieX,211)
   let p
   g.save();g.beginPath();g.roundRect(198,254,542,261,12);g.clip()
   trail(g,t,x,y,.61)
   p=whale(g,'film',t,x,y,.61,-.26*a.lean+.041*sin(t*2),{voice:a.voice,
     blink:blinks(t,[.66,2.65,5.42,7.91,11.56,16.5,20.34],.135),effort:a.lean,joy:span(t,8.59,8.95,9.58,10.14)},test)
   breath(g,t,tune.recording,p.mouth,1,.77)
   g.restore()
   test('clip shows whole song',p.blow[1]>254 && p.mouth[0]<740,p.blow[1])
   // A moving bead on the actual recording. It returns to the beginning for a second listen.
   const play=clamp((t-(t<10.81?7:11))/3.62)
   if(t>6.4 && t<15.21)alpha(g,span(t,6.4,6.73,14.83,15.21),()=>{
     line(g,221,527,712,527,'#d2848d',4)
     line(g,221,527,221+491*play,527,gold,5);ring(g,221+491*play,527,7,ivory)
   })
   // Brass clockwork and the lift of the paper roll.
   const ax=1136,ay=269+5*sin(t*1.9)-10*a.rise
   shade(g,1136,599,308,39,'#15143991')
   L(g,'M955 307 Q967 248 1136 276 Q1305 248 1317 307','#7a445e',16)
   L(g,'M955 307 Q967 248 1136 276 Q1305 248 1317 307',gold,7)
   L(g,'M1136 290 L1136 378','#d78055',16)
   star(g,t,ax,ay,.917,attention,span(t,17.36,17.86,18.87,19.43))
   for(const s of [-1,1]){
     const time=tune.box[s<0?0:1]
     const dt=Math.max(0,t-time)
     let r=s*.048*sin(t*1.4)+Math.sin(15*dt)*.43*Math.exp(-3*dt)
     const x=ax+s*181
     line(g,x,303,x,309,gold,6.4)
     chime(g,x,308,r,.54,'bell'+s)
   }
   sprite(g,'machine',876,361)
   // Punched paper instructions travel through the slot behind the front guide.
   const roll=e(t,15.71,18.82)
   if(roll>0){
     g.save();g.beginPath();g.rect(851,449,573,191);g.clip()
     let top=449-(1-roll)*179
     sprite(g,'tape',876,top)
     letter(g,'Ring two bells.',1124,top+63,35,{limit:450,weight:13.7,color:ink})
     letter(g,'Lift the stars.',1124,top+112,35,{limit:450,weight:13.7,color:'#923846'})
     g.restore()
     line(g,889,450,1380,450,'#764459',5)
     test('roll between guides',top+173<624,top)
   }
   for(let k=0;k<2;k++){
     let q=tune.box[k],u=clamp((t-q)/1.05)
     if(u>0&&u<1)alpha(g,Math.sin(u*PI),()=>note(g,ax+(k?1:-1)*(220+45*u),304-u*64,1.1,ivory))
   }
   for(let j=0;j<3;j++){
     let u=clamp((t-(1+j*.235))/1.55)
     if(u>0&&u<1)alpha(g,Math.sin(u*PI),()=>glint(g,713+298*u,317-75*sin(PI*u)-21*u,10+j*3,gold,.17*u))
   }
 })
 script(g,o,[
   [0,3.44,'Pip sent her movie~to *GPT-6.3 Astra*.'],
   [3.52,6.68,'“Can you make me~a dance partner?”'],
   [6.77,10.61,'Astra heard two short~notes and a long one.'],
   [10.71,14.5,'It saw Pip rise~on the long note.'],
   [14.61,18.42,'Astra wrote *code*,~steps a computer follows.'],
   [18.51,22,'It worked like a roll~in a music box.']])
}
function duet(g,o,test){
 stage(g,o,test,t=>{
   let a=song(t,tune.both),b=song(t,tune.both.concat(tune.reply))
   const z=e(t,2.49,4.95),near=e(t,5.93,10.86),rest=e(t,14.2,16.54)
   const x=471+68*near+32*rest+12*sin(t*1.42)
   const y=420-136*a.rise+11*a.intake+7*a.flutter+8*sin(t*1.9)-28*rest
   const q=1177-83*z-54*near-28*rest+8*cos(t*1.4)
   const h=438+95*(1-z)-140*b.rise+6*b.flutter+8*sin(t*1.89+.39)-42*rest
   const r=.05*sin(t*2.6)-.285*a.lean-.14*span(t,3.4,4.73,5.67,6.82)-.07*rest
   const sr=.046*sin(t*2.5+.29)+.296*b.lean+.045*rest
   // From a handful of flecks to a chart of a whale.
   let rr=D.seed(20261211)
   for(let k=0;k<77;k++){
     const v=clamp((t-2.44-rr()*.9)/1.67),u=e(v,0,1),f=span(t,1.8,2.44,4.28,5.58)
     let angle=rr()*TAU,dist=Math.sqrt(rr())
     const endX=q+dist*198*cos(angle),endY=h+dist*86*sin(angle)
     let cx=mix(847+rr()*534,endX,u),cy=mix(520+rr()*69,endY,u)-71*sin(PI*u)
     let sz=(3+rr()*10)*f*(.77+.23*cos(k+t*3.9))
     glint(g,cx,cy,sz,k%3?gold:ivory,.62*u)
   }
   // Two bell strokes scatter light. The long note joins it into a constellation
   // whose points register to the same hand-painted stars on the puppet's back.
   const bright=span(t,2.58,3.61,3.92,4.74)
   if(bright>0){
     const body=[[108,145],[174,140],[227,101],[290,80],[316,45],[374,75],[419,65],[460,110]]
     const edge=[[26,36],[64,50],[92,89],[119,108],[78,136],[57,164],[27,168]]
     X(g,q,h,sr,-1,1,()=>{
       g.translate(-270,-142)
       function thread(pts,mark){
         for(let j=0;j<pts.length;j++){
           const [x,y]=pts[j],d=e(t,2.65+mark+.075*j,2.99+mark+.075*j)
           if(d<.001)continue
           if(j){
             const [a,b]=pts[j-1]
             alpha(g,d*bright,()=>line(g,a,b,mix(a,x,d),mix(b,y,d),gold,3))
           }
           const size=(1+.21*sin(6*t+j))*d*bright
           glow(g,x,y,32*size,'#ffcc5977');glint(g,x,y,17*size,ivory,.13)
         }
       }
       thread(body,.16)
       const tail=.66+.24*sin(TAU*(t+.21)/2.45-.39)+.27*b.lean
       at(g,99,143,1,()=>{g.translate(-121,-108);thread(edge,.02)},tail)
     })
   }
   const appear=e(t,3.62,4.44)
   if(t>=3.5){
     g.save();g.globalAlpha*=appear
     shade(g,q,568,253,43,'#21194087')
     trail(g,t+.4,q,h,1,-1,gold)
     const v=whale(g,'sky',t+.21,q,h,1,sr,{sky:true,turn:-1,effort:b.lean,voice:b.voice,
       blink:blinks(t,[5.98,8.6,11.1,14.82],.15),joy:Math.max(span(t,8.44,8.94,9.7,10.4),span(t,15.3,15.85,17,17.9))},test)
     breath(g,t,tune.both,v.mouth,-1,.82,gold)
     headspace(test,v,'answer')
     g.restore()
   }
   for(let j=0;j<2;j++){
     let time=tune.reply[0]+j*.5,age=t-time,u=clamp((age+.29)/1.14)
     if(u<=0||u>=1)continue
     let cx=1042+156*j,cy=331-57*u
     const k=span(u,0,.225,.508,.95)
     alpha(g,k,()=>{
       glow(g,cx,cy,95,'#ffc76b77')
       const swing=age<0?0:Math.sin(14*age)*.52*Math.exp(-2.34*age)
       sprite(g,'bell',cx,cy,{px:63,py:24,s:.91,r:swing})
       for(let l of [-1,1])glint(g,cx+l*63,cy+43,12*e(age,0,.14),ivory)
     })
   }
   shade(g,x,563,256,41,'#21194082')
   trail(g,t,x,y,1.03)
   const p=whale(g,'pip',t,x,y,1.03,r,{effort:a.lean,voice:a.voice,look:.68,
    blink:blinks(t,[.94,2.76,4.97,5.22,7.6,11.04,14.72],.15),
    joy:Math.max(span(t,8.44,8.89,9.54,10.3),span(t,15.3,15.85,17,17.9))},test)
   breath(g,t,tune.both,p.mouth,1,.82)
   headspace(test,p,'duet')
   if(appear===1)test('space between noses',q-206-p.nose[0]>21,q-206-p.nose[0])
   const shine=e(t,15,16.5)
   if(shine>0){glow(g,800,377,68*shine,'#ffcd7b77');glint(g,800,377,27*shine,gold,.19)}
 })
 script(g,o,[
  [0,3.49,'The computer ran~Astra’s code.'],
  [4.38,7.10,'Up swam a whale~made of stars!'],
  [7.20,11.27,'Astra had made *music*~and *animation*.'],
  [11.46,16.72,'Pip called it~her first *duet*.']])
}
module.exports={groups,decor,cover,lead:63,hinge:26,shut:30,rise:21,fold:16,tail:41,pages:[
 {name:'A wish',hold:240,rig:profile('pip'),draw:solo,moments:[[10,'The Milky Way'],[51,'Two quick notes'],[91,'A leap on the long note'],[198,'Still alone']]},
 {name:'A little movie',hold:528,rig:profile('film'),draw:workshop,moments:[[49,'A movie for Astra'],[119,'A request'],[176,'The first note'],[321,'The rise'],[372,'Computer instructions'],[492,'The music box roll']]},
 {name:'An answer',hold:408,rig:o=>({...profile('pip'),...(o.local>=3.5?profile('sky'):{})}),draw:duet,moments:[[35,'Waiting'],[78,'Two bells'],[94,'Gathering starlight'],[120,'A partner'],[224,'Music and animation'],[325,'Their first duet'],[397,'Together']]}
]}
