// close-up pictures without the menus: node cu.js part prefix
const {open}=require('./lib');
const T={a:[['foot',50,470,0,'man',[1.4,1.6,-2.3],1.2],['coupe',50,430,0,'car',[3.6,1.7,-4.6],.7]],
b:[['foot',500,-300,2,'tree',[5,1.7,7],3],['foot',700,-700,2,'rock',[3,1.5,4],.8]],
c:[['foot',235,-930,0,'pine',[5,2,8],3],['own16',-900,-300,0,'jet',[9,3,-12],1]]};
(async()=>{const g=await open('out/all.html',{w:960,h:540,q:'high'});for(const[id,x,z,yaw,n,o,ty]of T[process.argv[2]]){await g.enter(id,{x,z,yaw});await g.step(1.2,.05);
await g.ev(a=>{for(const e of document.body.children)if(e.tagName!="CANVAS"&&!e.querySelector("canvas"))e.style.visibility="hidden";const[o,ty]=a,p=P.pos;const x=p.x+o[0],z=p.z+o[2];cam.position.set(x,Math.max(p.y+o[1],groundY(x,z)+1.2),z);cam.lookAt(p.x,p.y+ty,p.z);cam.updateMatrixWorld()},[o,ty]);
await g.ev(()=>{if(window.CU)CU();});await g.shot('out/'+(process.argv[3]||'cu')+'_'+n+'.png')}
console.log(g.err);await g.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1)});
