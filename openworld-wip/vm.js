// a jet launches a missile and a bomb; weapon shop window; artifact build
const {open}=require('./lib');(async()=>{const g=await open('out/artifact.html',{w:900,h:520,q:'medium'});
await g.ev(()=>{enterWorld("own16",{x:-1050,z:-600,yaw:0});P.pos.y=groundY(P.pos.x,P.pos.z)+150;D.landed=false;P.speed=80;P.vel.set(0,0,-80);D.wi=1;D.cool=0;keys.Space=true;for(let i=0;i<4;i++)tick(.033);keys.Space=false;for(let i=0;i<17;i++)tick(.033)});await g.shot('out/m_jet.png');
await g.enter('foot',{x:50,z:522,yaw:0});await g.ev(()=>{OW.openShop("gear","Gear");tick(.03)});await g.shot('out/m_shop.png');console.log(await g.ev(()=>SAVE_KEY),g.err);await g.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1)});
