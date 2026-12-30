# Blender: models plant sprays in 3D and renders them as grey cut-outs.  python plants.py <kind> <outdir>
import bpy,sys,math,random
from mathutils import Vector as V,Matrix
kind,out=sys.argv[-2],sys.argv[-1]
random.seed(7);R=random.random
def u(a,b):return a+(b-a)*R()
bpy.ops.wm.read_factory_settings(use_empty=True)
vs,fs,cs=[],[],[]
def quadstrip(rows,cols):          # rows: list of lists of points, cols the same with grey values
    o=len(vs);n=len(rows[0])
    for r,c in zip(rows,cols):vs.extend(r);cs.extend(c)
    for i in range(len(rows)-1):
        for j in range(n-1):a=o+i*n+j;fs.append((a,a+1,a+n+1,a+n))
def leaf(p,d,l,w,g,up=V((0,0,1))):
    d=d.normalized();s=d.cross(up).normalized();n=s.cross(d);b=u(.05,.35);tw=u(-.5,.5);rows=[];cols=[]
    for i in range(9):
        t=i/8;ww=w*math.sin(math.pi*min(1,t**.75))**.85*(1-.25*t)+l*.004
        c=p+d*l*t-n*l*b*t*t;ss=(s*math.cos(tw*t)+n*math.sin(tw*t))
        rows.append([c-ss*ww+n*ww*.38,c-ss*ww*.5+n*ww*.16,c,c+ss*ww*.5+n*ww*.16,c+ss*ww+n*ww*.38])
        q=g*(1.1 if i%2 else .93);cols.append([q*.96,q,g*1.35,q,q*.96])
    quadstrip(rows,cols)
def stick(pts,r0,r1,g):
    rows=[];n=len(pts)
    for i,p in enumerate(pts):
        d=(pts[min(n-1,i+1)]-pts[max(0,i-1)]).normalized();a=d.cross(V((0,0,1)));a=a.normalized() if a.length>1e-4 else V((1,0,0));b=d.cross(a);r=r0+(r1-r0)*i/(n-1)
        rows.append([p+(a*math.cos(k/6*math.tau)+b*math.sin(k/6*math.tau))*r for k in range(7)])
    quadstrip(rows,[[g]*7 for _ in rows])
W,H,ox,oy=1024,1024,2.0,2.0
if kind=="leaf":
    for b in range(17):
        a=b/17*math.tau+u(-.2,.2);L=u(.5,.86);z=u(-.25,.3);bend=u(-.5,.5);pts=[]
        for i in range(8):
            t=i/7;pts.append(V((math.cos(a+bend*t)*L*t,math.sin(a+bend*t)*L*t,z*t+.12*math.sin(t*3))))
        stick(pts,.011,.004,.16)
        for i in range(24):
            t=.16+.84*i/23;k=min(6,int(t*7));p=pts[k].lerp(pts[k+1],t*7-k);d=(pts[k+1]-pts[k]).normalized();sd=1 if i%2 else -1
            q=d.copy();q.rotate(Matrix.Rotation(sd*u(.6,1.35)*(1-.5*t),3,'Z'));q.z+=u(-.5,.45);l=u(.12,.2)*(1.1-.3*t);leaf(p,q,l,l*u(.24,.32),u(.3,.62))
if kind=="pine":
    def twig(p,a,L,z,main):
        d=V((math.cos(a),math.sin(a),z)).normalized();n=8;pts=[p+d*L*i/n+V((0,0,-.10*L*(i/n)**2)) for i in range(n+1)];stick(pts,.017 if main else .008,.004,.17)
        m=int(L*(330 if main else 420))
        for i in range(m):
            t=i/m;k=min(n-1,int(t*n));q=pts[k].lerp(pts[k+1],t*n-k);ro=u(0,math.tau);sp=u(.55,1.0)*(1-.35*t);s=d.cross(V((0,0,1))).normalized();nn=s.cross(d);e=(d*math.cos(sp)+(s*math.cos(ro)+nn*math.sin(ro))*math.sin(sp));l=u(.075,.115)*(1-.3*t);w=s*math.sin(ro)*-.0042+nn*math.cos(ro)*.0042+V((e.y,-e.x,0))*.0032;g=u(.3,.62)
            o=len(vs);vs.extend([q-w,q+w,q+e*l+w*.35,q+e*l-w*.35]);cs.extend([g*.7,g*.7,g*1.25,g*1.25]);fs.append((o,o+1,o+2,o+3))
    twig(V((-.97,0,0)),0,1.86,.02,True)
    for i in range(15):
        f=.05+i*.061;L=(1-f)*.80+.10
        for s in(1,-1):twig(V((-.97+f*1.86,0,0)),s*u(.72,.92),L*u(.85,1.08),u(-.12,.16),False)
