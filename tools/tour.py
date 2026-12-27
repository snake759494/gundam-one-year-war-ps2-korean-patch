"""2회차 순회: 스테이지마다 영상을 건너뛰지 않고 끝까지 → 브리핑 → 타이틀 → 플레이 → 강제 클리어 → 결과.
tour.py 3-28 → work/sh/t_NN.png (있으면 건너뜀). 상태·시각 기록은 work/tour.txt"""
import sys,os,time,runpy;sys.path.insert(0,'tools')
import emu,dbg
from PIL import Image,ImageChops,ImageStat
a,b=map(int,sys.argv[1].split('-'))
def lim():
    t=open('trans/movie_ko.txt',encoding='utf8').read().split('\n'); return {l.split('\t')[0]:float(l.split('\t')[2]) for l in t if l}
LM=lim()
def run(f,*x):
    v=sys.argv; sys.argv=[f,*x]
    try: runpy.run_path(f,run_name='__main__')
    except SystemExit as e: print(f,e)
    finally: sys.argv=v
def snap(I): I.append(emu.snap('work/sh/_t.png',(480,360)))
def log(*x):
    print(*x,flush=True); print(*x,file=open('work/tour.txt','a',encoding='utf8'),flush=True)
for n in range(a,b+1):
    o=f'work/sh/t_{n:02}.png'
    if os.path.exists(o): continue
    run('tools/stage.py',str(n)); I=[]; t0=time.time(); emu.keys('w1 o')
    # 영상: 8초마다 찍음. 화면 아래 브리핑/타이틀까지 자동 진행, 상태 16 되면 끝
    last=0; st=6
    while time.time()-t0<300:
        s=dbg.r(-0x1868)
        if s==16: break
        if time.time()-last>7:
            snap(I); last=time.time()
            if 1<len(I)<5 and max(ImageStat.Stat(ImageChops.difference(I[-1],I[-2])).mean)<1.5: emu.keys('o'); print('다시 누름')
        time.sleep(.5)
    log(n,'플레이까지',round(time.time()-t0),'초 상태',s,'영상끝자막',LM.get('MOVIE/M%02d'%n))
    if s==16:
        time.sleep(8); snap(I); r=run('tools/clear.py')
        time.sleep(6); snap(I); log(n,'클리어',r,'다음',dbg.r(-0x1868),dbg.r(-0xf44))
    c=6; W=Image.new('RGB',(480*c,360*((len(I)+c-1)//c)))
    for j,m in enumerate(I): W.paste(m,(j%c*480,j//c*360))
    W.save(o)
