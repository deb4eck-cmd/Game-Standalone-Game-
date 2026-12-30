// stone arches: pictures, passage in a jet, coins, collision with a leg, sea stacks clear of coins and quests
const {open}=require('./lib');(async()=>{const g=await open('out/all.html',{w:960,h:540,q:'high'});await g.enter('own16',{x:1278,z:-1100,yaw:0});
console.log(await g.ev(()=>{const r=[];OW.arches.forEach(([x,z],i)=>{const A=land.naA[i];/* straight through at 6 m */const n=[A.q,A.c],y=A.y+7;D.landed=false;D.gear=0;let c0=S.ow.flags.arch?S.ow.flags.arch.length:0;const w=typeof D.wreck;P.pos.set(x-n[0]*60,y+2,z-n[1]*60);P.yaw=Math.atan2(-n[0],-n[1]);P.pitch=0;P.roll=0;P.speed=90;P.vel.set(n[0]*90,0,n[1]*90);let dead=0;for(let k=0;k<42;k++){P.pos.y=Math.max(P.pos.y,y);tick(.033);if(D.wreck||D.dead)dead=1}r.push([i,(S.ow.flags.arch||[]).length-c0,dead,+(P.pos.distanceTo(tv.set(x,y,z))).toFixed(0)])});return JSON.stringify([r,S.ow.flags.arch,S.coins])}));
console.log(await g.ev(()=>JSON.stringify({coins:qu_CN.map(q=>Math.min(...land.naA.map(a=>Math.hypot(a.x-q[0],a.z-q[1])),...na_NE.concat(na_SE).map(a=>Math.hypot(a[0]-q[0],a[1]-q[1])))).filter(d=>d<25),tris:0})));
await g.enter('suv',{x:1278,z:-960,yaw:.5});await g.ev(()=>{document.body.insertAdjacentHTML('beforeend','<style>body>*:not(canvas){visibility:hidden!important}canvas{visibility:visible!important}</style>')});
const Y=await g.ev(()=>land.naA[0].y);await g.look('out/a1.png',[1240,Y+7,-960],[1278,Y+11,-1027],60);
await g.enter('foot',{x:1540,z:-900,yaw:0});await g.look('out/a2.png',[1600,Y+22,-930],[1545,Y+14,-985],60);
await g.enter('jetski',{x:2150,z:-760,yaw:-2});await g.look('out/a3.png',[2150,9,-740],[2240,14,-805],60);
console.log(g.err);await g.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,900));process.exit(1)});
