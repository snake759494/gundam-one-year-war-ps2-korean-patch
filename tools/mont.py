import sys
from PIL import Image
F=sys.argv[3:]; c=int(sys.argv[2]); I=[Image.open(f) for f in F]; w,h=I[0].size
S=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for i,x in enumerate(I): S.paste(x,(i%c*w,i//c*h))
S.save(sys.argv[1])
