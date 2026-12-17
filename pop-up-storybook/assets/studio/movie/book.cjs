// Coordinates of the two separately composed editions. Never transform
// an illustration to make a different aspect ratio.
const D=require('./draw.cjs'),C=require('./design.json')
const format=C.format??'landscape', G=require('./geometry.json')[format]
if(!G)throw Error('Choose landscape or portrait in design.json')
const {pin,top,edge,foot,leafX,leafY,sx}=G
function tabs(g,right){
 for(const [j,t] of (C.tabs||[]).entries()){
   if((t.side==='right')===right)
      D.sprite(g,'index'+j,pin+(right?1:-1)*(edge+22),t.y,{px:88,py:36,sx:right?1:-1})
 }
}
function sheet(g,reverse){
 D.sprite(g,reverse?'bdReverse':'bdPage',0,0,{px:leafX,sx})
}
function stationary(g){
 tabs(g,true)
 g.save()
 // One pixel of underlap at the hinge avoids an antialias crack.
 g.beginPath();g.rect(pin-1,0,G.width,G.height);g.clip()
 D.sprite(g,'steady')
 g.restore()
 g.save()
 g.beginPath();g.rect(pin,0,G.width,G.height);g.clip()
 g.translate(pin,leafY)
 sheet(g,false)
 g.restore()
 D.shade(g,pin,(top+foot)*.5,43,(foot-top)*.46,C.ink+'37')
 D.line(g,pin,leafY+G.leafHead,pin,foot-48,C.ink+'69',2.6)
 D.line(g,pin+3,leafY+G.leafHead+3,pin+3,foot-51,C.light+'7e',2.1)
}
module.exports={G,format,stationary,sheet,tabs}
