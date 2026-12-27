"""UNITARY.DAT 읽기: E[i]=(섹터,섹터수,크기), get(i)"""
import struct
from iso import *
_h=rd('/UNITARY.DAT',0,0xb00)
E=[struct.unpack_from('<IIQ',_h,16+16*i) for i in range(struct.unpack_from('<I',_h,12)[0])]
def off(i): return 0x1000+E[i][0]*2048
def get(i,c=None): return rd('/UNITARY.DAT',off(i),E[i][2] if c is None else min(c,E[i][2]))
def flas(d):
    assert d[:4]==b'FLAS',d[:8]
    n,h=struct.unpack_from('<II',d,4); o=list(struct.unpack_from('<%dI'%n,d,12)); return h,o
