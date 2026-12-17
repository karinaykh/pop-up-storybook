/* The cast. The singers rest on the paper at their fingertips.
   The dancer's origin is the floor between the two tap shoes. */
const D=require('./draw.cjs'),A=require('./posture.cjs'),C=require('./cues.json')
const {overlap}=require('./contacts.cjs')
const {sin,cos,abs,PI,min,max,hypot,atan2}=Math
const {e,span,bump,mix,key,X,at,sprite,center,blinks,E,L,P,line}=D
const ink='#17263a',cream='#fff6d7'
const frogs=[
 {x:378,y:662,name:'Fable',scale:1,blink:[5,61,129,167,277,324,367,442,505]},
 {x:704,y:672,name:'Neon',scale:.935,blink:[8,81,139,168,191,258,335,357,422,513]},
 {x:1242,y:663,name:'Astra',scale:1.01,blink:[12,93,178,214,286,339,362,412,505]}]
const rig={}
for (const z of frogs){
 for(const s of [-1,1])rig[z.name+s]={pair:z.name,lengths:[36,36],side:s,wristLimit:1.4}
 rig[z.name+' neck']={pin:.3}
}
for(const s of [-1,1]){
 rig['coat'+s]={pair:'bug arms',lengths:[25,23],side:-s}
 rig['leg'+s]={pair:'bug legs',lengths:[21,21],side:s,flex:[.2,2.78],wristLimit:1.39,turnStep:.83,wristStep:.46,elbowStep:.55}
 rig['wing'+s]={pin:.4}
}
rig.cravat={pin:.4}
const rot=(x,y,r)=>[x*cos(r)-y*sin(r),x*sin(r)+y*cos(r)]
const from=(v,w)=>[v[0]+w[0],v[1]+w[1]]
function checkPaint(test,label,a,b,p,threshold){
 const v=overlap(...a,...b,...p)
 test(label,v>=threshold,v)
}
// At rest, the lips meet on one smooth curve. The two edges of that same
// curve separate before the catch. Nothing from a previous pose is left behind.
function expression(f,i,aim) {
  const takes=[
    span(f,94,101,136,143),
    max(span(f,140,145,167,172),span(f,169,174,199,205)),
    span(f,207,214,292,299)
  ]
  const open=max(takes[i], e(f,302+i,310))
  const listen=span(f,44+i*7,65+i*7,98+i*11,119+i*11)
  const startled=span(f,296,302,338,352)
  const puzzled=[span(f,54,78,139,164),span(f,198,209,223,236),span(f,284,296,304,311)][i]
  const happy=e(f,376+4*i,407+4*i)
  const grin=(1-open)*[0,1,.0][i]*(1-aim)*(1-puzzled)*(1-startled)
  const calm=(1-aim*.8)*(1-puzzled)*(1-startled)
  const x=[8,1,-8][i]*open
  const y=mix([1,2,1][i],5,open)
  const w=mix([45,35,47][i]-11*aim-6*startled,[32,33,32][i]+happy*4,open)
  const smile=[15,13,18][i]*calm+1.4*listen-11*puzzled-4*aim
  const corner=mix(-smile*.66,-3-happy*5,open)
  const middle=mix(.54*smile-5*grin,1,open)
  const a=19*open+13.2*grin
  const roof=middle-a*.89, floor=middle+a*1.01
  return {open,x,y,w,corner,roof,floor,grin,slant:[-.049,.02,.065][i]*(1-open)}
}

function lips(g,b,test){
  const {open,x,y,w,corner,roof,floor,grin,slant}=b.lips
  const plum='#412239'
  test(b.n+' mouth stays in chin',y+floor<31&&y+roof>-22&&abs(x)+w<53,[x,y,w,roof,floor])
  X(g,x,y,slant,1,1,()=>{
    const lift=mix(.45,.8,open),h=roof-corner,k=floor-corner
    const upper=['M',-w,corner,'C',-w*.89,corner+lift*h,-w*.57,roof,w*-.02,roof,
      'C',w*.55,roof,w*.9,corner+lift*h,w,corner].join(' ')
    g.lineCap='round';g.lineJoin='round'
    if(floor-roof<.45){
      L(g,upper,plum,5.8)
    }else{
      const shape=[upper,'C',w*.9,corner+lift*k,w*.55,floor,0,floor,
        'C',-w*.56,floor,-w*.89,corner+lift*k,-w,corner,'Z'].join(' ')
      P(g,shape,'#682339')
      if(grin>.01){
        g.save()
        g.clip(new D.Path2D(D.path(shape)))
        E(g,-3,floor+2,w*.72,11*grin,'#ef7770',null,1,-.08)
        E(g,-9,floor-5*grin,6*grin,1.55*grin,'#ffb784')
        g.restore()
      }
      L(g,shape,plum,4.6)
    }
    D.supportPin(g,b.n+' mouth',[0,0])
  })
}

