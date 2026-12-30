// portrait pictures of the player figure
const {open}=require('./lib');(async()=>{const g=await open(process.argv[2]||'out/all.html',{w:640,h:640,q:'high'});await g.enter('foot',{x:50,z:470,yaw:0});await g.step(.6);const p=await g.ev(()=>P.pos.toArray());
await g.ev(()=>{document.body.insertAdjacentHTML('beforeend','<style>body>*:not(canvas){visibility:hidden!important}canvas{visibility:visible!important}</style>')});
await g.look('out/h1.png',[p[0]+.35,p[1]+1.72,p[2]-.9],[p[0],p[1]+1.6,p[2]],45);await g.look('out/h2.png',[p[0]+1.2,p[1]+1.4,p[2]-2.4],[p[0],p[1]+.95,p[2]],50);console.log(g.err);await g.close()})()
