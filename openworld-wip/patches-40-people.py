# people and traffic: the old pawns are replaced as a whole, drivers also see walkers and stops
import re,os
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'base.html'),encoding='utf-8',newline='').read()
_a=_s.index('/* people on the pavements */const pn=');_b=_s.index('scene.add(pm)}\nlet linP=',_a)+len('scene.add(pm)')
_c=_s.index(' const F=TRAF.folk;if(F&&(Math.abs(P.pos.x)<1000');_d=_s.index('F.m.instanceMatrix.needsUpdate=true}}',_c)+len('F.m.instanceMatrix.needsUpdate=true}')
P=[
(_s[_a:_b],'/* people on the pavements */pp_start(job)'),
(_s[_c:_d],' pp_tick(dt)'),
('if(TRAF.folk){scene.remove(TRAF.folk.m);TRAF.folk.m.dispose()}','pp_stop();'),
('for(const b of TRAF.obs)see(b.x,b.z,b.r,0,false);','for(const b of TRAF.obs)see(b.x,b.z,b.r,0,false);if(o.far<340)for(const b of PP.road)see(b.x,b.z,.55,0,true);if(o.bs&&!o.c&&o.bs.e===e)lead(o.bs.d-o.d+2.2,0);'),
('if(rem<o.v*o.v/5.6+16){if(!o.n)','if(rem<o.v*o.v/5.6+16&&!(o.bs&&o.bs.e===e)){if(!o.n)'),
]
