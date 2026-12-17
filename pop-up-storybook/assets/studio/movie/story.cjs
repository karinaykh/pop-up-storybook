// Neutral registration test. Replace these drawings, beats and rehearsal score.
const D=require('./draw.cjs'),{format}=require('./book.cjs')
const groups=['paper','jacket','curl','art']
function decor(g){D.sprite(g,'ground')}
function cover(g){D.sprite(g,'front')}
function testFold(g,{u,i},test){
 const tall=format==='portrait'
 const x=tall?476:800, y=tall?940:582
 const piece=()=>{
   if(!i)D.paperPin(g,'foot',[x,y],[x,y])
   if(u===1)D.paperPin(g,'top of insert',[x,y-189],[x,y-189])
   D.sprite(g,'swatch',x,y,{px:121,py:189})
   // A moving paper fastener. Register both sides while drawing them.
   D.supportPin(g,'fastener',[x,y-126])
   D.at(g,x,y-126,1,()=>{
     D.propPin(g,'fastener',[0,0])
     D.ring(g,0,0,9,'#fff5da','#554940',2)
   })
   test('insert fits paper',x-121>(tall?158:60)&&x+121<(tall?798:1540))
 }
 // A single piece bridges the landscape fold. Portrait uses its own anchor.
 if(i===0)D.fold(g,x,y,u,piece)
 else D.slide(g,y-208,y+7,u,piece)
}
module.exports={groups,decor,cover,lead:22,tail:24,pages:[
 {name:'hinge',hold:34,rig:{},draw:testFold},
 {name:'slot',rise:20,fold:16,hold:34,rig:{},draw:testFold}
]}
