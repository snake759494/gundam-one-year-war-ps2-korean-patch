"""스크린샷: ss.py "키들 >이름 키들 >이름"  → work/ss/이름.png (원본 해상도), 모아보기 work/sh/_c.png"""
import sys;sys.path.insert(0,'tools')
import emu
from PIL import Image
I=[]
for k in sys.argv[1].split():
    if k[0]=='>': m=emu.snap('work/ss/_t.png'); m.save(f'work/ss/{k[1:]}.png'); I.append(m.resize((640,480)))
    else: emu.keys(k,gap=0.35)
print(m.size); W=Image.new('RGB',(1920,480*-(-len(I)//3)))
for i,x in enumerate(I): W.paste(x,(i%3*640,i//3*480))
W.save('work/sh/_c.png')
