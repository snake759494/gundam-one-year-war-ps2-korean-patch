"""자막본에서 자막 중간 시각 장면을 뽑아 모음 그림으로: vf.py 출력 열수 이름:번째 …  (이름 뒤 번째=그 편의 자막 순번)"""
import sys,os,re,subprocess
from PIL import Image
import glob
src=open('tools/mvsub.py',encoding='utf8').read()
try:
    import imageio_ffmpeg; FF=imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FF=re.search(r"['\"]([^'\"]*ffmpeg[^'\"]*)['\"]",src).group(1)
L={};k=None
for f in sorted(glob.glob('trans/mv*.txt')):
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if l.startswith('#'): k=l[1:]; L.setdefault(k,[])
        elif l: a,b,t=l.split(' ',2); L[k].append((float(a),float(b),t))
out,c=sys.argv[1],int(sys.argv[2]); I=[]
for x in sys.argv[3:]:
    n,i=x.split(':'); a,b,t=L[n][int(i)]; p='work/mv/'+n.replace('/','_')+'.PSS'
    r=subprocess.run([FF,'-v','error','-ss',str(max(0,(a+b)/2-2)),'-i',p,'-ss','2' if (a+b)/2>2 else str((a+b)/2),'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True)
    if not r.stdout: print('실패',x,r.stderr[-200:]); continue
    import io; I.append(Image.open(io.BytesIO(r.stdout)).convert('RGB').resize((640,448))); print(x,t)
W=Image.new('RGB',(640*c,448*((len(I)+c-1)//c)))
for j,m in enumerate(I): W.paste(m,(j%c*640,j//c*448))
W.save(out)
