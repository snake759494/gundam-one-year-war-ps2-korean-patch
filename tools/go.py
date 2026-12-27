"""python tools/go.py 출력.png 열수 "키들 ! 키들 !"   ! = 화면 찍기, wN = 기다림"""
import sys,time;sys.path.insert(0,'tools')
import emu
from PIL import Image
I=[]
for k in sys.argv[3].split():
    if k=='!': I.append(emu.snap('work/sh/_t.png',(640,480)))
    else: emu.keys(k,gap=0.35)
c=int(sys.argv[2]); s=1 if c<=2 else .75; w,h=int(640*s),int(480*s)
S=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for i,x in enumerate(I): S.paste(x.resize((w,h)),(i%c*w,i//c*h))
S.save(sys.argv[1])
