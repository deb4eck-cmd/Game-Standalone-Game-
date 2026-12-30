// survey pictures of the game as a player sees it: node sv.js part prefix
const {open}=require('./lib');const T={d:[['foot',-60,600,1.5,'street'],['foot',-330,-420,1.2,'lake'],['foot',-1200,-300,.6,'airport']],
a:[['foot',50,522,0,'plaza'],['coupe',50,430,0,'car'],['foot',-60,600,1.5,'street']],
b:[['foot',-330,-420,1.2,'lake'],['foot',500,-300,2,'country'],['coupe',900,-650,1.2,'desert']],
c:[['foot',600,890,3.1,'beach'],['foot',-1200,-300,.6,'airport'],['suv',235,-930,0,'mount']]};
(async()=>{const g=await open('out/all.html',{w:960,h:540,q:'high'});for(const[id,x,z,yaw,n]of T[process.argv[2]]){await g.enter(id,{x,z,yaw});await g.step(1.2,.05);await g.ev(()=>document.querySelectorAll("body *").forEach(e=>{if(/Follow the mark/.test(e.textContent)&&!e.querySelector("canvas"))e.style.visibility="hidden"}));await g.shot('out/'+(process.argv[3]||'sv')+'_'+n+'.png')}
console.log(g.err);await g.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1)});
