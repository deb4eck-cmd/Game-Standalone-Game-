// how the weapons are held: from the side and from behind, aiming and not
const {open}=require('./lib');(async()=>{const g=await open('out/all.html',{w:420,h:420,q:'medium'});await g.enter('foot',{x:50,z:430,yaw:0});await g.step(.3);
await g.ev(()=>{const s=document.createElement('style');s.textContent='#hud,#owbar{display:none!important}';document.head.append(s)});
for(const w of process.argv[2].split(','))for(const aim of[1,0]){const a=await g.ev(([w,aim])=>{OW.clearHeat();OW.give(w,1);OW.weapon=null;OW.equip(w);coX.aimK=!!aim;look3.a=0;look3.e=.06;for(let i=0;i<40;i++)tick(.033);return[...P.pos.toArray(),P.yaw]},[w,aim]);const[x,y,z]=a;
await g.look(`out/h_${w}${aim}s.png`,[x+2,y+1.5,z-.5],[x,y+1.25,z-.2],42);await g.look(`out/h_${w}${aim}b.png`,[x-.9,y+1.8,z+1.7],[x,y+1.25,z],42)}
console.log(g.err);await g.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1)});