function frogState(f,i,bug){
 const z=frogs[i], n=z.name
 const tries=[[[98,110,120,139]],[[142,153,159,171],[173,181,191,205]],[[214,225,273,292]]][i]
 const trying=tries.reduce((m,j)=>m+span(f,...j),0)
 const p=e(f,306+i*2,320+i)+.22*bump(f,321+i*2,4)
 const strain=trying+p
 const beat=C.taps.reduce((v,[k])=>v+bump(f,k+1.7*i,2.8),0)
 const aim=[span(f,51,73,109,122),span(f,133,144,189,200),span(f,200,218,275,293)][i]
 const look=atan2(bug.y-92-(z.y-139),bug.x-z.x)
 const d=cos(look),towards=[1,.35,-1][i]
 const whew=bump(f,132+i*34,5)
 const side=trying*d*21+towards*p*17+aim*d*7
 const lift=3.3*sin(.124*f+i*2.4)-18*strain-13*aim+7*whew+7*beat+8*bump(f,358+i*2,5)
 const neck=[side,-73+lift]
 const roll=.11*d+.055*sin(f*.088+i)+.18*aim*d+.11*towards*p-.1*towards*bump(f,356+i*3,6)+.05*beat
 const turn=from(neck,rot(0,-33,roll))
 const lips=expression(f,i,aim)
 const mp=from(neck,rot(lips.x,-33+lips.y,roll))
 const root=from([z.x,z.y],mp.map(v=>v*z.scale))
 const q=blinks(f,z.blink,3.1)
 return {...z,i,n,roll,turn,neck,d,look,root,strain,aim,trying,side,beat,lips,q}
}
function frog(g,b,f,test){
 const {i,n,x,y,scale,neck,side,roll,turn,d,look,root,beat,strain,aim,trying,q}=b
 at(g,x,y,scale,()=>{
   const chest=['chest'+i,side*.43,0,{px:169,py:162}]
   sprite(g,...chest)
   // Chest is a single sitting cut-out, with two independently jointed forelegs.
   for(const s of [-1,1]){
     const id=n+s
     const start=[s*63+side*.43,-64],end=[s*91,-17]
     const pose=A.reach(rig[id],start,end)
     const a=pose.elbow
     pose.hand=PI*.5-s*.11
     D.pose(id,pose)
     const seg=(a,b)=>['limb'+i,a[0],a[1],{px:23,py:21,sx:36/80,sy:.79,r:atan2(b[1]-a[1],b[0]-a[0])}]
     const top=seg(start,a),low=seg(a,end)
     const hand=['hand'+i,...end,{px:37,py:13,r:pose.hand-PI*.5,s:.87}]
     sprite(g,...top);sprite(g,...low);sprite(g,...hand)
     checkPaint(test,'body to upper leg '+id,chest,top,start,80)
     checkPaint(test,'foreleg hinge '+id,top,low,a,40)
     checkPaint(test,'wrist paint '+id,low,hand,end,55)
     test('hand rests on leaf '+id,abs(end[1]+17)<.1)
   }
   const pivot=from(turn,rot(0,33,roll))
   D.pose(n+' neck',{base:neck,tip:pivot})
   D.supportPin(g,n+' collar',neck)
   const head=['cheeks'+i,...turn,{px:166,py:158,r:roll}]
   checkPaint(test,n+' head to body',chest,head,pivot,206)
   at(g,...turn,1,()=>{
     D.propPin(g,n+' collar',[0,33])
     if(i===1){
       D.supportPin(g,'race knot',[-111,-96])
       at(g,-111,-96,1,()=>{D.propPin(g,'race knot',[0,0]);sprite(g,'race',0,0,{px:101,py:29,sx:.73})},.15+.12*sin(f*.34)+.25*trying)
     }
     sprite(g,'cheeks'+i,0,0,{px:166,py:158})
     const widen=bump(f,359+i*2,7)+.5*bump(f,377+i*2,3)
     for(const s of [-1,1]){
       const ex=s*65,ey=-73+(i===1?6:0)
       const k=look-roll
       // Round eye bulges and closed lids both follow the head.
       if(q<.93){
         X(g,ex,ey,0,.97,1-q,()=>{
           center(g,'eye',0,0)
           center(g,'pupil',14*cos(k),14*sin(k),{s:.95-.11*widen})
         })
       }else L(g,`M${ex-26} ${ey} q26 13 52 0`,ink,6)
     }
     if(i===0)sprite(g,'specs',0,-158-4*aim+2.8*beat,{px:166})
     lips(g,b,test)
   },roll)
   test(n+' pads on paper',x>220&&x<1390&&y<682)
 })
 D.propPin(g,n+' mouth',root)
}
function dance(f) {
 let lifts=[0,0],steps=[0,0],weight=0,push=0,bounce=0
 for(const [k,s] of C.taps){
   bounce+=bump(f,k+.75,2.23)
   if(!s)continue
   const side=(s+1)/2
   const q=span(f,k-8,k-4,k-4,k)
   lifts[side]=max(lifts[side],q)
   steps[side]=max(steps[side],q*(k%3?10:13))
   weight-=s*q*4
   push+=s*bump(f,k,2.5)
 }
 const j=D.lin(f,474,486)
 const jump=38*4*j*(1-j)
 const bend=span(f,490,C.bow,506,517)
 return {lifts,steps,weight,push,bounce,jump,bend}
}
function bug(g,f,b,test,printed=false){
 const pose=(id,q)=>{if(!printed)D.pose(id,q)}
 const support=(n,p)=>{if(!printed)D.supportPin(g,n,p)}
 const prop=(n,p)=>{if(!printed)D.propPin(g,n,p)}
 const {x,y,s=1,bank=0}=b
 const {lifts,steps,weight,push,bounce,jump,bend}=dance(f)
 const flight=printed?0:1-e(f,357,376)
 const encore=span(f,478,485,491,495)+e(f,507,520)
 const strut=e(f,384,402)
 const hip=[weight,-44+2.8*bounce+2*bend]
 const lean=bank+strut*.06*sin(.51*f)+.82*bend-.11*encore
 const cls=printed?0:blinks(f,[58,120,161,195,277,330,372,440,503],2.8)
 at(g,x,y-jump*s,s,()=>{
    for(const m of [-1,1]){
      const idx=(m+1)/2
      const lift=lifts[idx]
      const footX=15+steps[idx]+flight*7+2*encore
      const ankle=[m*footX,-13-16*lift-(5+3*sin(f*.42+m*1.7))*flight]
      const hipPoint=from(hip,rot(m*10,0,lean))
      const leg=A.reach(rig['leg'+m],hipPoint,ankle)
      const shin=leg.elbow
      // Ankle heading is perpendicular to the sole. On landing both heels are flat.
      const tilt=-m*(lift*.52+flight*.26)
      leg.hand=PI/2+tilt
      pose('leg'+m,leg)
      line(g,...hipPoint,shin[0],shin[1],ink,8)
      line(g,shin[0],shin[1],...ankle,ink,7.2)
      sprite(g,'shoe',...ankle,{px:19,py:22,sx:m*.79,sy:1,r:tilt})
      if(!printed&&f>=C.land&&jump<.01&&lift<.01){
        test('heel meets bow '+m,abs(ankle[1]+13)<.25,ankle[1]+13)
        support('tap sole '+m,[m*footX,0])
        at(g,...ankle,1,()=>prop('tap sole '+m,[0,13]),tilt)
      }
    }
    at(g,...hip,1,()=>{
      for(const m of [-1,1]){
        const shoulder=[m*20,-46]
        const wp=[m*19,-38]
        const flap=flight*(.37+.37*sin(f*1.68))+.17*strut*sin(.54*f)
        support('silk'+m,wp)
        const wingAngle=m*(-.46+.87*flap-.21*encore)
        at(g,...wp,1,()=>{
           prop('silk'+m,[0,0])
           sprite(g,'wing',0,0,{px:12,py:43,sx:m*(.69-.24*flap),sy:.61})
        },wingAngle)
        pose('wing'+m,{base:wp,tip:from(wp,rot(0,0,wingAngle))})
        const up=printed?.49:flight*(.18+.11*sin(f*.16+m))+strut*(.33+.15*sin(f*.34+m*2))+.35*encore-.32*bend*m
        const dir=.99-up*1.74
        const arm=A.pose(rig['coat'+m],shoulder,{angle:m===1?dir:PI-dir,flex:.54+.3*(1-up),wristTurn:m*.13})
        pose('coat'+m,arm)
        const {elbow,wrist}=arm
        line(g,...shoulder,elbow[0],elbow[1],ink,9)
        line(g,elbow[0],elbow[1],wrist[0],wrist[1],ink,7)
        sprite(g,'mitt',wrist[0],wrist[1],{px:8,py:23,r:arm.hand,sx:.69,sy:.69*m})
        if(!printed)test('glove outside coat '+m,m*wrist[0]>42,m*wrist[0])
      }
      sprite(g,'waistcoat',0,0,{px:56,py:77})
      const neck=[0,-52]
      const tilt=-.45*lean-.1*cos(f*.091)-.31*bump(f,386,7)+.34*bend-.13*encore
      support('silk collar',neck)
      const cheek=from(neck,rot(0,-42,tilt))
      const cravat=from(cheek,rot(0,42,tilt))
      pose('cravat',{base:neck,tip:cravat})
      const roll=printed?0:flight*D.clamp(bank*2,-1,1)
      at(g,...cheek,1,()=>{
         prop('silk collar',[0,42])
         sprite(g,'beetle',0,0,{px:70,py:83})
         for(const m of [-1,1]){
           if(cls>=.89||bend>.91)L(g,`M${m*16-9} -6 q9 -6 18 0`,ink,4.5)
           else X(g,m*16,-6,0,1,1-cls,()=>{
             E(g,0,0,12.5,16,cream,ink,3)
             E(g,roll*4,flight*4+2,6.5,9,ink)
             E(g,roll*4-1,flight*4-2,2,2,cream)
           })
         }
      },tilt)
    },lean)
 })
}
module.exports={frogs,rig,frogState,frog,bug,dance}
