# packs the Blender output into blender/assets.json for build.py:  python3 pack.py <outdir>
import json,sys,io,base64,os
from PIL import Image,ImageStat
d=sys.argv[1];A={"tex":{},"geo":{}}
for k,(w,h,mean) in {"leaf":(512,512,170),"pine":(512,512,146),"palm":(512,512,165),"grass":(512,256,160)}.items():
    im=Image.open(f"{d}/{k}.png").convert("RGBA");r,g,b,a=im.split();m=ImageStat.Stat(g,a.point(lambda v:255 if v>200 else 0)).mean[0];g=g.point(lambda v:max(0,min(255,int((v-m)*1.15+mean))))
    bg=Image.new("L",im.size,int(mean));bg.paste(g,(0,0),a.point(lambda v:255 if v>30 else 0));a=a.point(lambda v:int(255*(v/255)**.7))
    o=Image.merge("RGBA",(bg,bg,bg,a)).resize((w,h),Image.LANCZOS);f=io.BytesIO();o.save(f,"WEBP",quality=72,alpha_quality=80,method=6);A["tex"][k]=base64.b64encode(f.getvalue()).decode();print(k,round(m),len(f.getvalue()))
im=Image.open(f"{d}/flower.png").convert("RGBA").resize((256,256),Image.LANCZOS);px=im.load()
for y in range(256):
    for x in range(256):
        r,g,b,a=px[x,y];px[x,y]=(int(g*.62),int(g*.86),int(g*.45),a) if g<118 else (min(255,int(g*1.12)),)*3+(a,) if g>168 else (min(255,int(g*1.45)),min(255,int(g*1.15)),int(g*.4),a)
f=io.BytesIO();im.save(f,"WEBP",quality=80,method=6);A["tex"]["flower"]=base64.b64encode(f.getvalue()).decode()
for k in["boulder","stone","slab","spire","arch","castle"]:
    j=json.load(open(f"{d}/{k}.json"));A["geo"][k]=[j["v"],j["t"],j["s"],j["b"]];print(k,len(j["b"]))
json.dump(A,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets.json"),"w"))
