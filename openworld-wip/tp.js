// every Fly plane in the world: menu list, buy, test drive, take-off
const {open}=require('./lib');(async()=>{const g=await open('out/all.html',{q:'low',save:{coins:500000,owned:[0]}});
console.log(await g.ev(()=>{const l=vList("Aircraft");return{fly:l.filter(i=>i.startsWith("own")).length,of:PLANES.length,all:l.length}}));
console.log('buy',await g.ev(()=>{vShop("tab:Vehicles");tab="Vehicles";vShop("vcat:Aircraft");let n=0;while(vOwn(vsel)&&n++<60)vShop("vsel:1");const id=vsel;vShop("vbuy");if(ask){ask[2]();ask=null}return[id,vOwn(id),S.veh.own.filter(q=>q.startsWith("own")).length]}));
const bad=await g.ev(()=>{const bad=[];for(let i=0;i<PLANES.length;i++){try{enterWorld("own"+i);for(let k=0;k<6;k++)tick(.033);if(D.id!="own"+i||D.kind!="plane")bad.push(i+" "+D.id);leaveWorld()}catch(e){bad.push(i+" "+e.message)}}return bad});
console.log('not working',bad);
console.log('takeoff',await g.ev(()=>{enterWorld("own20");keys.ShiftLeft=true;for(let t=0;t<14;t+=.033)tick(.033);keys.KeyW=true;const y=P.pos.y;for(let t=0;t<6;t+=.033)tick(.033);return[PLANES[20].n,Math.round(y),Math.round(P.pos.y),Math.round(P.speed),D.wreck]}));
console.log('errors',g.err.slice(0,5));await g.close()})();
