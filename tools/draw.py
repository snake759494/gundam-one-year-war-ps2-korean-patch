"""TIM2 글자 그림을 한글로 다시 그림. trans/*.txt 형식:
%f 글꼴 [x가로비] [h높이] [s획보정]     구역 설정 (글꼴: 나눔 aLt bRg cBd dEb eHv, 한강 SL SM SB SE)
번호[@x0,y0,x1,y1][플래그] 글/둘째 줄  플래그: < 왼쪽  | 가운데  > 오른쪽  ~ 배경이 번지는 그림  h숫자 높이  x숫자 가로비  w숫자 최대폭 y숫자 위치이동  p숫자 줄간격
'／'는 빗금 글자"""
import sys,re,glob,functools,numpy as np;sys.path.insert(0,'tools')
from PIL import Image,ImageDraw,ImageFont
import t2
S=4
FN=lambda f:'SeoulHangang%s.ttf'%{'SL':'L','SM':'M','SB':'B','SE':'EB'}[f] if f[0]=='S' else 'NanumSquareNeo-%s.ttf'%f
@functools.lru_cache(None)
def font(f,h):
    """잉크 높이가 h(화소)인 글꼴과 기준 위아래"""
    lo=None
    for sz in range(int(h*S*0.8),int(h*S*2.2)):
        F=ImageFont.truetype(FN(f),sz); b=F.getbbox('가뷁를했')
        if b[3]-b[1]>=h*S: return F,b[1],b[3]
    raise ValueError
def cover(txt,f,h,xs,bold=0):
    """덮임(0~1) 배열. 세로는 기준 글자 위아래 ±h/2 여유"""
    F,t,b=font(f,h); m=int(h*S/2); L=F.getlength(txt)
    im=Image.new('L',(int(L)+8*S,b-t+2*m)); ImageDraw.Draw(im).text((4*S,m-t),txt,255,F,stroke_width=bold)
    bb=im.getbbox()
    if not bb: return None
    im=im.crop((bb[0],0,bb[2],im.height))
    return im
def bands(ink,gap=1):
    r=[];s=None
    for y,v in enumerate(list(ink.any(1))+[False]):
        if v and s is None: s=y
        if not v and s is not None: r.append([s,y]);s=None
    o=[]
    for a in r:
        if o and a[0]-o[-1][1]<gap+0: o[-1][1]=a[1]
        else: o.append(a)
    return o
