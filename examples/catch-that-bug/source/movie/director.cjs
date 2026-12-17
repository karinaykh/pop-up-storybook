// Integer frames. The drawing of a frame must never depend on its predecessor.
const D=require('./draw.cjs')
const {binding,turn}=require('./binding.cjs')
const look=require('./design.json')
const S=require('./story.cjs')
const {format,G}=require('./book.cjs')
const fps=24, half=G.turnFrames/2
function timeline(s) {
 const {lead=36,tail=35,hinge=26,shut=hinge,rise=17,fold=12}=s
 const length=(name,v)=>{if(!Number.isInteger(v)||v<2)throw Error('Invalid frame count for '+name);return v}
 ;[lead,tail,hinge,shut,rise,fold].forEach((v,i)=>length('timing '+i,v))
 if(!s.pages?.length)throw Error('Supply at least one spread')
 let at=lead+hinge
 const turns=[],names=new Set()
 const spreads=s.pages.map(({name,hold,draw},i)=>{
   if(!name||names.has(name)||typeof draw!=='function')throw Error('Unique spread name and drawing function required')
   names.add(name)
   if(i>0){turns.push(at+half);at+=G.turnFrames}
   const up=length(name+' rise',s.pages[i].rise??rise),down=length(name+' fold',s.pages[i].fold??fold)
   const start=at,ready=at+up,settle=ready+length(name,hold),end=settle+down
   at=end
   return {name,start,ready,settle,end}
 })
 return {design:look.name,format,width:G.width,height:G.height,turnFrames:G.turnFrames,fps,lead,tail,hinge,shut,spreads,turns,close:at,count:at+shut+tail,groups:s.groups}
}
const plan=timeline(S)
function locate(n){
 if(!Number.isInteger(n)||n<0||n>=plan.count)throw RangeError('Frame outside film: '+n)
 const p=plan,t=n/fps
 const q=D.swing(n,p.lead,p.lead+p.hinge)*(1-D.swing(n,p.close,p.close+p.shut))
 const j=p.turns.findIndex(c=>n>=c-half&&n<c+half)
 const i=p.spreads.findIndex(s=>s.start<=n&&n<s.end)
 const a=p.spreads[i]
 const u=a?D.swing(n,a.start,a.ready)*(1-D.swing(n,a.settle,a.end)):0
 const local=a?(n-a.ready)/fps:0
 const phase=i>=0?a.name:j>=0?'turn '+(j+1):n<p.lead?'cover':n<p.lead+p.hinge?'opening':n<p.close+p.shut?'closing':'end'
 return {n,t,i,j,q,u,local,phase}
}
function frame(g,n,check){
 const o=locate(n),{t,q,u,i,j}=o
 const test=check||(()=>{})
 const end=n>=plan.close
 g.save()
 D.init(g)
 const ref=g.getTransform()
 const fixed=()=>{
   const m=g.getTransform()
   test('fixed viewpoint',['a','b','c','d','e','f'].every(k=>Math.abs(m[k]-ref[k])<1e-5))
 }
 // Only the author of this story supplies scenery. No paint is composited over it.
 g.save()
 S.decor(g,t,q,end)
 g.restore()
 // Keep the viewpoint fixed as the board pivots and the leaves curl.
 fixed()
 // The first landscape endpaper opens with its board. Only a landed page
 // can replace it or the bare portrait lining with a reverse face.
 const turned=plan.turns.some(c=>n>=c+half)
 binding(g,q,turned,ctx=>S.cover(ctx,t,end),test)
 if(j>=0){
   const f=n-plan.turns[j]
   test('curl on open book',q===1&&u===0&&Math.abs(f)<=half)
   if(Math.abs(f)<half){
     const leaf=D.bank['flipped'+(half+f)]
     test('curl inside frame',leaf.y>0&&leaf.y+leaf.h<G.height)
   }
   turn(g,f,j,t,S.onTurn)
 }
 if(i>=0&&u>.001){
   test('spread on open book',q===1&&j===-1)
   g.save()
   fixed()
   S.pages[i].draw(g,o,test)
   fixed()
   g.restore()
 }
 g.restore()
 return o
}
async function prepare(){await D.load(...plan.groups)}
module.exports={frame,prepare,plan,locate,timeline}
