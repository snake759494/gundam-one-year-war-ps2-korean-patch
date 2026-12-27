"""python tools/stage.py save|번호 : 슬롯2(난이도 화면)에서 새 게임을 그 스테이지로 시작"""
import sys,struct,time;sys.path.insert(0,'tools')
import dbg
a=sys.argv[1]
if a=='save': dbg.p.cmd(struct.pack('<BB',9,2)); time.sleep(2); print('저장')
else:
    n=int(a); dbg.w(-0x1794,77); dbg.p.cmd(struct.pack('<BB',10,2))
    for _ in range(60):
        time.sleep(.2)
        if dbg.r(-0x1794)!=77: break
    else: raise SystemExit('불러오기 실패')
    dbg.w(-0xf44,n); print('스테이지',n)
