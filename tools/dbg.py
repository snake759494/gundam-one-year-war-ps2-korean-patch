"""개발 메뉴 값 다루기"""
import sys,struct;sys.path.insert(0,'tools')
from pine import P
GP=int(open('work/gp.txt').read(),16)
p=P()
def r(o): return struct.unpack('<i',p.read(GP+o,4)[:4])[0]
def w(o,v): p.write(GP+o,struct.pack('<i',v))
if __name__=='__main__':
    for a in sys.argv[1:]:
        if '=' in a: o,v=a.split('='); w(int(o,16),int(v))
        else: print(a,r(int(a,16)))
