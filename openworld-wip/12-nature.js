/* ===================== MODULE ow-12-nature.js ===================== */
/* ---- big stones modelled in Blender: arches and needles in the desert, stacks in the sea. Every arch pays once for a passage ---- */
const na_AR=[[1278,-1027,.5],[1488,-697,2.2],[1966,-1059,1.2],[1100,-1364,2.7],[1068,-1012,-.3]],na_SC=4.6,na_CO=[0xc98b5a,0xb97a4c,0xd39a68],
 na_NE=[[1621,-1196,3.4],[1650,-1176,2.1],[1324,-1265,2.8],[1874,-820,2.6],[1890,-838,3.8],[1540,-980,4.2],[1562,-962,2.4],[2108,-701,3.6],[1588,-1465,3.9],[1167,-640,2.2]],
 na_SE=[[-2003,1340,7],[-2030,1372,4.5],[-2168,1015,6],[-2207,382,8],[-2180,420,4],[2249,100,7],[2252,-818,8.5],[2225,-780,5],[2118,-1291,6],[-2220,-1046,7.5],[1363,-2297,7],[-633,-2199,8],[-600,-2230,5],[2012,-1876,6.5]];
OW.arches=na_AR;
OW.on("build",(grp,L)=>{const lo=(x,z,r)=>{let y=1e9;for(let k=0;k<8;k++)y=Math.min(y,terrY(x+Math.cos(k*.785)*r,z+Math.sin(k*.785)*r));return y},a=[],n=[],s=[],b=[];
 L.naA=na_AR.map(([x,z,yaw],i)=>{const S_=na_SC,y=lo(x,z,17)+.3,c=Math.cos(yaw),q=Math.sin(yaw),at_=u=>[x+c*u*S_,z-q*u*S_];a.push(M4(x,y,z,S_,yaw));
  for(const e of[-1,1]){let p=at_(e*3.95);addCol({x:p[0],z:p[1],r:1.75*S_,top:y+3*S_});p=at_(e*2.75);addCol({x:p[0],z:p[1],r:1.05*S_,bot:y+3.0*S_,top:y+5.2*S_})}
  solid(x,z,1.7*S_,1.05*S_,yaw,y+5.6*S_,y+3.55*S_);for(let k=0;k<4;k++){const w=i*1.7+k*1.57+.6,X=x+Math.cos(w)*34,Z=z+Math.sin(w)*30;if(!roadAt(X,Z,9))b.push([X,Z,1.3+hash(i,k)*2.2,k])}
  return{x,z,y,c,q,s:null}});
 for(const[x,z,k]of na_NE){if(roadAt(x,z,k*2.4+4))continue;const y=lo(x,z,k*2)+.6*k;n.push(M4(x,y,z,k,x));addCol({x,z,r:1.7*k,top:y+3*k});addCol({x,z,r:1.0*k,bot:y+3*k,top:y+6.4*k})}
 for(const[x,z,k]of na_SE){const y=Math.min(-1,terrY(x,z)+.4*k);s.push(M4(x,y,z,k,z));addCol({x,z,r:1.9*k,top:y+3*k});addCol({x,z,r:1.1*k,bot:y+3*k,top:y+6.4*k});L.naB=1}
 inst(grp,blGeo("arch"),rockMat,a,na_CO,true);inst(grp,blGeo("spire"),rockMat,n,na_CO,true);inst(grp,blGeo("spire"),rockMat,s,[0x9a948a,0x8a867e,0xa8a094],true);
 const sl=[];for(const[x,z,k,i]of b){const y=terrY(x,z)-.12*k;sl.push(M4(x,y,z,k,i*2+x));addCol({x,z,r:1.05*k,top:y+.6*k})}inst(grp,blGeo("slab"),rockMat,sl,na_CO,true)});
/* through the opening, on foot, on wheels or in the air */
OW.on("tick",()=>{if(!land||!land.naA||OW.inside)return;const px=P.pos.x,pz=P.pos.z;if(px<850||pz>-350)return;for(let i=0;i<land.naA.length;i++){const A=land.naA[i],dx=px-A.x,dz=pz-A.z;if(Math.abs(dx)+Math.abs(dz)>130){A.s=null;continue}OW.hint("arch","Pass through the five stone arches of the desert, each one pays coins");
 const u=dx*A.c-dz*A.q,v=dx*A.q+dz*A.c,o=A.s;A.s=v;if(o===null||o*v>0||Math.abs(o-v)>40||Math.abs(u)>2.3*na_SC||P.pos.y>A.y+3.6*na_SC)continue;const F=S.ow.flags,g=F.arch=Array.isArray(F.arch)?F.arch:[];if(g.includes(i))continue;g.push(i);
 burst(tv.set(px,P.pos.y+2,pz),0xffd050,26,9,{size:.6,life:1,smoke:0});[523,659,784,1047].forEach((f,k)=>setTimeout(()=>tone(f,.3,"triangle",.12),k*80));OW.pay(500,"stone arch "+g.length+" of "+na_AR.length);if(g.length==na_AR.length){qu_banner("All stone arches","Prize: 5,000 coins");OW.pay(5000,"all arches")}save();return}});
