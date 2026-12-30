# Blender: sculpts stones from noise, keeps the fine shape in the normals, bakes soft shading, writes small meshes.  python rocks.py <kind> <outdir>
import bpy,sys,math,json,base64,struct
from mathutils import Vector as V,noise as N,bvhtree
kind,out=sys.argv[-2],sys.argv[-1]
seed,faces,parts={"boulder":(3,250,None),"stone":(11,96,None),"slab":(23,380,None),"spire":(31,900,None),"arch":(47,1700,None)}[kind]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
off=V((seed*3.7,seed*1.3,seed*7.1))
def dirs(n,s):
    r=[]
    for i in range(n):
        a=i*2.39996+s;z=1-2*(i+.5)/n;q=math.sqrt(1-z*z);r.append((V((math.cos(a)*q,math.sin(a)*q,z)),.72+.26*N.noise(V((i*1.7+s,s,0)))+.1))
    return r
def rough(p,n,a,f):return p+n*(N.fractal(p*f+off,1.0,2.1,6)*a+ (N.ridged_multi_fractal(p*f*.8+off,1.0,2.0,4,1.0,2.0)-1.0)*a*.35)
if kind in("boulder","stone","slab"):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7,radius=1);o=bpy.context.object;P=dirs(17 if kind!="slab" else 13,seed)
    for v in o.data.vertices:
        d=v.co.normalized();r=1.0
        for n,h in P:
            k=d.dot(n)
            if k>.05:r=min(r,h/k) if h/k>r-.12 else h/k      # flat broken faces
        p=d*r;p=rough(p,d,.05,1.9)
        if kind=="slab":p.z=p.z*.5+.05*math.sin(p.z*14+N.noise(p*1.5)*2);p.x*=1.35
        else:p.z*=.82
        v.co=p
else:
    bpy.ops.object.metaball_add(type="BALL");o=bpy.context.object;mb=o.data;mb.elements.clear();mb.resolution=.085;mb.threshold=.35
    def ball(x,y,z,r):e=mb.elements.new();e.co=(x,y,z);e.radius=r
    if kind=="arch":           # 10 wide, about 7 high, one unit is scaled in the game
        for i in range(23):
            a=math.pi*i/22;ball(-math.cos(a)*3.4+N.noise(V((i*.5,3,1)))*.5,N.noise(V((i*.45,9,2)))*.5,math.sin(a)*4.3+.1,1.95+.3*N.noise(V((i*.5,1,5)))-.35*math.sin(a))
        for s in(-1,1):
            for z in(-1.2,-.6,0,.6,1.2,1.8,2.4):ball(s*(3.95-.12*z),.1*s,z,2.35-.13*z)
        ball(3.9,.3,3.9,1.7);ball(-5.4,.4,-.2,1.7);ball(5.3,-.5,0,1.5)
    else:
        for i in range(12):
            z=i*.62-.6;ball(N.noise(V((i*.35,1,0)))*.8,N.noise(V((i*.35,7,0)))*.8,z,2.15-.10*i+.2*N.noise(V((i*.8,4,0))))
        ball(1.3,.4,.2,1.5);ball(-1.1,-.6,.6,1.4)
    bpy.ops.object.convert(target="MESH");o=bpy.context.object
    me=o.data
    for i in range(1 if kind=="arch" else 2):
        m=o.modifiers.new("s","SUBSURF");m.levels=1;m.subdivision_type="SIMPLE";bpy.ops.object.modifier_apply(modifier=m.name)
    me=o.data;nn=[v.normal.copy() for v in me.vertices]
    for v,n in zip(me.vertices,nn):
        p=v.co.copy();layer=math.sin(p.z*5.2+N.noise(p*.5+off)*2.2)+.5*math.sin(p.z*11.7+1+N.noise(p*.7)*2)
        h=V((n.x,n.y,n.z*.25));v.co=rough(p,n,.20,.62)+h*(.075*layer)            # soft and hard layers of sandstone
