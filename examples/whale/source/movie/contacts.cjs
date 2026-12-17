// Register this before loading draw callers. Measure actual overlapping paint near
// each joint at a constant scale, independent of perspective or camera motion.
const D=require('./draw.cjs')
const original=D.sprite,m=88
const patch=D.surface(m,m).getContext('2d')
let active=null,checks=null
function mask(anchor,other){
 const {a,b,c,d,e,f}=anchor.matrix,det=a*d-b*c
 const w=other.matrix,x=w.e-e,y=w.f-f
 patch.resetTransform()
 patch.clearRect(0,0,m,m)
 patch.setTransform((d*w.a-c*w.b)/det,(a*w.b-b*w.a)/det,(d*w.c-c*w.d)/det,(a*w.d-b*w.c)/det,
  (d*x-c*y)/det-anchor.x+m/2,(a*y-b*x)/det-anchor.y+m/2)
 original(patch,other.key,other.x,other.y,other.opts)
 return patch.getImageData(0,0,m,m).data
}
function touch(label,anchor,others,threshold=45){
 if(!anchor||!others.length||others.some(x=>!x))throw Error('Missing paint for '+label)
 const main=mask(anchor,anchor),layers=others.map(v=>mask(anchor,v))
 let pixels=0
 for(let k=3;k<main.length;k+=4)if(main[k]>=127&&layers.some(layer=>layer[k]>=127))pixels++
 checks(label,pixels>=threshold,pixels)
}
D.sprite=(g,key,x=0,y=0,opts={})=>{
 original(g,key,x,y,opts)
 if(!checks||!/^((ka|pa)(Upper|Lower|Cuff|Hand|Paw|Band))/.test(key))return
 const matrix=g.getTransform()
 if(Math.abs(matrix.a*matrix.d-matrix.b*matrix.c)<1e-7)return
 const mark={key,x,y,opts,matrix}
 if(/^(ka|pa)Upper/.test(key)){
   checks('previous sleeve closed',!active)
   active={upper:mark,palm:[]}
 }
 if(!active)return
 if(/^(ka|pa)Lower/.test(key))active.lower=mark
 if(/^(kaHand|paPaw)/.test(key))active.palm.push(mark)
 if(/^(kaCuff|paCuff|paBand)/.test(key)){
   const {upper,lower,palm}=active
   touch('elbow paint',lower,[upper])
   touch('cuff to sleeve',mark,[lower])
   touch('cuff to hand',mark,palm)
   active=null
 }
}
// Two drawings in one local coordinate space. Count shared opaque pixels around (x,y).
const probe=D.surface(88,88).getContext("2d")
function sample(name,x,y,o){
 probe.clearRect(0,0,88,88)
 original(probe,name,x,y,o)
 return probe.getImageData(0,0,88,88).data
}
function overlap(k1,x1,y1,o1,k2,x2,y2,o2,x,y) {
 const A=sample(k1,x1-x+44,y1-y+44,o1),B=sample(k2,x2-x+44,y2-y+44,o2)
 let count=0
 for(let i=3;i<A.length;i+=4)if(A[i]>127&&B[i]>127)count++
 return count
}
module.exports={
 overlap,
 begin(test){checks=test;active=null},
 end(){if(active)checks('sleeve complete',false);checks=null},
 touch
}
