# Blender: ruined castle. Walls are rows of stone columns with openings and broken tops; shade is baked from the real shape.  python castle.py <outdir>
import bpy,sys,math,json,base64,struct
from mathutils import Vector as V,noise as N,bvhtree
out=sys.argv[-1];F=[];DN=5.0                      # faces: four points; y is up as in the game
def q(a,b,c,d):F.append((V(a),V(b),V(c),V(d)))
def strip(P,th,iv):
    """P: ground points of the outer line, th: wall thickness to the inside, iv(i): list of (bottom, top) of column i"""
    n=len(P)-1;cl=(V(P[0])-V(P[-1])).length<1e-4;nr=[]
    for i in range(n+1):
        a=V(P[(i-1)%n] if cl else P[max(0,i-1)]);b=V(P[(i+1)%n] if cl else P[min(n,i+1)]);d=(b-a).normalized();nr.append(V((-d.y,d.x)))
    O=[V(p) for p in P];I=[o+k*th for o,k in zip(O,nr)];L=[iv(i) for i in range(n)]
    f=lambda p,y:(p.x,y,p.y)
    def side(p,r,a,b,fl):
        for lo,hi in a:                               # the part of a that the neighbour b does not cover
            cut=[(lo,hi)]
            for l2,h2 in b:
                m=[]
                for l,h in cut:
                    if l2>l:m.append((l,min(h,l2)))
                    if h2<h:m.append((max(l,h2),h))
                cut=[c for c in m if c[1]-c[0]>.01]
            for l,h in cut:
                (q(f(p,l),f(r,l),f(r,h),f(p,h)) if fl else q(f(r,l),f(p,l),f(p,h),f(r,h)))
    for i in range(n):
        o0,o1,i0,i1=O[i],O[i+1],I[i],I[i+1]
        for lo,hi in L[i]:
            ys=[lo]+[y for y in(0,2.4,7.5) if lo+.5<y<hi-.5]+[hi]
            for a,b in zip(ys,ys[1:]):q(f(o1,a),f(o0,a),f(o0,b),f(o1,b));q(f(i0,a),f(i1,a),f(i1,b),f(i0,b))
            q(f(o1,hi),f(o0,hi),f(i0,hi),f(i1,hi))
            if lo>-DN+.1:q(f(o0,lo),f(o1,lo),f(i1,lo),f(i0,lo))
        side(o0,i0,L[i],L[(i-1)%n] if cl or i else [],True);side(o1,i1,L[i],L[(i+1)%n] if cl or i<n-1 else [],False)
def ruin(x,z,h,k):                                   # broken away here and there, in steps of one stone
    v=N.fractal(V((x*.11+3,z*.11,k)),1,2,3);return h-max(0,v-.02)*h*1.15*(1 if k else 0)
st=lambda v,s=.42:round(v/s)*s
def line(a,b,s=1.2):
    a,b=V(a),V(b);n=max(1,round((b-a).length/s));return[tuple(a.lerp(b,i/n)) for i in range(n+1)]
R=21.0
# curtain walls (outer line runs so that the inside is to the left)
gate=lambda x:(2.9+math.sqrt(max(0,1-(x/2.35)**2))*2.2) if abs(x)<2.35 else None
def wall(a,b,h,k,g=False):
    P=line(a,b)
    def iv(i):
        x=(P[i][0]+P[i+1][0])/2;z=(P[i][1]+P[i+1][1])/2;t=ruin(x,z,h,k)+(1.0 if i%3<2 else 0);t=max(1.2,st(t))
        if g and gate(x):return[(st(gate(x),.2),h+1.2)]
        if g and abs(x)<5:t=h+1.2
        if i%7==4 and t>5:return[(-DN,2.2),(3.7,t)]     # arrow slit
        return[(-DN,t)]
    strip(P,1.7,iv)
wall((R,-R),(-R,-R),6.4,1);wall((-R,-R),(-R,R),6.6,2);wall((-R,R),(R,R),6.4,3,True);wall((R,R),(R,-R),6.2,4)
def tower(x,z,r,h,k,n=18):
    P=[(x+math.cos(-i/n*math.tau)*r,z+math.sin(-i/n*math.tau)*r) for i in range(n)];P.append(P[0])
    def iv(i):
        a=i/n*math.tau;t=ruin(x+math.cos(a)*9,z+math.sin(a)*9,h,k)+(1.1 if i%4<2 else 0);t=max(3,st(t))
        return[(-DN,3.6),(5.3,t)] if i%7==2 and t>7 else[(-DN,t)]
    strip(P,1.3,iv)
    P2=[(x+math.cos(-i/n*math.tau)*(r+.35),z+math.sin(-i/n*math.tau)*(r+.35)) for i in range(n)];P2.append(P2[0]);strip(P2,.4,lambda i:[(-DN,.8+.3*(i%2))])
    q(*[(x+a*r*.8,h*.45,z+b*r*.8) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))])
