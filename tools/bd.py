"""ALL.BD 와 사본 DAT00~04: 같은지, TIM2 전수 조사 → work/bd.pkl {md5:(w,h,bpp..,크기,[오프셋])}"""
import sys,hashlib,struct,pickle;sys.path.insert(0,'tools')
from concurrent.futures import ProcessPoolExecutor as E
import iso
N=['/ALL.BD']+['/DAT%02d.DAT'%i for i in range(5)]
def rd(p):
    l,z=iso.T[p]
    with open(iso.SRC,'rb') as f: f.seek(l*2048); return f.read(z)
def h(p): return p,hashlib.md5(rd(p)).hexdigest()
if __name__=='__main__':
    with E(3) as x:
        for r in x.map(h,N): print(*r)
    d=rd('/ALL.BD'); T=pickle.load(open('work/tim.pkl','rb')); R={};i=d.find(b'TIM2')
    while i>=0:
        n,=struct.unpack_from('<H',d,i+6)
        if d[i+4] in(3,4) and 0<n<64:
            o=i+16 if d[i+5]==0 else i+128; ok=1
            for _ in range(n):
                t=struct.unpack_from('<I',d,o)[0]
                if not 48<=t<4<<20: ok=0;break
                o+=t
            if ok:
                m=hashlib.md5(d[i:o]).hexdigest(); w,hh=struct.unpack_from('<HH',d,i+16+20 if d[i+5]==0 else i+148)
                R.setdefault(m,(w,hh,d[i+16+18] ,d[i+16+19],o-i,[]))[5].append(i)
        i=d.find(b'TIM2',i+4)
    print('ALL.BD 그림',len(R),'종',sum(len(v[5]) for v in R.values()),'곳; 목록에 있음',sum(m in T for m in R),'없음',sum(m not in T for m in R))
    pickle.dump(R,open('work/bd.pkl','wb'))
    k=list(T)[0]; print(T[k][:5],[v[:5] for m,v in R.items() if m==k]); print([v[:5]+(v[5][:3],) for m,v in R.items() if m not in T][:30])
