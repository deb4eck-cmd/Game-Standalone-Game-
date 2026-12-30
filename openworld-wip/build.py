#!/usr/bin/env python3
"""build.py out.html [module.js ...]   core is always included; without modules: all [1-9]*.js here. patches-*.py (P=[(old,new)]) are applied for every module given (NN-name.js -> patches-NN-name.py)"""
import sys,os,glob,runpy,subprocess
here=os.path.dirname(os.path.abspath(__file__));out=sys.argv[1]
mods=sys.argv[2:] or sorted(glob.glob(here+'/[1-9]*.js'))
s=open(here+'/base.html',encoding='utf-8',newline='').read()
def ap(f):
    global s
    for a,b in runpy.run_path(f)['P']:
        n=s.count(a)
        if n!=1: sys.exit(f'{os.path.basename(f)}: found {n} times: {a[:110]!r}')
        s=s.replace(a,b)
ap(here+'/patches.py');ap(here+'/patches-online.py');ap(here+'/patches-planes.py');ap(here+'/patches-weapons.py');ap(here+'/patches-nature.py')
code=open(here+'/00-core.js',encoding='utf-8').read()
for m in mods:
    m=os.path.abspath(m);p=os.path.join(os.path.dirname(m),'patches-'+os.path.basename(m)[:-3]+'.py')
    if os.path.exists(p): ap(p)
    code+='\n'+open(m,encoding='utf-8').read()
k='/* ===================== MODULE 12-loop.js ===================== */';assert s.count(k)==1
s=s.replace(k,code.rstrip()+'\n\n'+k)
open(out,'w',encoding='utf-8',newline='').write(s)
i=s.index('"use strict";\n/* ================= core');j=s.rindex('</script>');js=out+'.js'
open(js,'w',encoding='utf-8').write(s[i:j].replace('"use strict";','"use strict";const OPEN_WORLD=true,SAVE_KEY="x",LOGO="",THUMBS=[];',1))
r=subprocess.run(['node','--check',js],capture_output=True,text=True)
if r.returncode: print(r.stderr[:1500]);sys.exit(1)
print('ok',len(s))
