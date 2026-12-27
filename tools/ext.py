"""글자 그림: 원본과 한글판의 바뀐 부분 범위를 비교해 원본보다 넓게/높게 나간 것 찾기"""
import sys,pickle,json,io,contextlib;sys.path.insert(0,'tools')
import draw,un,iso,t2,numpy as np
T=pickle.load(open('work/tim.pkl','rb'));O=json.load(open('work/ids.json'));b=iso.T['/UNITARY.DAT'][0]*2048
with contextlib.redirect_stdout(io.StringIO()): R=draw.render()
f=open(iso.SRC,'rb'); n=0
for k in R:
    i,o=T[O[k]][5][0]; f.seek(b+un.off(i)+o); d=f.read(T[O[k]][4]); a,c=[np.asarray(t2.rgba(z)).astype(int) for z in(d,R[k])]
    if (a[...,3].max()-a[...,3].min())<40: continue
    e=[]
    for z in(a,c):
        m=z[...,3]>60; e+=[np.where(m.any(0))[0],np.where(m.any(1))[0]]
    if min(map(len,e))==0: print(k,'빈 그림?'); continue
    X=(e[0][0]-e[2][0],e[2][-1]-e[0][-1],e[1][0]-e[3][0],e[3][-1]-e[1][-1])
    if max(X[:2])>6 or max(X[2:])>2: print(k,a.shape[1],a.shape[0],'원본',e[0][0],e[0][-1],e[1][0],e[1][-1],'한글',e[2][0],e[2][-1],e[3][0],e[3][-1])
    n+=1
print('검사',n)
