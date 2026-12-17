// Actor-local coordinates, y down. Depth points toward the reader.
// Use the same joints for drawing and measuring. Render state never depends on a previous frame.
const {abs,hypot,min,max,sin,cos,atan2,acos,PI}=Math
const point=p=>Array.isArray(p)&&(p.length===2||p.length===3)&&p.every(Number.isFinite)
const sub=(p,q)=>[p[0]-q[0],p[1]-q[1],(p[2]??0)-(q[2]??0)]
const norm=p=>hypot(...p)
const wrap=r=>atan2(sin(r),cos(r))
const angle=(u,v)=>acos(max(-1,min(1,(u[0]*v[0]+u[1]*v[1]+u[2]*v[2])/(norm(u)*norm(v)))))
function links(m){
 if(!Array.isArray(m?.lengths)||m.lengths.length!==2||!m.lengths.every(k=>Number.isFinite(k)&&k>0)||![1,-1].includes(m.side))
   throw Error('Define two positive lengths and side +1 or -1 in actor space')
 return m.lengths
}
// Position a free arm. All angles are radians. Hand points along +x at zero.
function pose(model,shoulder,{angle:a,flex,upperTilt=0,lowerTilt=0,wristTurn=0}){
 const [u,v]=links(model), b=a+model.side*flex
 if(!point(shoulder)||![a,flex,upperTilt,lowerTilt,wristTurn].every(Number.isFinite)||
    flex<0||flex>=PI||max(abs(upperTilt),abs(lowerTilt))>=PI/2)throw Error('Invalid arm pose')
 const step=([x,y,z=0],l,t,r)=>[x+l*cos(r)*cos(t),y+l*sin(r)*cos(t),z+l*sin(t)]
 const elbow=step(shoulder,u,upperTilt,a)
 return {shoulder,elbow,wrist:step(elbow,v,lowerTilt,b),hand:b+wristTurn}
}
// A planar grip with a fixed bend side. Reject impossible targets before painting.
function reach(model,shoulder,wrist,wristTurn=0){
 const [u,v]=links(model)
 if(!point(shoulder)||!point(wrist)||!Number.isFinite(wristTurn))throw Error('Invalid reach')
 const [x,y,z]=sub(wrist,shoulder),d=hypot(x,y)
 if(z!==0||d<=abs(u-v)||d>=u+v)throw Error('No bent planar reach at distance '+d+'. Move the body or target, or pose in depth.')
 const t=(d*d+u*u-v*v)/(2*d)
 const a=atan2(y,x)-model.side*acos(max(-1,min(1,t/u)))
 const elbow=[shoulder[0]+u*cos(a),shoulder[1]+u*sin(a),shoulder[2]??0]
 return {shoulder,elbow,wrist,hand:atan2(wrist[1]-elbow[1],wrist[0]-elbow[0])+wristTurn}
}
// Defaults are review limits for a small illustrated figure at 24 fps.
// Set them once for the actual drawing and action. Travel is relative to the shoulder.
function inspect(m,p,prev){
 const issues=[]
 const flag=(k,v)=>issues.push([k,v])
 if(m?.pin!=null){
   if(!Number.isFinite(m.pin)||m.pin<0||!point(p?.base)||!point(p?.tip))return [['invalid attachment',null]]
   const d=norm(sub(p.tip,p.base))
   if(d>m.pin)flag('attachment gap',d)
   return issues
 }
 const [U,V]=links(m)
 const {tolerance=.03,flex=[.04,2.78],wristLimit=.95,elbowStep=.42,wristStep=.4,turnStep=.66}=m
 if(!Array.isArray(flex)||flex.length!==2||![...flex,tolerance,wristLimit,elbowStep,wristStep,turnStep].every(v=>Number.isFinite(v)&&v>=0)||
    flex[0]>flex[1]||flex[1]>PI||tolerance>=1)throw Error('Invalid arm limits')
 if(!point(p?.shoulder)||!point(p.elbow)||!point(p.wrist)||!Number.isFinite(p.hand))return [['missing joint or hand heading',null]]
 const u=sub(p.elbow,p.shoulder),v=sub(p.wrist,p.elbow),l=norm(u),r=norm(v)
 if(abs(l/U-1)>tolerance)flag('upper length',l)
 if(abs(r/V-1)>tolerance)flag('forearm length',r)
 const b=angle(u,v)
 if(!Number.isFinite(b)||b<flex[0]||b>flex[1])flag('elbow angle',b)
 const cross=u[0]*v[1]-u[1]*v[0]
 if(m.side*cross<=0)flag('elbow bend side',cross)
 if(hypot(v[0],v[1])<1e-6)flag('hidden forearm projection',r)
 const wrist=wrap(p.hand-atan2(v[1],v[0]))
 if(abs(wrist)>wristLimit)flag('wrist angle',wrist)
 if(prev){
   const a=sub(prev.elbow,prev.shoulder),c=sub(prev.wrist,prev.elbow)
   const de=norm(sub(u,a))/U,dw=norm(sub(sub(p.wrist,p.shoulder),sub(prev.wrist,prev.shoulder)))/(U+V)
   if(de>elbowStep)flag('elbow jump',de)
   if(dw>wristStep)flag('wrist jump',dw)
   if((a[0]*c[1]-a[1]*c[0])*cross<0)flag('elbow reversal',cross)
   const old=angle(a,c)
   if(abs(b-old)>turnStep)flag('elbow turn',b-old)
   if(abs(wrap(p.hand-prev.hand))>turnStep)flag('hand turn',wrap(p.hand-prev.hand))
 }
 return issues
}
// Match the lengths in actor space, before projection. Two unlabelled
// limbs on a single figure are the common case. Pins have no counterpart.
function checkPairs(profiles,test){
 const groups=new Map()
 const limbs=[...profiles].filter(([,m])=>m?.pin==null)
 for(const [id,profile] of limbs){
   const {pair}=profile
   if(pair===false)continue // A single limb or a deliberately asymmetric design.
   if(pair===undefined && limbs.length>2)
     throw Error('Set pair on '+id+' to the actor and limb group, or false for an unpaired limb')
   if(pair!==undefined && (typeof pair!=='string'||!pair.trim()))
     throw Error('Use a non-empty pair name or false on '+id)
   const key=pair?.trim()
   const group=groups.get(key)??[]
   group.push([id,links(profile)])
   if(group.length>2)throw Error('More than two limbs in pair '+key+'. Give each pair its own name.')
   groups.set(key,group)
 }
 for(const group of groups.values()){
   if(group.length!==2)continue
   const [[a,left],[b,right]]=group
   for(const i of [0,1]){
     const longer=Math.max(left[i],right[i]),shorter=Math.min(left[i],right[i])
     test('paired lengths '+a+' / '+b+' segment '+(i+1),longer<=1.2*shorter,
       left[i]+' vs '+right[i]+'. Check the proportions at rest and stage the reach with the same lengths.')
   }
 }
}
// A declaration is independent of draw order. Missing, duplicate and unexpected IDs are errors.
function tracker(test){
 let expected,seen,last=new Map(),frame=-1,previousFrame=-2
 const counts=Object.create(null)
 function begin(n,rig={}){
   if(!rig||typeof rig!=='object'||Array.isArray(rig))throw Error('Expected an object of joint profiles')
   expected=new Map(Object.entries(rig))
   checkPairs(expected,test)
   seen=new Map()
   frame=n
 }
 function record(id,p){
   if(!expected?.has(id))throw Error('Frame '+frame+' · unexpected pose '+id)
   if(seen.has(id))throw Error('Frame '+frame+' · duplicate pose '+id)
   const prev=previousFrame===frame-1?last.get(id):undefined
   const issues=inspect(expected.get(id),p,prev)
   for(const [kind,v] of issues)test(id+' '+kind,false,v)
   test('posture '+id,issues.length===0)
   counts[id]=(counts[id]??0)+1
   seen.set(id,structuredClone(p))
 }
 function end(){
   for(const id of expected.keys())test('expected pose '+id,seen.has(id),'missing')
   previousFrame=frame
   last=seen
   expected=null
 }
 return {begin,record,end,counts}
}
module.exports={pose,reach,inspect,tracker}
