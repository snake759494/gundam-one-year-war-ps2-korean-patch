"""같은 장면을 4:3 → 와이드로 찍기: pw.py 이름 (pnach 값을 실시간으로 넣음)"""
import sys,re,struct,time;sys.path.insert(0,'tools')
import dbg,emu
P=[(int(a,16),int(v,16),int(o,16)) for a,v,o in re.findall(r'^patch=1,EE,(\w+),word,(\w+) //(\w+)',open('work/SLPS-25478_8AD46A5B.pnach').read(),re.M)]
W=lambda k:[dbg.p.cmd(struct.pack('<BII',6,p[0],p[1+k])) for p in P]
n=sys.argv[1]; a=emu.snap('work/ss/_t.png'); a.save(f'work/ss/{n}_a.png')
W(0); time.sleep(.4); b=emu.snap('work/ss/_t.png'); b.save(f'work/ss/{n}_b.png'); W(1); print(len(P))
