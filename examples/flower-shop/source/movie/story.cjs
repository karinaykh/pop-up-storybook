/* A Bouquet for Rain. All positions are paper units, and clocks are seekable. */
const D=require('./draw.cjs'), {letter,words}=require('./narrative.cjs')
const {overlap}=require('./contacts.cjs')
const {sprite,at,X,shade,drop,L,E,ring,sin,cos,PI,bump,e,lin,span,mix,clamp,wave,blinks}=D
const ink='#23384a', cream='#fff8dc', rose='#c73558'
const groups=['paper','jacket','curl','art']
function decor(g){sprite(g,'ground')}
function cover(g){
 sprite(g,'front')
 if(process.env.PLAIN_JACKET)return
 letter(g,'A Bouquet',406,124,85,{color:cream,arch:17,limit:602,weight:16,tracking:-1})
 letter(g,'for Rain',401,230,79,{color:'#ffda71',arch:5,limit:429,weight:16,tracking:1})
}
const rig={'Fern collar':{pin:.45}}
const times=[7.5,260/24,158/24]
const cracks=[[1118,652,7.24],[1352,627,7.99],[836,635,8.76]]
const reel=[572,497]
function float(t,i){
 const lift=i===2?1:e(t,2.47,4.97)
 const caught=i===2?1:e(t,4.81,5.23)
 const lean=i===2?.6:span(t,4.81,5.66,6.46,7.61)
 let rx=(i===0?1106:1223)+7*wave(t,5.8)-16*lean,ry=266+5*wave(t,3.7)+10*lean
 let x=mix(753,rx-206,lift)+18*wave(t,2.5)*sin(PI*lift)
 let y=mix(493,ry+63,lift)-62*sin(PI*lift)+4*wave(t,2.36)*caught
 return {rx,ry,x,y,lift,caught,lean,a:.075+.23*sin(PI*lift)-.14*caught+.09*wave(t,2.17)}
}
function kitten(g,t,i,f,test) {
 const gaze=[e(t,4.78,5.65),e(t,2.05,3.5),1-span(t,0,.64,4.1,4.95)][i]
 const blink=blinks(t,[[1.95,4.58,6.55],[1.04,5.54,9.87],[.84,3.94,5.64]][i],.13)
 const tilt=.062-.225*gaze+.024*wave(t,3.4)
 const nod=i===1?6*bump(t,2.37,.18)-5*bump(t,2.82,.31):2*wave(t,2.7)
 const collar=[447,464],pivot=[108,154]
 const collarBase=[340+107,464+nod]
 g.save();g.beginPath();g.rect(325,292,248,208);g.clip();sprite(g,'apron',340,nod);g.restore()
 D.supportPin(g,'head on collar',collarBase)
 at(g,collar[0],collar[1]+nod,1,()=>{
   g.translate(-pivot[0],-pivot[1])
   sprite(g,'fern')
   D.propPin(g,'head on collar',pivot)
   D.pose('Fern collar',{base:collarBase,tip:[collar[0],collar[1]+nod]})
   const smile=i===2&&t>4.15
   for(let s of [-1,1]){
      let x=111+s*35,y=91
      if(smile||blink>.74){L(g,'M'+(x-12)+' '+y+' q12 -13 24 0',cream,5);continue}
      X(g,x,y,0,1,1-.8*blink,()=>{
        E(g,0,0,16,18,'#ffdf7a')
        E(g,5,3-8*gaze,9.5,13,ink)
        ring(g,8,-2-8*gaze,4,cream)
      })
   }
 },tilt)
 const area=overlap('apron',340,nod,{},'fern',447,464+nod,{px:108,py:154,r:tilt},447,464+nod)
 test('fur overlaps collar',area>500,area)
 sprite(g,'counter')
}
function cloud(g,t,i,f,test) {
 let {rx,ry,lean}=f
 let blush=i===2?.92:i===1?e(t,5.86,6.86):0
 let sad=i===0?e(t,3.64,5.03):i===1?1-e(t,2.7,4):0
 const wonder=i===1?span(t,4.03,4.49,5.75,6.36):0
 const shut=i===2?span(t,4.45,4.78,7,7.3):i===1?e(t,6.17,6.47):0
 let blink=blinks(t,[[1.22,3.48,5.7],[1.41,3.9,5.85],[1.92,4.28]][i],.14)
 let gaze=i===0?mix(-6,6,e(t,2,5.93))*(1-e(t,5.95,6.6)):-6
 at(g,rx,ry,1,()=>{
   drop(g,5,8,5,'#30455a43',()=>sprite(g,'rain',-205,-118))
   if(blush) sprite(g,'blush',-205,-118,{a:blush})
   for(let s of [-1,1]){
     const x=s*47
     if(shut>.46||blink>.69){
       L(g,'M'+(x-14)+' 10 q14 '+(-3-19*shut)+' 28 0',ink,6.2)
     }else X(g,x+gaze,9,0,1,1-.8*blink,()=>{
       E(g,0,0,11+3*wonder,16+3*wonder,ink)
       ring(g,-3,-6,4.3,cream)
       ring(g,4,6,2.3,'#97bccc')
     })
     if(sad||wonder)D.alpha(g,sad+wonder,()=>L(g,'M'+(x-11*s)+' '+(-22-6*wonder)+' q '+(11*s)+' '+(-5-4*wonder)+' '+(24*s)+' '+(7*sad-4*wonder),ink,4.1))
   }
   if(wonder>.55)E(g,0,35,10,13,ink)
   else {
     let h=21-42*sad+9*shut
     L(g,'M-17 31 q17 '+h+' 34 0',ink,6.3)
   }
 },-.091*lean+.022*wave(t,4.04))
 test('cloud fits book',rx+192<1500&&ry>121,ry)
}
function packageFlight(g,t,i,f,test){
 const {x,y,lift,a,rx,ry,caught}=f
 const [ax,ay]=reel
 const sag=33*(1-lift)+27+6*wave(t,1.87)
 let line='M'+ax+' '+ay+' Q'+(.56*ax+.44*x)+' '+(.5*(ay+y)+sag)+' '+x+' '+y
 L(g,line,'#633d37',4.6);L(g,line,'#fff2b3',1.95)
 D.supportPin(g,'reel axle',reel)
 at(g,...reel,1,()=>{sprite(g,'wheel',-40,-40);D.propPin(g,'reel axle',[0,0])},-15.2*lift)
 D.supportPin(g,'kite bridle',[x,y])
 at(g,x,y,1,()=>{
    D.propPin(g,'kite bridle',[0,0])
    const flick=wave(t,1.31)
    // Cloth tails lie behind the lower spar.
    for(const s of [-1,1])L(g,'M0 91 q'+(-32+flick*13)+' 27 '+(-57+13*s)+' '+(5+13*s)+' t-49 '+(14*s),s>0?'#c93147':'#e7753a',6)
    drop(g,5,8,5,'#65343155',()=>sprite(g,'kite',-120,-153))
    D.supportPin(g,'red ribbon',[0,8])
    at(g,0,8,.93,()=>{
       D.propPin(g,'red ribbon',[0,0])
       sprite(g,'tulips',-105,-164)
    },.035*flick)
    sprite(g,'bow',0,105,{px:52,py:31,s:.47,r:.12*flick})
    let area=overlap('kite',-120,-153,{},'tulips',0,8,{px:105,py:164,s:.93,r:.035*flick},0,8)
    test('bouquet over kite at bow',area>600,area)
 },a)
 if(caught===1){
    const area=overlap('rain',rx-205,ry-118,{},'kite',x,y,{px:120,py:153,r:a},rx-162,ry+33)
    test('kite rests on lower puff',area>220,area)
 }
 test('kite above ground',y+130<648,y+130)
}
function courier(g,t,test){
 const x=732+583*e(t,.8,7.29),y=655, w=wave(t,1.16)
 shade(g,x+8,y-2,129,15,'#5b34296b')
 at(g,x,y,.91,()=>{
   D.supportPin(g,'daisies',[0,-90])
   at(g,0,-90,.66,()=>{
      sprite(g,'bunch',-105,-164)
      D.propPin(g,'daisies',[0,0])
   },-.25+.078*w)
   sprite(g,'snail',-124,-182)
   const area=overlap('snail',-124,-182,{},'bunch',0,-90,{px:105,py:164,s:.66,r:-.25+.078*w},0,-90)
   test('daisies meet shell', area>85, area)
   test('foot on paving',y===655&&x+115<1461,x)
 })
}
function shower(g,t,f){
 // Cream edges on the water read against the roofs at phone scale.
 for(let j=0;j<18;j++){
   const seed=.146*j+.01, u=lin(t,seed,seed+.41)
   const end=1111+[-42,24,-10,54][j%4]
   const h=440+[18,11,14,26][j%4]
   const x=mix(f.rx+end-1103+9*wave(j,3.6),end,u)
   const y=mix(f.ry+79,h,.57*u+.43*u*u)
   if(t<=seed||t>=seed+.73)continue
   if(u<1)at(g,x,y,.91*span(u,0,.1,.94,1),()=>{
       L(g,'M0 -22 Q18 5 8 13 Q0 21 -9 13 Q-18 7 0 -22Z',cream,5.3)
       sprite(g,'blue',-25,-32)
   },.14)
   if(u===1){
     let k=lin(t,seed+.41,seed+.73)
     for(let side of [-1,1]){
       let q=end+side*36*k,r=h-30*sin(PI*k)
       ring(g,q,r,5.1*sin(PI*k),'#47799a','#fffde4',1.9)
     }
   }
 }
}
function water(g,t,i,f,test){
 for(let [j,[x,y,b]] of cracks.entries()){
   let v=i===2?1:lin(t,b,b+.88), q=clamp(1.36*v-.36)
   const sx=f.rx+[-50,54,-59][j], sy=f.ry+20
   const mx=mix(sx,x,q),my=mix(sy,y,q*q)+41*v*(1-v)
   if(v>0&&v<1){
      sprite(g,'pink',mx,my,{px:25,py:32,s:1.04*e(v,0,.19),r:[.05,-.21,.32][j]*q})
      test('pink tear falls on page',my<=y+.5&&mx<1483,my)
   }
   let k=i===2?1-e(t,.13+j*.36,1.83+.43*j):e(t,b+.81,b+.95)
   if(k>0){
     const bounce=i===1?bump(t,b+1.02,.13):0
     E(g,x,y,(39+11*bounce)*k,9*k,'#d63f59b3')
     E(g,x-7,y-2,16*k,3*k,'#ffc7a4')
     if(bounce>.1)for(let z of [-1,1]){
        const u=lin(t,b+.88,b+1.27)
        ring(g,x+56*z*u,y-24*sin(PI*u),5*sin(PI*u),rose)
     }
   }
 }
}
function blossom(g,t,test){
 for(let [j,[x,y]] of cracks.entries()){
    let start=[.32,.98,1.63][j]
    let order=[1,2,0][j]
    let factor=[1.04,.92,1.01][j]
    let heights=[110,166,109]
    let v=e(t,start,start+1.07)
    if(v>0)shade(g,x,y+3,92*v,11*v,'#76442a80')
    for(let k of [1,0,2]){
       let s=k-1,off=start+.19*Math.abs(s)+(j===2&&s===1?.74:0)
       let u=e(t,off,off+1.14),bud=D.pop(t,off+.47,off+1.39,.87)
       if(u<=.0001)continue
       let sway=6*wave(t,2.4,j+k)*u+12*bump(t,off+1.26,.32)
       const h=heights[k]*factor*u,dx=(62*s*factor+sway)*u
       const tip=[x+dx,y-h], stem='M'+x+' '+y+' Q'+(x+dx*.21)+' '+(y-h*.57)+' '+tip.join(' ')
       L(g,stem,'#245342',10*u);L(g,stem,'#538f47',6*u)
       if(bud>.004){
         const tag='tulip '+j+'-'+k
         D.supportPin(g,tag,tip)
         at(g,...tip,bud*factor,()=>{
           D.propPin(g,tag,[0,0]);sprite(g,'bud'+((k+order)%3),-46,-81)
         },.36*s+.056*wave(t,2.4,j+k))
       }
       test('tulip stays rooted',x>730&&tip[1]>362&&Math.abs(dx)<100,tip[1])
    }
    for(let k of [-1,1,-.6,.6]){
       const s=Math.sign(k),q=e(t,start+.09,start+1.13)
       if(q>0)sprite(g,'leaf',x,y-3,{px:7,py:36,sx:factor*s*q,sy:factor*.88*q,r:s*(-1.73+1.12*Math.abs(k)+.043*wave(t,2.9,j))})
    }
 }
}
function pot(g,x,y,s,k){
 shade(g,x+8,y,93*s,13*s,'#64312966')
 sprite(g,'pot'+k,x,y,{px:96,py:219,s})
}
function caption(g,t,i){
 const cues=[
 [[.05,3.62,'All spring, Rain~watered Fern’s flowers.'],[3.77,7.31,'Everyone got a bunch.~Except *Rain.*']],
 [[.04,3.57,'Fern saved three tulips~for one last delivery.'],[3.76,5.23,'“For you, Rain!”',57,{side:'left'}],[5.34,7.22,'“For me?”',61,{side:'right'}],[7.38,10.61,'Rain cried~*three happy tears.*']],
 [[.18,2.26,'By breakfast…',54,{side:'left'}],[2.43,6.31,'even the cracks~had bouquets.']]
 ]
 words(g,t,cues[i])
}
function scene(g,{i,u,local},test){
 const t=clamp(local,0,times[i]),f=float(t,i)
 // The street and sky have separate feet. The winding line stays with the shop.
 const sky=1-(1-u)**1.32, shop=u,fore=u**1.34
 D.fold(g,800,566,sky,()=>{
   D.paperPin(g,'back seam',[800,566],[800,566])
   if(u===1)D.paperPin(g,'town clock',[786,426],[786,426])
   drop(g,4,6,5,'#57392740',()=>sprite(g,i===1?'dusk':'morning'))
 },.075)
 D.fold(g,800,656,u,()=>sprite(g,'stones'),.02)
 D.fold(g,351,575,shop,()=>{
   D.paperPin(g,'shop sill',[351,575],[351,575])
   drop(g,8,9,7,'#40274350',()=>sprite(g,'shop'))
   letter(g,'Fern’s Flowers',362,238,34,{limit:362,weight:14,color:cream})
   kitten(g,t,i,f,test)
   cloud(g,t,i,f,test)
   if(i===0)shower(g,t,f)
   if(i!==0)packageFlight(g,t,i,f,test)
   if(i!==0)water(g,t,i,f,test)
 },-.035)
 D.fold(g,800,614,fore,()=>{
   pot(g,189,603,.99,0);pot(g,319,622,.75,1);pot(g,564,619,.53,2)
   if(!i)pot(g,1111,582,.77,0)
   pot(g,1416,582,.76,3)
 },-.046)
 if(i===0)D.fold(g,800,655,fore,()=>courier(g,t,test),-.031)
 if(i===2)D.fold(g,800,650,fore,()=>blossom(g,t,test),-.04)
 if(u===1)caption(g,t,i)
 test('folio clock',t>=0&&t<=times[i],t)
}
module.exports={groups,decor,cover,lead:44,hinge:26,shut:26,tail:30,rise:18,fold:15,pages:[
 {name:'Spring mornings',hold:180,rig,draw:scene,moments:[[30,'Morning rain'],[97,'The last customer'],[156,'Fern notices']]},
 {name:'An evening delivery',hold:260,rig,draw:scene,moments:[[22,'Three for the kite'],[88,'Over the fold'],[132,'The gift'],[163,'A blush'],[185,'One tear'],[224,'Three'],[249,'Wet paving']]},
 {name:'Breakfast',hold:158,rig,draw:scene,moments:[[9,'Overnight'],[52,'The first flowers'],[96,'The late one'],[138,'A whole street in bloom']]}
]}
