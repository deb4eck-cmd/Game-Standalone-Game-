# world helper: ground shader with close-up detail and puddles, free zones, park trees, day length, shadows on foot
P=[
('wetMat=t=>hook(new THREE.MeshStandardMaterial({map:t,roughness:.86,polygonOffset:true,polygonOffsetFactor:-2}),sh=>{sh.fragmentShader="uniform float u_wet,u_snowc;\\n"+sh.fragmentShader.replace("#include <map_fragment>","#include <map_fragment>\\ndiffuseColor.rgb*=1.-u_wet*.45;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.75,.8,.86),u_snowc*.5);").replace("#include <roughnessmap_fragment>","float roughnessFactor=mix(roughness,.16,u_wet*.85);")});',
'''wetMat=t=>hook(new THREE.MeshStandardMaterial({map:t,roughness:.86,envMapIntensity:.62,polygonOffset:true,polygonOffsetFactor:-2}),sh=>{sh.vertexShader="varying vec3 vWQ;\\n"+sh.vertexShader.replace("#include <begin_vertex>","#include <begin_vertex>\\nvWQ=(modelMatrix*vec4(position,1.)).xyz;");
 sh.fragmentShader="uniform float u_wet,u_snowc,u_t;uniform sampler2D u_n;varying vec3 vWQ;float rgR;vec2 rpl;\\nfloat h5(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}\\n"+sh.fragmentShader.replace("#include <map_fragment>",`#include <map_fragment>
 float ds=distance(cameraPosition,vWQ),nr=1.-smoothstep(14.,75.,ds),px=length(fwidth(vWQ.xz));vec4 a=texture2D(u_n,vWQ.xz*.043),b=texture2D(u_n,vWQ.xz*.29),c2=texture2D(u_n,vWQ.xz*mat2(.8,.6,-.6,.8)*1.9),d2=texture2D(u_n,vWQ.xz*mat2(.28,.96,-.96,.28)*5.3);
 vec3 c=diffuseColor.rgb;c*=.84+.22*a.g+.14*(b.r-.4);
 /* stones in the tar, only where a pixel can show them */float gn=(h5(floor(vWQ.xz*46.))-.5)*(1.-smoothstep(.008,.03,px))*.42+(h5(floor(vWQ.xz*17.+.5))-.5)*(1.-smoothstep(.02,.08,px))*.16;c*=1.+gn+(d2.g-.5)*.35*nr+(c2.g-.5)*.22*nr;
 float ck=smoothstep(.013,.0,abs(texture2D(u_n,vWQ.xz*.027+3.).b-.5)-.002)*step(.5,a.r);c*=1.-ck*.5*nr;
 if(vUv.x==0.||vUv.x==1.){vec3 gv=vec3(.21,.185,.145)*(.55+.5*c2.g+.5*h5(floor(vWQ.xz*13.))*nr);c=gv;}
 c*=1.-u_wet*.42;c=mix(c,vec3(.75,.8,.86),u_snowc*.5*smoothstep(.2,.6,b.r+.3));diffuseColor.rgb=c;
 /* water stands in the hollows */float pd=smoothstep(.555,.60,a.b*.8+b.b*.2)*smoothstep(.35,.9,u_wet);diffuseColor.rgb*=1.-pd*.5;rgR=mix(mix(.88-.1*nr*c2.g,.34,u_wet*.8),.035,pd);rpl=vec2(0.);
 if(pd>.1&&ds<45.){vec2 rq=vWQ.xz*1.7,ri=floor(rq),rf=fract(rq)-.5;float rr=h5(ri),ph=fract(u_t*1.4+rr),l=length(rf);rpl=normalize(rf+1e-3)*sin((l-ph*.5)*42.)*smoothstep(.11,.0,abs(l-ph*.5))*(1.-ph)*pd*.16;}`).replace("#include <roughnessmap_fragment>","float roughnessFactor=rgR;").replace("#include <normal_fragment_maps>","normal=normalize((viewMatrix*vec4(normalize(vec3((c2.r-.5)*.34*nr*(1.-pd)+rpl.x,1.,(c2.b-.5)*.34*nr*(1.-pd)+rpl.y)),0.)).xyz);")});'''),
('wetMat(cityTex())','wetMat(wd_cityTex())'),
('const noBuild=(x,z)=>inCity(x,z)||','const noBuild=(x,z)=>inCity(x,z)||wd_zone(x,z)||'),
('if(Math.hypot(x-X,z-Z)<11)continue;parkT.push(','if(wd_pathAt(k,x-X,z-Z,1.6))continue;parkT.push('),
('for(const[x,z,s]of park)add("leaf",x,z,Y0,s,x);','for(const[x,z,s,k="leaf",y=Y0]of park.concat(L.wdT||[]))add(k,x,z,y,s,x);'),
('24/300:24/2400)','24/300:U.land.value>.5?24/1440:24/2400)'),
('if(S.wx=="auto"&&wxT>45)','if(S.wx=="auto"&&wxT>(U.land.value>.5?140:45))'),
('clamp(u.len*1.6+26,34,190),c=sun.shadow.camera','D.kind=="foot"?62:clamp(u.len*1.6+26,34,190),c=sun.shadow.camera'),
('fill.intensity=.45+dusk*.75+U.flash.value;','fill.intensity=.45+dusk*.75+U.flash.value;if(U.land.value>.5)wd_light(day);'),
]
