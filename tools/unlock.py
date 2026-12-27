"""시험용: 기록표(0x4ba980~0x4baf80)를 모두 1로 채워 전부 해금"""
import sys,struct;sys.path.insert(0,'tools')
import dbg
for a in range(0x4ba980,0x4baf80,4): dbg.p.cmd(struct.pack('<BII',6,a,1)) if a!=0x4bae30 else None
dbg.p.write(0x4ba960,struct.pack("<I",28)); print(dbg.p.read(0x4ba940,48)[:48].hex())
