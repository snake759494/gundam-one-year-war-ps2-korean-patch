"""3회차(와이드): 영상 앞부분만 보고 건너뜀 → 브리핑 → 전투를 움직이며 여러 장 → 강제 클리어 → 결과. tour3.py 1-28 → work/sh/w_NN.png"""
import sys,os,time,runpy;sys.path.insert(0,'tools')
import emu,dbg
from PIL import Image
a,b=map(int,sys.argv[1].split('-')); T0=time.time(); LIM=float(sys.argv[2]) if len(sys.argv)>2 else 1e9
def run(f,*x):
    v=sys.argv; sys.argv=[f,*x]
    try: runpy.run_path(f,run_name='__main__')
    except SystemExit as e: print(f,e)
    finally: sys.argv=v
for n in range(a,b+1):
    o=f'work/sh/w_{n:02}.png'
    if os.path.exists(o) or time.time()-T0>LIM: continue
    run('tools/stage.py',str(n)); I=[]; S=lambda: I.append(emu.snap('work/sh/_t.png',(640,360)))
    emu.keys('w1 o w6'); S()
    if dbg.r(-0x1794)==0 and 0: pass
    emu.keys('start w10'); t=time.time()
    while time.time()-t<90 and dbg.r(-0x1868)!=16:
        S(); time.sleep(3)
    s=dbg.r(-0x1868)
    if s==16:
        emu.keys('w5 start w1 o w4'); S(); emu.keys('lu lu r1 r2 w1'); S(); emu.keys('rr rr r1 w1'); S(); emu.keys('ll l1 r2 w2'); S()
        run('tools/clear.py'); time.sleep(5); S()
    print(n,s,len(I),dbg.r(-0x1868),round(time.time()-T0),flush=True)
    c=4; W=Image.new('RGB',(640*c,360*-(-len(I)//c)))
    for j,m in enumerate(I): W.paste(m,(j%c*640,j//c*360))
    W.save(o)
