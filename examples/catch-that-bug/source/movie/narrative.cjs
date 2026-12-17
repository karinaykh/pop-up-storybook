// Story words sit on resting paper. Use side-by-side line fragments only on a wide spread.
const D=require('./draw.cjs'),{letter,measure}=require('./lettering.cjs'),C=require('./design.json')
const tall=C.format==='portrait'
function fitPhrase(s,options={}){
 if(tall){
   const {cap=43,minCap=35,y=1220,margin=0,side='auto',gutter,...style}=options
   const width=620-2*margin
   if(!['auto','right'].includes(side)||s.includes('~')||!s.trim())
     throw Error('Write a portrait line on the right page. Use | for a second line in words().')
   const unit=measure(s,1,style),size=Math.min(cap,width/unit)
   if(!(margin>=0&&size>=minCap-.001&&minCap>0))throw Error('Shorten the portrait caption or give it another beat: '+s)
   return [{text:s,x:476,y,cap:size,w:size*unit,page:1,style}]
 }
 const {cap=43,minCap=35,side='auto',y=750,gutter=39,margin=94,...style}=options
 if(!(cap>=minCap && minCap>0 && gutter>=24 && margin>=62 && margin+gutter<800))
   throw Error('Check the caption size and the clear space on the sheet.')
 if(!['auto','left','right','spread'].includes(side))throw Error('Unknown text placement: '+side)
 const mid=800,width=mid-gutter-margin
 const advance=t=>measure(t,1,style)
 const split=s.split('~').map(t=>t.trim())
 if(split.length>2||split.some(t=>!t.length))throw Error('Use one ~ between two phrases.')
 let parts=split
 if(parts.length===1 && (side==='spread'||(side==='auto'&&advance(s)*cap>width))){
   // Prefer a word space near the middle, never bisect a word or an emphasis span.
   const pairs=[]
   for(const item of s.matchAll(/\s+/g)){
     const a=s.slice(0,item.index).trim(),b=s.slice(item.index).trim()
     if(!a||!b||a.split('*').length%2===0)continue
     const l=advance(a),r=advance(b)
     pairs.push({a,b,score:Math.max(l,r)-(/[,.?!…]$/.test(a) ? .75 : 0)})
   }
   pairs.sort((a,b)=>a.score-b.score)
   if(pairs.length)parts=[pairs[0].a,pairs[0].b]
 }
 const lengths=parts.map(advance)
 const size=Math.min(cap,width/Math.max(...lengths))
 if(size<minCap-.001)throw Error('Reduce the wording, give it another beat or move the break: '+s)
 return parts.map((text,i)=>{
    const w=size*lengths[i]
    const page=parts.length===2?i:Number(side==='right')
    const x=parts.length===2?mid+(page?1:-1)*(gutter+w/2):(page?1600:0)+(page?-1:1)*(margin+width/2)
    return {text,x,y,cap:size,w,page,style}
 })
}
function say(g,s,opts={}){
 const runs=fitPhrase(s,{color:C.ink,accent:C.emphasis,weight:13.2,brushwork:.78,...opts})
 for(const r of runs){
   if(g.globalAlpha>.02 && D.lineProof)D.lineProof(r,g.globalAlpha)
   letter(g,r.text,r.x,r.y,r.cap,r.style)
 }
 return runs
}
// Compatibility for explicitly positioned lines. A line placed over the spine is reflowed.
function row(g,s,x,y,size=49,limit=1220,ink=C.ink){
 const cap=size*.8,style={color:ink}
 const w=measure(s,cap,style)
 if(tall)return say(g,s,{...style,cap,y})[0].w
 if(Math.abs(x-800)<Math.min(w,limit)/2+39)
   return say(g,s,{...style,cap,y}).reduce((v,r)=>v+r.w,0)
 return letter(g,s,x,y,cap,{...style,limit,minCap:34})
}
function words(g,t,cues){
 for(const [a,b,s,size=53,options={}] of cues){
   if(t<=a||t>=b)continue
   const lines=s.split('|')
   if(lines.length>2)throw Error('More than two lines. Split this thought across separate beats.')
   const ease=Math.min(.18,(b-a)*.22)
   const f=D.span(t,a,a+ease,b-ease,b)
   D.alpha(g,f,()=>{
     const base=options.y??(tall?(lines.length===2?1172:1220):(lines.length===2?702:750))
     lines.forEach((v,i)=>say(g,v,{cap:size*.8,...options,y:base+i*69}))
   })
 }
}
module.exports={row,words,say,fitPhrase,letter,measure}