if kind=="grass":
    W,H,ox,oy=1024,512,2.2,1.1
    for i in range(230):
        x=u(-1,1);x=x*(.75+.25*abs(x));h=u(.42,1.0)*(1.0-.35*abs(x)**3);b=u(-.34,.34);w=u(.0085,.016);z=u(-.3,.3);y0=-.55+.26*R()**1.6+.12*abs(x)**4;g=u(.24,.62)*(1.1 if z>0 else .85);rows=[];cols=[]
        for k in range(10):
            t=k/9;c=V((x+b*t*t,y0+(h-y0-.55)*t-abs(b)*.35*t**3,z+.12*t*t));ww=w*(1-t**2.4)*min(1,.2+t*3.2)+.0012;rows.append([c+V((-ww,0,ww*.8)),c,c+V((ww,0,ww*.8))]);q=g*(.45+.75*t);cols.append([q,q*1.22,q*.92])
        quadstrip(rows,cols)
    for i in range(15):
        x=u(-.85,.85);h=u(.86,1.04);b=u(-.14,.14);z=u(0,.3);P=[V((x+b*(k/9)**2,-.55+h*k/9,z)) for k in range(10)];stick(P,.005,.003,.5)
        for k in range(22):
            t=.72+.28*k/22;j=min(8,int(t*9));p=P[j].lerp(P[j+1],t*9-j);leaf(p,V(((1 if k%2 else -1)*.45,1,u(-.3,.5))),.055,.009,u(.6,.8))
if kind=="flower":
    W,H=512,512
    for i in range(26):leaf(V((u(-.45,.45),-1,u(-.3,0))),V((u(-.6,.6),1,u(-.2,.3))),u(.35,.75),u(.02,.035),.20)
    for i in range(17):
        x=u(-.82,.82);h=u(.75,1.75);p0=V((x*.45,-1,0));T=V((x,-1+h,u(0,.4)));P=[p0.lerp(T,k/8)+V((-.10*math.sin(k/8*3.1)*(1 if x>0 else -1),0,0)) for k in range(9)];stick(P,.012,.008,.20)
        leaf(P[3],V((u(-1,1),.8,.2)),.24,.03,.22);ax=V((u(-.45,.45),u(-.1,.6),1)).normalized();n=9;r=u(.105,.15);s=ax.cross(V((0,1,0))).normalized();t=s.cross(ax)
        for k in range(n):a=k/n*math.tau+x;leaf(T,s*math.cos(a)+t*math.sin(a)+ax*u(.12,.3),r,r*.27,u(.72,.9),ax)
        for k in range(26):
            a=k*2.4;q=math.sqrt(k/26)*r*.3;leaf(T+ax*(.03-q*.3)+(s*math.cos(a)+t*math.sin(a))*q,ax+s*u(-.4,.4),.022,.008,.5)
if kind=="palm":
    pts=[V((-1+1.96*i/14,.0,.10*math.sin(i/14*3))) for i in range(15)];stick(pts,.022,.005,.42)
    for i in range(78):
        f=i/78
        for s in(1,-1):
            p=V((-.97+f*1.93,0,.10*math.sin(f*3)));L=(math.sin(f*2.7+.35)*.9+.1)*.92*u(.88,1.05);d=V((.62,s*1.0,u(-.22,.1)))
            leaf(p,d,L/d.length*1.12,.021*(1.15-.4*f),u(.3,.58))
me=bpy.data.meshes.new("m");me.from_pydata([tuple(v) for v in vs],[],fs)
ca=me.color_attributes.new("c","FLOAT_COLOR","POINT")
for i,c in enumerate(cs):ca.data[i].color=(c,c,c,1)
for p in me.polygons:p.use_smooth=True
ob=bpy.data.objects.new("m",me);S=bpy.context.scene;S.collection.objects.link(ob)
m=bpy.data.materials.new("m");m.use_nodes=True;n=m.node_tree;n.nodes.clear();o_=n.nodes.new("ShaderNodeOutputMaterial");a=n.nodes.new("ShaderNodeVertexColor");a.layer_name="c";d=n.nodes.new("ShaderNodeBsdfDiffuse");t=n.nodes.new("ShaderNodeBsdfTranslucent");x=n.nodes.new("ShaderNodeMixShader");x.inputs[0].default_value=.3
for q in(d,t):n.links.new(a.outputs[0],q.inputs[0])
n.links.new(d.outputs[0],x.inputs[1]);n.links.new(t.outputs[0],x.inputs[2]);n.links.new(x.outputs[0],o_.inputs[0]);me.materials.append(m)
w=bpy.data.worlds.new("w");S.world=w;w.use_nodes=True;bg=next(q for q in w.node_tree.nodes if q.type=="BACKGROUND");bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=.75
L=bpy.data.lights.new("s","SUN");L.energy=2.2;L.angle=.25;lo=bpy.data.objects.new("s",L);lo.rotation_euler=(-.55,.35,0);S.collection.objects.link(lo)
c=bpy.data.cameras.new("c");c.type="ORTHO";c.ortho_scale=ox;co=bpy.data.objects.new("c",c);co.location=(0,0,5);S.collection.objects.link(co);S.camera=co
S.render.engine="CYCLES";S.cycles.device="CPU";S.cycles.samples=40;S.cycles.use_denoising=False;S.render.threads_mode="FIXED";S.render.threads=1;S.render.film_transparent=True;S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform="Standard";S.render.image_settings.file_format="PNG";S.render.image_settings.color_mode="RGBA";S.render.filepath=f"{out}/{kind}.png"
bpy.ops.render.render(write_still=True);print(kind,len(fs))
