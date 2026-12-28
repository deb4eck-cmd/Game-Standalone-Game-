# Weapons on aircraft: only combat jets carry any. The Fly missions lend a jet to everybody else. Better missiles, bombs and cannons.
P=[
# which Fly planes are combat jets, and the loan
('const save=()=>{try{localStorage.setItem(SAVE_KEY,JSON.stringify(Object.assign({},S,{coins:purse})))}catch(e){}};',
 '''/* combat jets are the only planes with weapons; LOAN.p remembers the player's own plane while a mission lends one */
const ARMJ=[7,9,10,11,15,16,17,26,27],LOAN={p:undefined},loanJet=()=>S.owned.filter(i=>ARMJ.includes(i)).sort((a,b)=>PLANES[b].price-PLANES[a].price)[0]||7,loanBack=()=>{if(LOAN.p!==undefined){S.plane=LOAN.p;LOAN.p=undefined}};
const save=()=>{try{localStorage.setItem(SAVE_KEY,JSON.stringify(Object.assign({},S,{coins:purse},LOAN.p===undefined?{}:{plane:LOAN.p})))}catch(e){}};'''),
# Fly missions
('MS[i];M.keep=M.on?M.keep:S.env;','MS[i];if(land)loanBack();else if(!ARMJ.includes(S.plane)){LOAN.p=S.plane;S.plane=loanJet()}M.arm=ARMJ.includes(S.plane);for(const k of["fire","msl","bmb","wpn","tgt"])$(k).style.display=M.arm?"":"none";M.keep=M.on?M.keep:S.env;'),
('sfx.start();radio(q[4],true)};','sfx.start();radio(q[4],true);if(LOAN.p!==undefined)pop("On loan: "+PLANES[S.plane].n)};'),
('function leave(){if(G.playing)keepCond();','function leave(){if(G.playing)keepCond();loanBack();'),
('function keepCond(){if(M.i==-2)return;','function keepCond(){if(M.i==-2||!owns(S.plane))return;'),
('function finish(ok,why){keepCond();','function finish(ok,why){keepCond();loanBack();'),
('const o=[...S.owned].sort((x,y)=>x-y);keepCond();','const o=S.owned.filter(i=>M.i==-2||ARMJ.includes(i)||i==S.plane).sort((x,y)=>x-y);if(!o.includes(S.plane))o.push(S.plane);keepCond();'),
('function dropBomb(){if(','function dropBomb(){if(!M.arm||'),
(' if(M.w==0&&trig&&',' if(M.arm&&M.w==0&&trig&&'),
(' if((K("KeyM")||K("KeyF")',' if(M.arm&&(K("KeyM")||K("KeyF")'),
('<div class="wp">${WPN.map(','<div class="wp" ${M.arm?"":"hidden"}>${WPN.map('),
('stop on a coloured ring for service and complete it.</p>','stop on a coloured ring for service and complete it.</p>${ARMJ.includes(S.plane)?"":`<p class="hint">The ${PLANES[S.plane].n} carries no weapons. You fly these missions in the ${PLANES[loanJet()].n}${owns(loanJet())?"":", on loan"}.</p>`}'),
('hiss(.07,2400,.16,500)}','hiss(.07,2400,.16,500);tone(92,.06,"sawtooth",.06,60)}'),
# world: loads
(',p:{v:p.cruise*1.05,a:p.acc*.8,t:p.turn,hp:120,to:30,dmg:9,rel:.1},x:{}}',',p:Object.assign({v:p.cruise*1.05,a:p.acc*.8,t:p.turn,hp:120,to:30},ARMJ.includes(i)?{dmg:9,rel:.1}:{}),x:{}}'),
('bomb:["Bombs","bomb",210,.85,15],','bomb:["Bombs","bomb",210,.85,15],gbomb:["Guided bomb","bomb",230,1.5,15],rot:["Rotary cannon","mg",5.5,.055,0],heavy:["Heavy cannon","mg",13,.11,0],'),
('plane:["gun","missile","bomb"]};','plane:["gun","missile","bomb"],stealth:["rot","missile","gbomb"],own7:["rot","missile","bomb"],own9:["gun","missile","gbomb"],own10:["heavy","rocket","bomb"],own11:["rot","missile"],own15:["missile","gbomb"],own16:["rot","missile","rocket"],own17:["gun","missile","rocket"],own26:["rot","missile","gbomb"],own27:["rot","missile","bomb"]};'),
('return{n:w[0],ty:w[1],','return{gd:w==WPNS.gbomb,n:w[0],ty:w[1],'),
# launching: real shapes, missiles drop clear of the wing before the motor lights
('const m=new THREE.Mesh(missG,propMat);m.scale.setScalar(w.dmg>200?2.2:w.ty=="rocket"?.7:1.1);let v;','const drop_=w.ty=="missile"&&D.kind=="plane",m=new THREE.Mesh(w.ty=="bomb"?w.gd?gbombG:dropG:w.ty=="rocket"?rockG:missG,ordM);m.scale.setScalar(w.ty=="bomb"?1.25:w.dmg>200?2.2:w.ty=="rocket"?.8:1.3);let v;'),
('else if(air)v=(fl?D.aimDir||k','else if(drop_){v=P.vel.clone();v.y-=3}else if(air)v=(fl?D.aimDir||k'),
('to:D.aimP.clone(),t:0,big:true,up:!air});if(w.ty!="bomb"){','to:D.aimP.clone(),t:0,big:true,up:!air,dl:drop_?.28:0,gd:w.gd});if(drop_)tone(180,.12,"square",.1,90);else if(w.ty!="bomb"){'),
('if(s.ty=="missile"){if(s.lk){','if(s.dl){if(s.t<s.dl)s.v.y-=16*dt;else{s.dl=0;hiss(1.3,2600,.45,320,"bandpass");tone(120,.6,"sawtooth",.07,55);burst(p,0xffd9a0,6,5,{size:1.8,life:.2});burst(p,0xe4e0d8,10,6,{size:2.4,life:1.6,smoke:1})}}else if(s.ty=="missile"){if(s.lk){'),
('else if(s.ty=="bomb")s.v.y-=14*dt;','else if(s.ty=="bomb"){s.v.y-=14*dt;if(s.gd){const h=Math.max(.5,p.y-s.to.y),T=Math.max(.35,(s.v.y+Math.sqrt(s.v.y*s.v.y+28*h))/14),q=ease(2.4,dt);s.v.x=lerp(s.v.x,clamp((s.to.x-p.x)/T,-150,150),q);s.v.z=lerp(s.v.z,clamp((s.to.z-p.z)/T,-150,150),q)}}'),
('if(s.ty=="missile"||s.ty=="rocket")for(let k=0;k<2;k++){','if((s.ty=="missile"||s.ty=="rocket")&&!s.dl)for(let k=0;k<3;k++){'),
('burst(tv,k?0xffb060:0xcfcac2,1,.8,{size:k?1.1:1.5,life:k?.18:1.3,smoke:k?0:1})}if(s.torp','burst(tv,k==1?0xffb060:0xdad6cf,1,.8,{size:k==1?1.2:1.3,life:k==1?.12:1.9,smoke:k==1?0:1})}if(s.torp'),
('else hiss(.06,2200,.12,500)}','else{hiss(.06,2200,.12,500);if(D.kind=="plane"||D.kind=="heli"){hiss(.09,700,.16,120);tone(w.dmg>10?74:98,.07,"sawtooth",.08,50)}}}'),
('m.scale.setScalar(w.ty=="torp"?2.2:w.auto?.7:1.7);','if(w.auto&&D.kind=="plane")m.scale.set(.42,.42,1.15);else m.scale.setScalar(w.ty=="torp"?2.2:w.auto?.7:1.7);'),
# the shapes themselves, nose along +z
('missG=mg([[CY(.14,.14,2,10).rotateX(Math.PI/2),0xe9ebec],[new THREE.ConeGeometry(.14,.5,10).rotateX(Math.PI/2).translate(0,0,1.25),0xc23428],[BX(.9,.03,.4).translate(0,0,-.8),0x50565c],[BX(.03,.9,.4).translate(0,0,-.8),0x50565c]])',
 '''ordFin=(s,z0,z1,z2,z3,k)=>[0,1,2,3].map(i=>{const q=new THREE.Shape();q.moveTo(z0,.08);q.lineTo(z1,s);q.lineTo(z2,s);q.lineTo(z3,.08);q.closePath();return[new THREE.ExtrudeGeometry(q,{depth:.02,bevelEnabled:false}).translate(0,0,-.01).rotateY(-Math.PI/2).rotateZ(i*Math.PI/2+Math.PI/4),k]}),ordTube=(p,k)=>[new THREE.LatheGeometry(p.map(([z,r])=>new THREE.Vector2(r,z)),18).rotateX(Math.PI/2),k],ordM=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.45,metalness:.25,side:2}),
missG=mg([ordTube([[-1.05,.0],[-1.05,.075],[-.98,.1],[1.02,.1]],0xbfc5c9),ordTube([[1.02,.1],[1.2,.088],[1.36,.058],[1.44,.0]],0x23272b),ordTube([[.72,.103],[.78,.103]],0xc9a227),ordTube([[-.1,.103],[-.04,.103]],0x6b4a2a),ordTube([[-1.08,.0],[-1.08,.06],[-1.04,.06]],0x15171a),...ordFin(.36,-1.02,-.98,-.72,-.5,0x9aa1a6),...ordFin(.27,.42,.48,.56,.8,0x9aa1a6)]),
rockG=mg([ordTube([[-1,.0],[-1,.07],[.85,.07]],0x5a6048),ordTube([[.85,.07],[.95,.085],[1.15,.06],[1.3,.0]],0x3a3f30),ordTube([[.7,.073],[.76,.073]],0xc9a227),...ordFin(.24,-1,-.98,-.84,-.72,0x4a4f3c)]),
dropG=mg([ordTube([[-1.1,.0],[-1.08,.07],[-.75,.12],[-.3,.215],[.25,.23],[.7,.19],[1.02,.08],[1.1,.0]],0x4b5340),ordTube([[.72,.19],[.79,.178]],0xc9a227),...ordFin(.33,-1.12,-1.08,-.82,-.62,0x3d4435)]),
gbombG=mg([ordTube([[-1.1,.0],[-1.08,.08],[-.75,.14],[-.3,.205],[.45,.21],[.78,.15],[.9,.09]],0x5d646a),ordTube([[.9,.09],[1.12,.09],[1.2,.06],[1.22,.0]],0x1e2226),ordTube([[.5,.21],[.57,.198]],0xc9a227),...ordFin(.42,-1.12,-1.08,-.8,-.55,0x4a5056),...ordFin(.28,.78,.82,.94,1.02,0x4a5056)])'''),
('m=new THREE.Mesh(msl?missG:shotG,msl?propMat:shotM[team])','m=new THREE.Mesh(msl?missG:shotG,msl?ordM:shotM[team])'),
('const m=new THREE.Mesh(w.ty=="torp"?missG:shotG,w.ty=="torp"?propMat:','const m=new THREE.Mesh(w.ty=="torp"?missG:shotG,w.ty=="torp"?ordM:'),
]
