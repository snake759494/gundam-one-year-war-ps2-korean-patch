"""플레이 중인 스테이지를 바로 끝낸다(게임 루프 종료 분기 강제, 한 번 뒤 되돌림)"""
import sys,struct,time;sys.path.insert(0,'tools')
import dbg
if dbg.r(-0x1868)!=16: raise SystemExit('플레이 중 아님 %d'%dbg.r(-0x1868))
q=dbg.p.read(0x368640,8)[:8]; dbg.p.cmd(struct.pack('<BI',7,0x368640)+q[:4]+b'\0\0\0\0')
for _ in range(100):
    if dbg.r(-0x1868)!=16: break
    time.sleep(.05)
dbg.p.cmd(struct.pack('<BI',7,0x368640)+q); print('상태',dbg.r(-0x1868))
