// quest robot: node tq.js part parts   walks through every step of every quest and reports what cannot be done
const {open}=require('./lib');const[,,A,N,only]=process.argv;(async()=>{const g=await open('out/all.html',{q:'low',w:320,h:200});await g.enter('foot');await g.step(1);
const ids=(await g.ev(()=>qu_Q.map(q=>q.id).concat(["job:parcel:3","job:taxi:4","job:tow:5"]))).filter((q,i)=>only?q==only:i%N==A);
await g.ev(()=>{window.sec=(t,f)=>{for(let i=0;i<t;i+=.033){D.safe=9;if(f)f();tick(.033)}};
window.toFoot=()=>{if(D.kind=="foot")return;if(!OW.exitVeh()){putVehicle("foot",{x:50,z:522,yaw:0})}sec(.1)};
window.talkAll=()=>{let n=0;while(hu_tk&&n++<60){hu_tk.ch||0;hu_talkGo();sec(.2);if(hu_tk&&n>3&&n%2)hu_talkPick(0);sec(.1)}return n};
window.runQ=id=>{const q=qu_def(id),log=[];enterWorld("foot");sec(.6);S.coins=9e5;OW.heat=0;qu_s().done={};qu_s().act={};qu_s().act[id]={s:0,d:0,v:null};if(q.main)for(let i=1;i<q.main;i++)qu_s().done["m"+i]=1;qu_track(id);let guard=0;
 while(guard++<30&&qu_s().act[id]){const R=qu_R;if(!R){log.push("no R");break}const s=R.s,i=R.a.s,nm=i+":"+s.k;const fail=t=>log.push(nm+" "+t);
  const put=(x,z,y)=>{P.pos.x=x;P.pos.z=z;P.pos.y=y===undefined?(qu_sea(D.kind)?1:groundY(x,z,60)):y;P.vel.set(0,0,0);P.speed=0;D.vy=0;D.hp=D.max;D.wreck=0};
  if(OW.modal)OW.close();
  if(s.use&&!qu_fits(s.use)){toFoot();sec(.4);let c=0;const v=()=>R.v;while(!v()&&c++<20)sec(.2);if(!v()){const f=s.from||qu_to&&[s.x||0,s.z||0];OW.teleport(f[0]+5,f[1]+5,0);sec(3)}if(!v()){fail("no vehicle");break}
   const d=[R.v.x,R.v.z];if(s.use.by&&R.v.qu){OW.teleport(s.use.by[0],s.use.by[1],0);sec(.5);const l=OW.near&&(OW.near.label.call?OW.near.label():OW.near.label);if(!/Go aboard|Board|Get in/.test(l))fail("pier label "+l);if(D.swim)fail("pier is water");OW.near?OW.use():OW.enterVeh(R.v);sec(1)}else{const w=R.v.u.wid*(R.v.kind=="plane"?.16:.5)+.8,y=R.v.yaw;OW.teleport(R.v.x+Math.cos(y)*w,R.v.z-Math.sin(y)*w,0,R.v.y);sec(.4);OW.toggleVeh();sec(1)}
   if(D.kind=="foot"&&R.v){fail("could not get in "+R.v.id);OW.enterVeh(R.v)}sec(.3);if(!qu_fits(s.use)){fail("wrong vehicle "+D.id);break}}
  if(["talk","act","photo","wear","buy"].includes(s.k)||s.foot)toFoot();
  if(OW.near&&0);const f=s.limit&&s.from||["race","chase"].includes(s.k)&&qu_from(R);if(f&&!R.run){put(f[0],f[1]);P.yaw=f[2]||0;sec(s.k=="race"?4.5:.3);if(!R.run)fail("does not start")}
  try{
  if(s.k=="talk"){const p=qu_at(s.who);OW.teleport(p[0]+1,p[1]+.8,0,p[3]);sec(1.5);const l=OW.near&&(OW.near.label.call?OW.near.label():OW.near.label);if(!l||!/Talk|Ask/.test(l))fail("label "+l+" npc "+!!qu_P[s.who]);l&&/Talk|Ask/.test(l)?OW.use():qu_talk(s.who);sec(.3);if(!hu_tk&&qu_R===R)fail("no talk");talkAll()}
  else if(s.k=="go"){put(s.x,s.z);sec(s.stop?11:1,()=>{if(qu_R===R){P.vel.multiplyScalar(.5)}})}
  else if(s.k=="act"){for(let k=0;k<s.pts.length&&qu_R===R;k++){const c=s.snap[k];OW.teleport(c[0]+.5,c[1]+.5,0,c[2]);sec(.4);const l=OW.near&&(OW.near.label.call?OW.near.label():OW.near.label);OW.use();if(!R.work&&qu_R===R&&!(R.a.d>>k&1))fail("no spot at "+k+" "+l);sec((s.t||1)+1)}}
  else if(s.k=="race"){let t=0;while(qu_R===R&&t<200){const o=onRoad(R.r,qu_d0(R,s)+(t+.1)*(R.r.foot?9.2:80),0,{});put(o.x,o.z,o.y||undefined);if(R.r.foot)P.pos.y=groundY(o.x,o.z,60);sec(.1);t+=.1;if(OW.modal){fail("modal "+$("owbox").textContent.slice(0,60));break}}R.TT=t}
  else if(s.k=="chase"||s.k=="follow"){let t=0;while(qu_R===R&&t<150){const o=onRoad(R.r,R.o.d-(D.kind=="foot"?3:14),0,{});put(o.x,o.z,D.kind=="foot"?groundY(o.x,o.z,60):o.y);P.speed=R.o.v;sec(.1);t+=.1;if(OW.modal){fail("modal "+$("owbox").textContent.slice(0,60));break}}}
  else if(s.k=="photo"){for(let k=0;k<s.pts.length+1&&qu_R===R;k++){sec(.1);const q=s.pts[R.pi||0],r=s.near?[s.near[0],s.near[1]]:null;let ok=0;for(let a=0;a<16&&!ok;a++){const d=r?0:(q[4]||20)*(a<8?.55:.8),x=r?r[0]:q[0]+Math.cos(a*.785)*d,z=r?r[1]:q[1]+Math.sin(a*.785)*d;const y=groundY(x,z,60);if(!r&&(y<1||!OW.canStand(x,z,y)))continue;OW.teleport(x,z,Math.atan2(-(q[0]-x),-(q[1]-z)));for(let e=.2;e>-.5&&!ok;e-=.1){look3.e=e;look3.a=Math.atan2(-(q[0]-x),-(q[1]-z));sec(.25);ok=R.see}}if(!ok){fail("cannot see "+q[3]);break}sec(.2);const l=OW.near&&OW.near.label;if(l!="Take the photo")fail("photo label "+l);OW.use();sec(.5)}}
  else if(s.k=="land"){const p=qu_xz(s);sec(2.2);put(p[0],p[2],p[1]===undefined?undefined:p[1]);D.landed=true;sec(11,()=>{if(qu_R===R&&D.kind!="foot"){D.landed=true;P.vel.multiplyScalar(.3);P.speed*=.3}})}
  else if(s.k=="gate"){for(let k=0;k<s.pts.length&&qu_R===R;k++){D.landed=false;put(s.pts[k][0],s.pts[k][2],R.y[k]);sec(.07)}}
  else if(s.k=="dive"){put(s.x,s.z,-s.dep-4);sec(2,()=>{if(qu_R===R)D.depth=s.dep+2});if(qu_R===R)fail("depth "+D.depth+" floor "+terrY(s.x,s.z))}
  else if(s.k=="hover"){sec(6,()=>{if(qu_R===R){D.landed=false;put(s.x,s.z,Math.max(groundY(s.x,s.z,60)+3,s.alt-4))}});if(qu_R===R)fail("alt "+P.pos.y+" ground "+groundY(s.x,s.z,60))}
  else if(s.k=="park"){put(s.x,s.z);P.yaw=s.yaw;sec(2)}
  else if(s.k=="shoot"){put(s.pts[0][0]+60,s.pts[0][1]+60,D.kind=="heli"||D.kind=="plane"?80:undefined);sec(1);if(!targets.length)fail("no targets");for(const t of targets)t.dead=true;sec(.5)}
  else if(s.k=="fire"){put(s.x+18,s.z);put(s.x+24,s.z);sec(12,()=>{if(qu_R===R){P.pos.x=s.x+24;P.pos.z=s.z;P.yaw=Math.PI/2;P.vel.set(0,0,0);keys.KeyF=keys.Space=keys.KeyF=true}});keys.KeyF=keys.Space=false}
  else if(s.k=="lose"){sec(1);const h=OW.heat;if(!h)fail("no heat");OW.heatFast=1;let t=0;while(qu_R===R&&t<150){OW.teleport(-900+Math.floor(t/30)*200,-700,0);sec(5);t+=5}log.push("lose "+t+"s heat "+h)}
  else if(s.k=="wear"||s.k=="buy"){const p=qu_shop(s);OW.teleport(p[0]+.4,p[1]+.4,0,p[2]);sec(.4);const l=OW.near&&(OW.near.label.call?OW.near.label():OW.near.label);if(!l)fail("no label");OW.use();sec(.3);if(s.k=="wear"){if(!OW.modal&&!OW.inside&&!OW.wardCam)fail("no wardrobe, label "+l);S.ow.look=OW.randomLook(5);OW.close()}if(OW.inside){const i=s.item=="gift"?"cap":s.item;const id=OW.ITEMS[i]?i:"donut";OW.emit("buy",id);sec(.3);OW.leaveRoom(true)}sec(.5);if(s.k=="buy"&&qu_R===R)fail("bought not, label "+l)}
  else fail("unknown kind")}catch(e){fail("ERR "+(e.stack||e).slice(0,200));break}
  if(OW.modal&&qu_R===R)fail("modal "+$("owbox").textContent.slice(0,50));
  if(qu_R===R&&R.a.s==i){sec(2);if(qu_R===R){fail("NOT DONE txt="+R.txt+" hold="+R.hold+" run="+R.run+" kind="+D.kind+" pos="+[P.pos.x|0,P.pos.y|0,P.pos.z|0]);R.a.s++;R.a.d=0;if(!q.steps[R.a.s])break;const Z=qu_s();qu_track(id)}}}
 return[id,q.n,q.steps.map(s=>s.k).join(),qu_s().done[id]||q.job&&!qu_s().act[id]?"OK":"FAIL",log]}});
for(const id of ids){const t=Date.now(),e0=g.err.length;console.log(JSON.stringify(await g.ev(id=>runQ(id),id)),((Date.now()-t)/1000).toFixed(0)+'s',g.err.slice(e0))}
await g.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,900));process.exit(1)})