class Img:
    def __init__(s,raw):
        s.raw=bytearray(raw); s.H=H=t2.hdr(raw,0); s.I=t2.idx(raw,H).copy(); c=t2.clut(raw,H).astype(float); s.c=c
        a=np.minimum(c[:,3:]/128,1); s.P=np.concatenate([c[:,:3]*a,a*255],1)   # 프리멀티플라이
        s.dis={}
    def ink(s,box):
        x0,y0,x1,y1=box; R=s.I[y0:y1,x0:x1]; bg=np.bincount(R.ravel(),minlength=len(s.c)).argmax()
        d=np.abs(s.P[R]-s.P[bg]).max(-1); return bg,d>60,d
    def lines(s,box,thr=60):
        bg,k,d=s.ink(box); r=[]
        for a,b in bands(d>thr):
            xs=np.where((d[a:b]>thr).any(0))[0]; r.append((box[0]+xs[0],box[1]+a,box[0]+xs[-1]+1,box[1]+b))
        # 낮은 조각(쉼표·탁점)은 가까운 줄에 붙임
        h=max(b[3]-b[1] for b in r) if r else 0; o=[]
        for b in r:
            if o and (b[3]-o[-1][1])<=h*1.15: p=o[-1];o[-1]=(min(p[0],b[0]),p[1],max(p[2],b[2]),b[3])
            else: o.append(b)
        return o
    def draw(s,box,txt,cfg,al=None,grad=False,h=0,xs=0,mw=0,dy=0,pitch=0,fg=None):
        x0,y0,x1,y1=box; L=s.lines(box); T=txt.split('/'); warn=''
        bg,k,d=s.ink(box); R=s.I[y0:y1,x0:x1]
        # 글자색 = 배경에서 가장 멀고 많이 쓰인 색
        cnt=np.bincount(R.ravel(),minlength=len(s.c)).astype(float); dist=np.abs(s.P-s.P[bg]).max(1); far=dist>=dist[cnt>0].max()*cfg.get('k',0.8)
        if fg is None: fg=(cnt*far).argmax()
        H=h or cfg['h'] or max(b[3]-b[1] for b in L); XS=xs or cfg['x']
        bl=min(b[0] for b in L); br=max(b[2] for b in L)
        if len(T)==len(L): cy=[(b[1]+b[3])/2 for b in L]
        else:
            warn=f'줄수 {len(L)}→{len(T)}'; c=(L[0][1]+L[-1][3])/2
            p=pitch or ((L[-1][3]-L[0][3])/(len(L)-1) if len(L)>1 else H+4); cy=[c+p*(i-(len(T)-1)/2) for i in range(len(T))]
        if al is None: al='<' if len(L)>1 and all(abs(b[0]-bl)<=2 for b in L) and max(abs((b[0]+b[2])/2-(bl+br)/2) for b in L)>4 else '|'
        MW=mw or (x1-x0-2)
        if al=='<': MW=min(MW,x1-bl-1)
        if al=='>': MW=min(MW,br-x0-1)
        # 배경
        if grad:
            A=s.P[s.I[y0-1,x0:x1]];B=s.P[s.I[y1,x0:x1]];t=np.linspace(0,1,y1-y0)[:,None,None]; BG=A[None]*(1-t)+B[None]*t
            # 가로로 부드럽게
            ker=np.ones(9)/9; BG=np.stack([np.apply_along_axis(lambda v:np.convolve(np.pad(v,4,'edge'),ker,'valid'),1,BG[...,q]) for q in range(4)],-1)
        else: BG=np.broadcast_to(s.P[bg],(y1-y0,x1-x0,4))
        C=np.zeros((y1-y0,x1-x0)); wmax=0
        ims=[cover(t.replace('／','/'),cfg['f'],H,XS,int(cfg.get('b',0))) if t.strip() else None for t in T]
        W=[i.width*XS/S if i else 0 for i in ims]; sq=min(1,MW/max(W+[1]))
        if sq<0.8: warn+=f' 압축 {sq:.2f}'
        for i,(m,w) in enumerate(zip(ims,W)):
            if not m: continue
            w=w*sq
            if al=='<': X=bl
            elif al=='>': X=br-w
            else:
                b=L[i] if len(T)==len(L) and cfg.get('own',1) else (bl,0,br,0); X=(b[0]+b[2])/2-w/2
                X=min(max(X,x0+1),x1-1-w)
            Y=cy[i]+dy-m.height/S/2
            # 부화소 위치까지 맞춰 축소: 세로는 정수 위치로 맞춰 가로획을 또렷하게
            Y=round(Y); X0=int(np.floor(X)); n=int(np.ceil(X+w))-X0+1
            big=m.resize((max(1,round(w*S)),m.height),Image.LANCZOS); cv=Image.new('L',(n*S,m.height)); cv.paste(big,(round((X-X0)*S),0))
            a=np.asarray(cv,float).reshape(m.height//S*S and -1,n*S) if m.height%S==0 else np.asarray(cv.resize((n*S,(m.height+S-1)//S*S)),float)
            a=a.reshape(a.shape[0]//S,S,n,S).mean((1,3))/255; a=np.clip(a*cfg['s'],0,1)
            ya=max(Y,y0);yb=min(Y+a.shape[0],y1);xa=max(X0,x0);xb=min(X0+n,x1)
            if a[:max(0,ya-Y)].max(initial=0)>.2 or a[max(0,yb-Y):].max(initial=0)>.2: warn+=' 세로잘림'
            C[ya-y0:yb-y0,xa-x0:xb-x0]=np.maximum(C[ya-y0:yb-y0,xa-x0:xb-x0],a[ya-Y:yb-Y,xa-X0:xb-X0])
        tgt=BG*(1-C[...,None])+s.P[fg]*C[...,None]
        q=((tgt[:,:,None]-s.P[None,None])**2).sum(-1) if (y1-y0)*(x1-x0)*len(s.P)<4e6 else None
        J=q.argmin(-1) if q is not None else np.stack([((tgt[y][:,None]-s.P[None])**2).sum(-1).argmin(-1) for y in range(y1-y0)])
        if not grad: J[C<0.02]=bg
        s.I[y0:y1,x0:x1]=J
        return L,H,warn
    def out(s):
        H=s.H;I=s.I
        b=(I.reshape(-1)[0::2]|I.reshape(-1)[1::2]<<4).astype(np.uint8).tobytes() if H['it']==4 else I.astype(np.uint8).tobytes()
        s.raw[H['img']:H['img']+len(b)]=b; return bytes(s.raw)
def parse_all():
    E=[]
    for f in sorted(glob.glob('trans/ui*.txt')):
        cfg=dict(f='bRg',x=.87,h=0,s=1.0)
        for ln in open(f,encoding='utf8'):
            ln=ln.rstrip('\n')
            if not ln.strip() or ln[0]=='#': continue
            if ln[0]=='%':
                p=ln.split()[1:]; cfg=dict(f=p[0],x=.87,h=0,s=1.0)
                for q in p[1:]:
                    if q[0]=='o': cfg['own']=int(q[1:])
                    else: cfg[q[0]]=float(q[1:])
                continue
            m=re.match(r'([\d,]+)(?:@(\d+),(\d+),(\d+),(\d+))?((?:[<|>~]|[hxwyp]-?[\d.]+)*) (.*)$',ln); assert m,ln
            fl=m[6]; kw=dict(al=next((c for c in fl if c in '<|>'),None),grad='~' in fl)
            for k,v in re.findall(r'([hxwyp])(-?[\d.]+)',fl): kw[dict(h='h',x='xs',w='mw',y='dy',p='pitch')[k]]=float(v)
            for n in m[1].split(','): E.append((int(n),tuple(map(int,m.group(2,3,4,5))) if m[2] else None,m[7],cfg,kw))
    return E
def render(only=None,verbose=False):
    """{번호: 새 바이트}"""
    from zoom import raw
    G={}
    for n,box,t,cfg,kw in parse_all():
        if only and n not in only: continue
        if n not in G: G[n]=Img(raw(n))
        g=G[n]
        try: L,H,w=g.draw(box or (0,0,g.H['w'],g.H['h']),t,cfg,**kw)
        except Exception as e: print(n,t,repr(e));raise
        if verbose or w: print(n,t[:30],'H%.0f'%H,[tuple(map(int,b)) for b in L] if verbose else len(L),w)
    return {n:g.out() for n,g in G.items()}
if __name__=='__main__':
    from zoom import parse,sheet,im
    o=set(parse(sys.argv[1])); z=float(sys.argv[3]) if len(sys.argv)>3 else 1; R=render(o); I=[]
    for n in sorted(R):
        for t,x in((str(n),im(n)),('',t2.rgba(R[n]))): 
            if len(sys.argv)>4 and not t: x=x
            I.append((t,x.resize((int(x.width*z),int(x.height*z)))))
    print(sheet(I,sys.argv[2],1500,(90,90,140),1490))
