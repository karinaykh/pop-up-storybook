const fs=require('fs'),path=require('path')
const {loadImage,createCanvas}=require('@napi-rs/canvas')
const I=require('../src/ink.cjs')
const bank=Object.create(null),root=path.resolve(__dirname,'..')
async function load(...groups){
 for(let group of groups.flat()){
  const dir=path.join(root,'build',group)
  const db=JSON.parse(fs.readFileSync(path.join(dir,'index.json'),'utf8'))
  for(let [k,d] of Object.entries(db)){
   if(bank[k]&&bank[k].group!==group)throw Error('Duplicate plate name '+k)
   if(!bank[k])bank[k]={...d,group,img:await loadImage(path.join(dir,k+'.png'))}
  }
 }
}
function sprite(g,name,x=0,y=0,o={}){
 const d=bank[name];if(!d)throw Error('Missing painted cel '+name)
 const {s=1,sx=s,sy=s,r=0,px=0,py=0,a=1}=o
 if(a<.001||Math.abs(sx)<.0003||Math.abs(sy)<.0003)return
 g.save();g.translate(x,y);if(r)g.rotate(r);g.scale(sx,sy)
 if(a<1)g.globalAlpha*=a
 g.drawImage(d.img,d.x-px,d.y-py,d.w,d.h);g.restore()
}
function center(g,name,x,y,o={}){
 let d=bank[name];sprite(g,name,x,y,{px:d.W/2,py:d.H/2,...o})
}
const pivot=require('./design.json').format==='portrait'?476:800
function layer(g,y,amount,slant,fn,x=pivot){I.fold(g,x,y,amount,fn,slant)}
// A sliding paper figure. Scenery is hinged at the foot of the spread,
// but a performer rides through a slot and keeps a round face throughout.
function tab(g,x,y,k,fn,slant=0,height=510){
 if(k<=.002)return
 const q=I.clamp(k),u=1-q
 g.save()
 if(u>.0003){
   g.beginPath();g.rect(-2048,-1500,4096,y+1506);g.clip()
 }
 g.translate(x+slant*127*u,y+height*u-189*Math.max(0,k-1))
 g.transform(1-u*.043,0,u*slant*.23,1-u*.11,0,0)
 g.translate(-x,-y)
 fn()
 g.restore()
}
// Slide one performer and everything it holds vertically through a slit.
// The artwork is in page coordinates and must fit between top and base.
// Unlike fold, this never distorts the face or the painted pose.
function slide(g,top,base,k,draw,{drift=0,lip=0}={}){
 if(!Number.isFinite(k)||!(base>top)||!Number.isFinite(base-top))throw Error('Check the slide and its paper bounds')
 const left=1-I.clamp(k)
 g.save()
 if(left>0){
   g.beginPath();g.rect(-1600,-1800,4800,1800+base+lip);g.clip()
   g.translate(left*drift,left*(base+lip-top+2))
   g.globalAlpha*=I.e(k,.015,.18)
 }
 draw()
 g.restore()
}
// Paint a sheet with a real opening. Paint what lies behind it first.
// The path and the sheet must use the same local coordinates.
function cutout(g,hole,paint){
 const path=new I.Path2D(I.path(hole))
 path.rect(-4096,-4096,8192,8192)
 g.save();g.clip(path,'evenodd');paint();g.restore()
}
module.exports={...I,load,bank,root,sprite,center,layer,tab,slide,cutout}
