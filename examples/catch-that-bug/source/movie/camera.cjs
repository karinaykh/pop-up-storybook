const fs=require('node:fs'),path=require('node:path'),{once}=require('node:events')
const contacts=require('./contacts.cjs')
const {tracker}=require('./posture.cjs')
const story=require('./story.cjs')
const {plan,frame,prepare,locate}=require('./director.cjs')
const D=require('./draw.cjs')
const [op,wp,...args]=process.argv.slice(2)
const width=Number(wp), portrait=plan.format==='portrait'
const designW=plan.width,designH=plan.height, height=width*designH/designW
async function main(){
 if(op==='plan'){console.log(JSON.stringify(plan));return}
 if(!['look','still','video','check'].includes(op)||!Number.isInteger(width)||width<160||width%(portrait?18:16))throw Error('Bad operation or width')
 const surface=D.surface(width,height),g=surface.getContext('2d')
 g.scale(width/designW,width/designW)
 await prepare()
 const checks={},poses=[],type=[]
 D.lineProof=({text,x,y,cap,w,page},opacity)=>{
   const left=x-w/2,right=x+w/2
   if(portrait){
     test('type clears spine',page===1&&left>=158)
     test('type fits paper',right<=798&&y+cap*.4<1370&&y-cap*1.2>217)
   }else{
     test('type clears spine',page===0?right<=776:page===1&&left>=824)
     test('type fits paper',left>=60&&right<=1540&&y+cap*.4<823&&y-cap*1.2>151)
   }
   const a=[text,Number(left.toFixed(2)),Number(right.toFixed(2)),y,Number(cap.toFixed(2))]
   type.push([frameNumber,...a,+opacity.toFixed(3)])
 }
 let frameNumber=0
 const test=(label,ok,metric='')=>{
   if(!ok)throw Error('Frame '+frameNumber+' · '+label+' '+metric)
   checks[label]=(checks[label]||0)+1
 }
 // Register the visible cast separately from the drawing. The same checks
 // run for stills, the full rehearsal and the encoded sequence.
 // Check an actual landmark while its local transform is active.
 function projected(ctx,[x,y]){
   const m=ctx.getTransform(),s=designW/width
   return [s*(m.a*x+m.c*y+m.e),s*(m.b*x+m.d*y+m.f)]
 }
 D.paperPin=(ctx,id,local,[pageX,pageY])=>{
   const [x,y]=projected(ctx,local),drift=Math.hypot(x-pageX,y-pageY)
   test('paper pin '+id,drift<.5,drift)
 }
 // A support may itself be moving. Sample both anchors in their own drawing
 // transforms before either is restored. Either layer can be drawn first.
 const joints=new Map()
 function register(side,ctx,id,xy){
   if(typeof id!=='string'||!id.trim())throw Error('Use a named attachment')
   const pair=joints.get(id)||{}
   if(pair[side])throw Error('Frame '+frameNumber+' · duplicate '+side+' pin '+id)
   pair[side]=projected(ctx,xy)
   joints.set(id,pair)
 }
 D.supportPin=(ctx,id,xy)=>register('support',ctx,id,xy)
 D.propPin=(ctx,id,xy)=>register('prop',ctx,id,xy)
 function checkJoints(){
   for(const [id,{support,prop}] of joints){
     if(!support||!prop)throw Error('Frame '+frameNumber+' · missing '+(support?'prop':'support')+' pin '+id)
     const gap=Math.hypot(support[0]-prop[0],support[1]-prop[1])
     test('attachment '+id,gap<.5,gap)
   }
 }
 const rig=tracker(test)
 D.pose=(id,p)=>{rig.record(id,p);poses.push({frame:frameNumber,id,pose:structuredClone(p)})}
 D.logPose=(id,z)=>poses.push({frame:frameNumber,id,...z})
 function render(k){
   frameNumber=k
   joints.clear()
   g.clearRect(0,0,designW,designH)
   const o=locate(k), page=o.i>=0&&o.u>.001 ? story.pages[o.i] : null
   const manifest=page ? page.rig : (story.outsideRig ?? {})
   if(manifest===undefined)throw Error('Declare rig for '+page.name+' in story.cjs. Use {} for a spread without articulated limbs.')
   const active=typeof manifest==='function'?manifest(o):manifest
   if(active==null)throw Error('Missing rig declaration at frame '+k)
   rig.begin(k,active)
   contacts.begin(test)
   const state=frame(g,k,test)
   checkJoints()
   contacts.end()
   rig.end()
   return state
 }
 if(op==='look'){
   // These are local offsets on a fully open spread. They never drive the
   // animation. Keep the timing of a reaction independent of earlier turns.
   const shots=[{frame:0,label:'Cover'}]
   for(const [i,s] of plan.spreads.entries()){
     if(i)shots.push({frame:plan.turns[i-1],label:'Turn '+i})
     const hold=s.settle-s.ready
     const authored=story.pages[i].moments
     if(authored!=null&&!Array.isArray(authored))throw Error('Use an array of [frame, label] for moments on '+s.name)
     const sampled=!authored?.length
     let steps=authored
     if(sampled){
       const total=Math.min(hold,Math.max(3,Math.min(7,Math.ceil(hold/(2*plan.fps)))))
       steps=Array.from({length:total},(_,j)=>[Math.floor((j+.5)*hold/total),'Sample '+(j+1)])
     }
     let previous=-1
     for(const step of steps){
       if(!Array.isArray(step)||step.length!==2||!Number.isInteger(step[0])||
           step[0]<=previous||step[0]>=hold||typeof step[1]!=='string'||!step[1].trim())
         throw Error(s.name+' needs increasing [frame, label] pairs with local frames 0 to '+(hold-1)+'. Check '+JSON.stringify(step))
       const [local,label]=step
       shots.push({frame:s.ready+local,spread:s.name,local,label:label.trim(),sampled})
       previous=local
     }
     if(sampled)console.log('Time samples for '+s.name+'. Set page.moments to inspect the specific action.')
   }
   shots.push({frame:plan.count-1,label:'Closing cover'})
   const cols=Math.max(1,Math.min(portrait?4:3,Math.floor(1600/width)))
   const band=48, capacity=cols*Math.max(1,Math.floor(1740/(height+band)))
   const sheets=[]
   for(let start=0;start<shots.length;start+=capacity){
     const batch=shots.slice(start,start+capacity),across=Math.min(cols,batch.length)
     const sheet=D.surface(across*width,Math.ceil(batch.length/across)*(height+band))
     const page=sheet.getContext('2d')
     page.fillStyle='#fbf6e9'
     page.fillRect(0,0,sheet.width,sheet.height)
     for(const [i,shot] of batch.entries()){
       const x=i%across*width,y=Math.floor(i/across)*(height+band)
       render(shot.frame)
       page.drawImage(surface,x,y)
       const where=(shot.frame/plan.fps).toFixed(2)+' s  ·  f'+shot.frame+(shot.spread?'  ·  '+shot.spread:'')
       D.text(page,shot.label,x+10,y+height+19,16,'#243945','','Georgia','left',width-20)
       D.text(page,where,x+10,y+height+37,12,'#83442d','','Georgia','left',width-20)
     }
     const suffix=start?'-'+String(sheets.length+1).padStart(2,'0'):''
     const file='out/look'+suffix+'.png'
     fs.writeFileSync(file,sheet.toBuffer('image/png'))
     sheets.push({file,shots:batch})
   }
   fs.writeFileSync('work/storyboard.json',JSON.stringify({fps:plan.fps,sheets},null,2))
   console.log('Storyboard',sheets.map(s=>s.file).join(', '),'\nRead the pictures without their labels, then check the moving proof.')
   return
 }
 const list=op==='still'?args.map(Number):Array.from({length:plan.count},(_,n)=>n)
 const stats=[]
 for(const k of list){
   const data=render(k)
   stats.push([k,data.phase,+data.q.toFixed(4),+data.u.toFixed(4)])
   if(op==='still'){
     fs.mkdirSync('out',{recursive:true})
     fs.writeFileSync(path.join('out',String(k).padStart(4,'0')+'.png'),surface.toBuffer('image/png'))
   }
   if(op==='video'&&!process.stdout.write(surface.data()))await once(process.stdout,'drain')
 }
 if(op!=='still'){
   fs.mkdirSync('work',{recursive:true})
   fs.writeFileSync('work/motion.json',JSON.stringify({checks,poses,stats,posture:rig.counts}))
   fs.writeFileSync('work/lettering.json',JSON.stringify({count:stats.length,fields:['frame','words','left','right','baseline','cap','opacity'],type}))
   console.error('Checked',stats.length,'frames.',checks)
   console.error('Posture samples by declared part',rig.counts)
 }
}
main().catch(e=>{console.error(e);process.exitCode=1})
