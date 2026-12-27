"""원본 영상에서 시각별 장면 모음: of.py 출력 열수 이름 t1 t2 …"""
import sys,io,subprocess;sys.path.insert(0,'tools')
from pss import FF,src
from PIL import Image
out,c,n=sys.argv[1],int(sys.argv[2]),sys.argv[3]; T=list(map(float,sys.argv[4:])); fr=360*240*3
b=subprocess.run([FF,'-v','error','-i',src('/'+n+'.PSS'),'-map','0:v','-vf','fps=2,scale=360:240','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
I=[Image.frombytes('RGB',(360,240),b[int(t*2)*fr:int(t*2)*fr+fr]) for t in T if int(t*2)*fr+fr<=len(b)]
W=Image.new('RGB',(360*c,240*((len(I)+c-1)//c)))
for j,m in enumerate(I): W.paste(m,(j%c*360,j//c*240))
W.save(out)
