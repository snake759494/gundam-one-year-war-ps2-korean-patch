"""python tools/find.py 그림번호...  원본 ISO(동영상 제외) 전체에서 그 그림 화소 조각을 찾는다(여러 프로세스)"""
import sys,pickle,json,mmap,re;sys.path.insert(0,'tools')
from concurrent.futures import ProcessPoolExecutor as E
import iso,un
def job(a):
    s,e,K=a
    with open(iso.SRC,'rb') as f: f.seek(s); d=f.read(e-s+256)
    r=[]
    for n,k in K:
        i=d.find(k)
        while i>=0: r.append((n,s+i)); i=d.find(k,i+1)
    return r
if __name__=='__main__':
    T=pickle.load(open('work/tim.pkl','rb'));O=json.load(open('work/ids.json')); b=iso.T['/UNITARY.DAT'][0]*2048
    K=[];
    with open(iso.SRC,'rb') as f:
        for n in map(int,sys.argv[1:]):
            v=T[O[n]]; f.seek(b+un.off(v[5][0][0])+v[5][0][1]); d=f.read(v[4])
            c=max(range(64,len(d)-1100,64),key=lambda i:len(set(d[i:i+64]))*4-abs(i-len(d)//2)/len(d)); K.append((n,d[c:c+64])); print(n,v,len(set(d[c:c+64])))
    J=[]
    for p,(l,z) in iso.T.items():
        if 'MOVIE' in p: continue
        for o in range(0,z,1<<26): J.append((l*2048+o,l*2048+min(z,o+(1<<26)),K))
    with E(4) as x: R=sorted(set(sum(x.map(job,J),[])))
    for n,o in R: print(n,hex(o),[p for p,(l,z) in iso.T.items() if l*2048<=o<l*2048+z])
