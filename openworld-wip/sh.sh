(timeout 100 node vh.js pistol,smg & timeout 100 node vh.js shotgun,rifle & timeout 100 node vh.js launcher,paint & wait)
python3 - <<'P'
from PIL import Image
o=Image.new('RGB',(1680,1890))
for i,w in enumerate(['pistol','smg','shotgun','rifle','launcher','paint']):
    for j,k in enumerate(['1s','1b','0s','0b']): o.paste(Image.open(f'out/h_{w}{k}.png').resize((315,315)),(j*315+0,i*315))
o.crop((0,0,1260,1890)).save('out/hold.png')
P
