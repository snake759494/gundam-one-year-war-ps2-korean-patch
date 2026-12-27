"""스태프롤 14장: 세로로 이어 붙여 줄 단위로 다시 그림. python tools/staff.py → 측정 목록 / trans/staff.txt 순서대로 적용"""
import sys;sys.path.insert(0,'tools')
import numpy as np;import draw,t2
from zoom import raw
ORD=[3133,3132,3135,3134,3137,3136,3139,3138,3141,3140,3143,3142,3145,3144]
def load():
    G=[draw.Img(raw(n)) for n in ORD]; return G,np.concatenate([g.P[g.I] for g in G])[...,:3].max(-1)
def cells(V):
    k=V>60; r=[]
    # 가운데 제목: 254~262 사이에 글자가 있는 줄 (오른쪽 이름은 266부터)
    def band(k2,x0):
        o=[]
        for a,b in draw.bands(k2.any(1),1) if 0 else draw.bands(k2,1):
            xs=np.where(k2[a:b].any(0))[0]; o.append([x0+xs[0],a,x0+xs[-1]+1,b])
        q=[]
        for b in o:
            if q and b[3]-q[-1][1]<=20: p=q[-1];q[-1]=[min(p[0],b[0]),p[1],max(p[2],b[2]),b[3]]
            else: q.append(b)
        return q
    full=band(k,0); mid=[b for b in full if k[b[1]:b[3],250:264].any() and b[3]-b[1]<20]
    k3=k.copy()
    for b in mid: k3[b[1]:b[3]]=0
    L=band(k3[:,:257],0); R=band(k3[:,257:],257)
    return sorted([(b[1],'M',b) for b in mid]+[(b[1],'L',b) for b in L]+[(b[1],'R',b) for b in R])
def render():
    G,V=load(); C=np.zeros(V.shape); E=np.zeros(V.shape,bool); L=cells(V); S=draw.S
    for ln in open('trans/staff.txt',encoding='utf8'):
        n,t=ln.rstrip('\n').split(' ',1); n=int(n); y,s,b=L[n]
        E[b[1]-2:b[3]+2,max(0,b[0]-3):b[2]+3]=1
        ctr=s=='M' or 231<=n<=242; h=14 if s=='M' or s=='L' and not ctr else 15.5 if ctr else 18
        f='dEb' if s=='M' else 'cBd'; xs=.9 if h==18 else .95
        m=draw.cover(t,f,h,xs); w=min(m.width*xs/S,(250 if not ctr else 178)); 
        X=(b[0]+b[2])/2-w/2 if ctr else 247-w if s=='L' else (266 if b[0]<275 else 286)
        X0=int(X//1); nn=int(w)+3; big=m.resize((round(w*S),m.height)); 
        import PIL.Image as I
        hh=-(-m.height//S); cv=I.new('L',(nn*S,hh*S)); cv.paste(big,(round((X-X0)*S),0))
        a=np.asarray(cv,float).reshape(hh,S,nn,S).mean((1,3))/255
        Y=round((b[1]+b[3])/2-m.height/S/2); x2=min(X0+nn,512); y0=max(Y,0)
        C[y0:Y+hh,X0:x2]=np.maximum(C[y0:Y+hh,X0:x2],a[y0-Y:,:x2-X0])
    R={}
    for i,(n,g) in enumerate(zip(ORD,G)):
        c=C[i*512:i*512+512]; e=E[i*512:i*512+512]; bg=np.bincount(g.I.ravel()).argmax(); fg=g.P[np.unique(g.I)]; fg=fg[fg.sum(1).argmax()]
        J=g.I.copy(); J[e]=bg; k=c>.02
        J[k]=((g.P[bg]*(1-c[k][:,None])+fg*c[k][:,None])[:,None]-g.P[None]).__pow__(2).sum(-1).argmin(-1); g.I=J; R[n]=g.out()
    return R
if __name__=='__main__':
    if len(sys.argv)<2:
        G,V=load()
        for i,(y,s,b) in enumerate(cells(V)): print(i,s,*map(int,b),'h',b[3]-b[1],ORD[y//512])
    else:
        from zoom import sheet; R=render(); print(sheet([(str(n),t2.rgba(R[n])) for n in ORD],sys.argv[1],1560,(90,90,140),1560))