me=o.data;me.update()
for p in me.polygons:p.use_smooth=True
hi=bvhtree.BVHTree.FromPolygons([v.co for v in me.vertices],[p.vertices for p in me.polygons]);hn=[p.normal.copy() for p in me.polygons]
hv=[v.normal.copy() for v in me.vertices];hp=[tuple(p.vertices) for p in me.polygons]
m=o.modifiers.new("t","TRIANGULATE");bpy.ops.object.modifier_apply(modifier=m.name)
m=o.modifiers.new("d","DECIMATE");m.ratio=faces/len(o.data.polygons);bpy.ops.object.modifier_apply(modifier=m.name)
me=o.data;T=[tuple(p.vertices) for p in me.polygons if len(p.vertices)==3];Vv=[v.co.copy() for v in me.vertices]
D=[]
for i in range(96):
    a=i*2.39996;z=1-(i+.5)/96;q=math.sqrt(1-z*z);D.append(V((math.cos(a)*q,math.sin(a)*q,z)))
nor=[];ao=[]
for p,v in zip(Vv,me.vertices):
    c,n,i,_=hi.find_nearest(p);n=sum((hv[k] for k in hp[i]),V()).normalized();n=(n*.7+v.normal*.3).normalized();nor.append(n);f=n.to_track_quat('Z','Y');hit=0;s=0
    for d in D:
        e=f@d;w=d.z;s+=w
        r=hi.ray_cast(c+n*.02,e,2.2)
        if r[0] is not None:hit+=w*(1-r[3]/2.2*.6)
        elif e.z<-.25:hit+=w*.45          # ground light is darker
    ao.append(max(.12,1-hit/s))
# game axes: y up
Q=[(p.x,p.z,-p.y) for p in Vv];Nq=[(n.x,n.z,-n.y) for n in nor];mx=max(abs(k) for p in Q for k in p)
b=b"".join(struct.pack("<3h",*(round(k/mx*32767) for k in p)) for p in Q)+b"".join(struct.pack("<3bB",*(round(k*127) for k in n),round(a*255)) for n,a in zip(Nq,ao))+b"".join(struct.pack("<3H",*t) for t in T)
json.dump({"v":len(Q),"t":len(T),"s":round(mx,4),"b":base64.b64encode(b).decode()},open(f"{out}/{kind}.json","w"))
# control picture
ca=me.color_attributes.new("c","FLOAT_COLOR","POINT")
for i,a in enumerate(ao):ca.data[i].color=(.8*a,.68*a,.52*a,1)
me.normals_split_custom_set_from_vertices([tuple(n) for n in nor])
m=bpy.data.materials.new("m");m.use_nodes=True;n=m.node_tree;x=n.nodes.new("ShaderNodeVertexColor");x.layer_name="c";n.links.new(x.outputs[0],next(q for q in n.nodes if q.type=="BSDF_PRINCIPLED").inputs[0]);me.materials.clear();me.materials.append(m)
L=bpy.data.lights.new("s","SUN");L.energy=4;lo=bpy.data.objects.new("s",L);lo.rotation_euler=(.8,.5,0);S.collection.objects.link(lo)
w=bpy.data.worlds.new("w");S.world=w;w.color=(.4,.45,.5)
c=bpy.data.cameras.new("c");co=bpy.data.objects.new("c",c);S.collection.objects.link(co);S.camera=co;k=mx*2.6;co.location=(k*.35,-k,k*.45+mx*.3);co.rotation_euler=(V((0,0,mx*.3 if mx>2 else 0))-co.location).to_track_quat('-Z','Y').to_euler()
S.render.engine="CYCLES";S.cycles.samples=12;S.cycles.use_denoising=False;S.render.threads_mode="FIXED";S.render.threads=1;S.render.resolution_x=S.render.resolution_y=360;S.view_settings.view_transform="Standard";S.render.filepath=f"{out}/{kind}.png";bpy.ops.render.render(write_still=True);print(kind,len(Q),len(T),mx)
