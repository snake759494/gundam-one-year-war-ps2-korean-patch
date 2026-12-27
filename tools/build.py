"""패치 ISO 만들기: 원본 복사 → 그림 제자리 덮어쓰기 → 동영상 → 대조"""
import sys,os,shutil,pickle,json,time;sys.path.insert(0,'tools')
import iso,un,draw,staff,logo
OUT='Kidou Senshi Gundam - Ichinen Sensou (Korean).iso'
def lba(p): return iso.T[p]
def images():
    R=draw.render(); R.update(staff.render()); R.update(logo.render()[0]); return R
if __name__=='__main__':
    t=time.time(); R=images(); T=pickle.load(open('work/tim.pkl','rb'));O=json.load(open('work/ids.json')); b=lba('/UNITARY.DAT')[0]*2048
    if '-n' not in sys.argv or not os.path.exists(OUT): shutil.copyfile(iso.SRC,OUT)
    n=0
    with open(iso.SRC,'rb') as s,open(OUT,'r+b') as f:
        for k,d in R.items():
            v=T[O[k]]
            for i,o in v[5]:
                p=b+un.off(i)+o; s.seek(p); q=s.read(4); assert q==b'TIM2' and len(d)==v[4]; f.seek(p); f.write(d); n+=1
        # ALL.BD 와 똑같은 사본 DAT00~04 (게임 중에는 이쪽을 읽는다)
        V=pickle.load(open('work/bd.pkl','rb')); nb=0
        for q in ['/ALL.BD']+['/DAT%02d.DAT'%i for i in range(5)]:
            a=lba(q)[0]*2048
            for k,d in R.items():
                for o in V[O[k]][5] if O[k] in V else ():
                    s.seek(a+o); assert s.read(4)==b'TIM2' and len(d)==V[O[k]][4]; f.seek(a+o); f.write(d); nb+=1
        print('묶음 사본',nb,'곳')
        if os.path.isdir('work/mv'):
            for m in sorted(os.listdir('work/mv')):
                if not m.endswith('.PSS'): continue
                p='/'+m.replace('_','/',1); L,z=lba(p); assert os.path.getsize('work/mv/'+m)==z,m
                f.seek(L*2048)
                with open('work/mv/'+m,'rb') as g: shutil.copyfileobj(g,f,1<<22)
                print('동영상',p)
    assert os.path.getsize(OUT)==os.path.getsize(iso.SRC)
    print('그림',len(R),'종',n,'곳',round(time.time()-t),'초')
