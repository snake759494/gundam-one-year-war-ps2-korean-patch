"""원본과 패치본을 통째로 비교: 바뀐 파일 목록, 동영상은 work/mv 와 일치, ELF·목록 영역 불변. 해시도 저장"""
import sys,os,json,hashlib,numpy as np;sys.path.insert(0,'tools')
import iso
OUT='Kidou Senshi Gundam - Ichinen Sensou (Korean).iso'; C=1<<24
H=[hashlib.sha256(),hashlib.md5(),hashlib.sha256(),hashlib.md5()]; sec=set(); a=open(iso.SRC,'rb'); b=open(OUT,'rb'); p=0
while True:
    x=a.read(C); y=b.read(C)
    if not x: break
    H[0].update(x);H[1].update(x);H[2].update(y);H[3].update(y)
    if x!=y:
        d=np.frombuffer(x,np.uint8)!=np.frombuffer(y,np.uint8); sec.update((np.unique(np.nonzero(d)[0]//2048)+p//2048).tolist())
    p+=len(x)
assert not b.read(1)
F=sorted((l,z,q) for q,(l,z) in iso.T.items()); import bisect; L=[f[0] for f in F]; R={}
for s in sec:
    i=bisect.bisect_right(L,s)-1; l,z,q=F[i]; k=q if s<l+(z+2047)//2048 else '파일 밖!'; R[k]=R.get(k,0)+1
for k in sorted(R): print(k,R[k],end=' | ')
print()
for m in os.listdir('work/mv'):
    if m.endswith('.PSS'):
        l,z=iso.T['/'+m.replace('_','/',1)]; b.seek(l*2048); assert b.read(z)==open('work/mv/'+m,'rb').read(),m
h=[x.hexdigest() for x in H]; json.dump(dict(src=dict(size=p,sha256=h[0],md5=h[1]),out=dict(size=p,sha256=h[2],md5=h[3])),open('work/hash.json','w'),indent=1); print('동영상 일치',h)