for x,z,r,h,k in((-R,-R,4.4,12.5,5),(R,-R,4.2,10.5,0),(-R,R,4.2,11,7),(R,R,4.6,14,8)):tower(x,z,r,h,k)
# gate house
for s in(-1,1):tower(s*5.2,R+.4,2.5,9.6,0 if s>0 else 9,12)
# keep: square tower with arched windows
K=5.4;kx,kz=6.0,-8.5
def kw(a,b,k,door=False):
    P=line(a,b,.9);n=len(P)-1
    def iv(i):
        c=(i+.5)/n-.5;w=c*2*K;t=20.5+(1.2 if i%3<2 else 0)-max(0,N.noise(V((P[i][0]*.2,P[i][1]*.2,2)))*9+ (5.5 if k==2 and c>.1 else 0));t=st(t);r=[(-DN,t)]
        for y,hw,xo in((6.6,.95,-2.3),(6.6,.95,2.3),(12.2,.95,-2.3),(12.2,.95,2.3)):
            if abs(w-xo)<hw:r=[(l,h) for a_,b_ in r for l,h in((a_,min(b_,y)),(max(a_,y+2.4+(.5 if abs(w-xo)<.5 else 0)),b_)) if h>l]
        if door and abs(w)<1.4:r=[(2.9 if abs(w)<.8 else 2.5,r[0][1])]+r[1:]
        return r
    strip(P,1.4,iv)
c=[(kx+K,kz-K),(kx-K,kz-K),(kx-K,kz+K),(kx+K,kz+K)]
for i in range(4):kw(c[i],c[(i+1)%4],i,i==2)
for y in(5.6,11.2):q(*[(kx+a*(K-1.2),y,kz+b*(K-1.2)) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))])
for i in range(4):                                    # corner buttresses
    x,z=c[i];strip([(x+a*.8,z+b*.8) for a,b in((1,-1),(-1,-1),(-1,1),(1,1),(1,-1))],.5,lambda j:[(-DN,14.4 if i!=3 else 9)]);q(*[(x+a*.8,14.4 if i!=3 else 9,z+b*.8) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))])
# small hall without a roof
P=line((-17.5,-16),(-17.5,-3))+line((-17.5,-3),(-9,-3))[1:]+line((-9,-3),(-9,-16))[1:]+line((-9,-16),(-17.5,-16))[1:]
def hall(i):
    x=(P[i][0]+P[i+1][0])/2;z=(P[i][1]+P[i+1][1])/2;t=st(max(.8,4.6-3.4*max(0,N.noise(V((x*.23,z*.23,5)))+.25)+(2.6-abs(x+13.2)*.62 if z>-3.2 or z<-15.8 else 0)))
    if z>-3.2 and abs(x+13.2)<1.1:return[(2.5,max(t,3.4))]
    return[(-DN,.9),(2.6,t)] if t>3.4 and i%4==1 and abs(x+13.2)>3 else[(-DN,t)]
strip(P,.8,hall)
# bake
vs=[tuple(p) for f in F for p in f];tr=bvhtree.BVHTree.FromPolygons(vs+[(-60,0,-60),(60,0,-60),(60,0,60),(-60,0,60)],[tuple(range(i*4,i*4+4)) for i in range(len(F)+1)]);D=[]
for i in range(40):
    a=i*2.39996;z=1-(i+.5)/40;s=math.sqrt(1-z*z);D.append(V((math.cos(a)*s,math.sin(a)*s,z)))
memo={};P_=[];Nn=[];A=[]
for f in F:
    n=(f[1]-f[0]).cross(f[2]-f[0]).normalized();m=(f[0]+f[1]+f[2]+f[3])/4;fr=n.to_track_quat('Z','Y')
    for p in f:
        key=tuple(round(c,2) for c in p)+tuple(round(c,1) for c in n)
        if key not in memo:
            s=h=0;o=p+(m-p)*.12+n*.05
            if o.y<.05:o.y=.05
            for d in D:
                s+=d.z;r=tr.ray_cast(o,fr@d,9)
                if r[0] is not None:h+=d.z*(1-r[3]/9*.7)
            memo[key]=max(.1,1-h/s)*(.9+.1*min(1,max(0,p.y)/3))
        P_.append(p);Nn.append(n);A.append(memo[key])
mx=max(abs(c) for p in P_ for c in p);T=[(i*4+a,i*4+b,i*4+c) for i in range(len(F)) for a,b,c in((0,1,2),(0,2,3))]
b=b"".join(struct.pack("<3h",*(round(k/mx*32767) for k in p)) for p in P_)+b"".join(struct.pack("<3bB",*(round(k*127) for k in n),round(a*255)) for n,a in zip(Nn,A))+b"".join(struct.pack("<3H",*t) for t in T)
json.dump({"v":len(P_),"t":len(T),"s":round(mx,4),"b":base64.b64encode(b).decode()},open(f"{out}/castle.json","w"));print("castle",len(P_),len(T),mx)
