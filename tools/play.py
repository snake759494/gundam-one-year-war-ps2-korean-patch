"""현재 흐름에서 플레이(상태 16)까지 넘김 → 인자 clear 면 강제 클리어. play.py [clear]"""
import sys,subprocess;sys.path.insert(0,'tools')
R=lambda *a:subprocess.run([sys.executable,*a],capture_output=True,text=True,encoding='utf8',errors='replace').stdout
for i in range(14):
    s=R('tools/dbg.py','-0x1868').split()[-1]
    if s=='16': break
    R('tools/go.py','work/sh/_t2.png','1','start w1 o w3')
print('상태',s,'시도',i)
if 'clear' in sys.argv: print(R('tools/clear.py'))
