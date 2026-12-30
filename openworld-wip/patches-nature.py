# plants and rocks modelled in Blender (sources in blender/, packed in blender/assets.json)
import json,os
A=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'blender','assets.json')))
P=[('const bushGeo=cardGeo([],',"""/* ---- shapes and leaf pictures made in Blender ---- */
const BLG_="""+json.dumps(A["geo"],separators=(',',':'))+""",BLT_="""+json.dumps(A["tex"],separators=(',',':'))+""";
/* a stone: positions 16 bit, normals and baked shade 8 bit */
function blGeo(k,s=1){const[v,t,m,b]=BLG_[k],q=atob(b),u=new Uint8Array(q.length);for(let i=0;i<u.length;i++)u[i]=q.charCodeAt(i);const d=new DataView(u.buffer),p=new Float32Array(v*3),n=new Float32Array(v*3),c=new Float32Array(v*3),ix=[];for(let i=0;i<v*3;i++)p[i]=d.getInt16(i*2,true)/32767*m*s;for(let i=0;i<v;i++)for(let j=0;j<3;j++){n[i*3+j]=d.getInt8(v*6+i*4+j)/127;c[i*3+j]=.25+.8*d.getUint8(v*6+i*4+3)/255}for(let i=0;i<t*3;i++)ix.push(d.getUint16(v*10+i*2,true));
 const g=new THREE.BufferGeometry();for(const[a,k_,z]of[["position",p,3],["normal",n,3],["color",c,3],["uv",new Float32Array(v*2),2]])g.setAttribute(a,new THREE.BufferAttribute(k_,z));g.setIndex(ix);return g}
/* the painted leaves are swapped for the rendered ones as soon as the pictures are decoded */
function blTex(k,list,bleed,rgb){const im=new Image();im.onload=()=>{const w=im.width,h=im.height,c=document.createElement("canvas");c.width=w;c.height=h;const g=c.getContext("2d");g.drawImage(im,0,0);const s=g.getImageData(0,0,w,h).data,d=new Uint8Array(w*h*4);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=((h-1-y)*w+x)*4,o=(y*w+x)*4,a=s[i+3];for(let c=0;c<3;c++)d[o+c]=a>24?s[i+(rgb?c:1)]:bleed;d[o+3]=a}for(const t of list){t.image={data:d,width:w,height:h};t.needsUpdate=true}blTex.n=(blTex.n||0)+1};im.src="data:image/webp;base64,"+BLT_[k]}
blTex("leaf",[LEAFT.leaf],150);blTex("pine",[LEAFT.pine],120);blTex("palm",[LEAFT.palm],150);blTex("grass",[LEAFT.grass],140);
const bushGeo=cardGeo([],"""),
('grassGeo=cardGeo([],crossCards(2,1.05,.95,.62))','grassGeo=cardGeo([],crossCards(3,1.05,.95,.66))'),
('const rockGeo=mg([[(()=>{const g=blob(2,1,5,.8);g.computeVertexNormals();return g})(),0xffffff,0,(x,y)=>lerp(.55,1,clamp(y+1,0,1))]]);','const rockGeo=blGeo("boulder",2.05);'),
('gr*vec3(1.35,1.12,.62)','gr*vec3(1.12,1.05,.74)'),
('float sh=1.-smoothstep(1.8,5.2,y+(n2.r-.5)*3.)','float sh=1.-smoothstep(mix(1.8,1.3,u_land),mix(5.2,3.6,u_land),y+(n2.r-.5)*mix(3.,1.6,u_land))'),
('fr<.25?vec3(.52,.42,.14)','fr<.25?vec3(.33,.31,.13)'),
('gr*(.38+1.18*bl)','gr*(.30+1.02*bl)'),
('smoothstep(.66,.76,g4.r*.6+g5.b*.45)*.7','smoothstep(.62,.88,g4.r*.6+g5.b*.45)*.5'),
('0x58853a,0x86a04c,0x827c74,0xf4f7fa],sl:225','0x527c37,0x718f42,0x827c74,0xf4f7fa],sl:225'),
('pine:[0x2b4d30,0x365c38,0x24432b],palm:[0x3f7f30','pine:[0x426f45,0x4e7d4e,0x38613f],palm:[0x3f7f30'),
('im.setColorAt(i,c.copy(C([0x7a9a44,0x5f8a38,0x92a552][i%3])))','im.setColorAt(i,c.copy(C([0x6f8f42,0x587f37,0x879a4e][i%3])))'),
('let k=.55+hash(i,9)*.6;if(y<5.4','let k=.44+hash(i,9)*.5;if(y<5.4'),
('wl=gg*step(.45,r)*(bl>.5?.5:1.);','wl=gg*step(mix(.45,.6,cur),r)*(bl>.5?.5:1.)*(.38+.5*h2(id+7.));'),
('x=>.545+x*.05,x=>.665+x*.045,s,.014,16,8)','x=>.530+x*.05,x=>.682+x*.045,s,.014,16,8)'),
('lo=vec2(.15,.24),hi=vec2(.85,.88);','lo=vec2(.15,.24),hi=vec2(.85,.88);/* blue towers are glass from floor to floor */float cur=step(vColor.r*1.15,vColor.b);lo=mix(lo,vec2(.025,.085),cur);hi=mix(hi,vec2(.975,.985),cur);'),
('vec3 far_=vec3(.045,.07,.10)*(1.+r);','vec3 far_=vec3(.045,.07,.10)*(1.+r);{vec3 rv=reflect(dv,vWM);float fr0=mix(.20,.46,cur)+.54*pow(1.-dn,3.);vec3 skc=mix(vec3(.62,.72,.80),vec3(.13,.29,.52),smoothstep(-.02,.55,rv.y));skc=mix(skc,vec3(.85,.88,.9),smoothstep(.5,.72,texture2D(u_n,rv.xz/(abs(rv.y)+.35)*.09+id*.0015).g)*.55*step(0.,rv.y));skc*=rv.y<0.?.35:1.;far_+=skc*fr0*(.45+.65*cur)*(1.-u_night*.93)*(1.-u_cdark*.6);rm+=skc*fr0*(.28+.72*cur)*(1.-u_night*.93)*(1.-u_cdark*.6);}'),
('const HR={m:{},t:0,on:[]};','blTex("leaf",[LEAF2],150);const HR={m:{},t:0,on:[]};'),
]
