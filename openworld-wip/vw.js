// pictures of all weapons side by side, plane ordnance, and the shop board
const {open}=require('./lib');(async()=>{const g=await open('out/all.html',{w:1300,h:800,q:'medium'});await g.enter('foot',{x:50,z:522,yaw:0});await g.step(.3);
const a=await g.ev(()=>{const Y=140,X=50,Z=522;Object.keys(OW.WEAPONS).forEach((id,i)=>{const m=new THREE.Mesh(co_geo(id),co_gunM);m.rotation.y=-Math.PI/2;const k=id=="pistol"?1.9:1;m.scale.setScalar(k);m.position.set(X-.75+(i%2)*1.35,Y+.55-(i/2|0)*.48,Z);scene.add(m)});[missG,rockG,dropG,gbombG].forEach((q,i)=>{const m=new THREE.Mesh(q,ordM);m.rotation.y=Math.PI/2;m.scale.setScalar(.2);m.position.set(X-.9+i*.62,Y-.85,Z);scene.add(m)});return[X,Y,Z]});
await g.look('out/w_sheet.png',[a[0],a[1]-.1,a[2]+2.6],[a[0],a[1]-.1,a[2]],44);
await g.ev(()=>OW.enterRoom(Object.keys(OW.SHOPS).find(k=>OW.SHOPS[k].kind=="gear")||"gear"));await g.step(.5);await g.shot('out/w_shop.png');
console.log(g.err);await g.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1)});
