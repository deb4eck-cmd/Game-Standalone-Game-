import sys
from PIL import Image
out,cols,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);n=sys.argv[5:];o=Image.new('RGB',(cols*w,-(-len(n)//cols)*h))
for i,k in enumerate(n):o.paste(Image.open(k).convert('RGB').resize((w,h)),((i%cols)*w,(i//cols)*h))
o.save(out)
