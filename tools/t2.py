"""TIM2 해독/재기록"""
import struct,numpy as np
from PIL import Image
def hdr(d,o):
    ver,fmt,n=struct.unpack_from('<BBH',d,o+4)
    p=o+(128 if fmt else 16)
    ts,cs,is_,hs,cc,pf,mm,ct,it,w,h=struct.unpack_from('<IIIHHBBBBHH',d,p)
    return dict(p=p,ts=ts,cs=cs,is_=is_,hs=hs,cc=cc,mm=mm,ct=ct,it=it,w=w,h=h,img=p+hs,clut=p+hs+is_,end=p+ts)
def unsw(c):
    c=c.copy()
    for b in range(0,len(c)//32*32,32): c[b+8:b+16],c[b+16:b+24]=c[b+16:b+24].copy(),c[b+8:b+16].copy()
    return c
def clut(d,H):
    k=H['ct']&63; n=H['cc']
    if n==0: return None
    if k==3: c=np.frombuffer(d,np.uint8,n*4,H['clut']).reshape(-1,4).copy()
    elif k==2:
        x=np.frombuffer(d,np.uint8,n*3,H['clut']).reshape(-1,3); c=np.concatenate([x,np.full((n,1),128,np.uint8)],1)
    else:
        v=np.frombuffer(d,'<u2',n,H['clut']).astype(int); c=np.stack([(v&31)<<3,(v>>5&31)<<3,(v>>10&31)<<3,(v>>15)*128],1).astype(np.uint8)
    if H['it']==5 and not H['ct']&128: c=unsw(c)
    return c
def idx(d,H):
    w,h=H['w'],H['h']
    if H['it']==4:
        b=np.frombuffer(d,np.uint8,(w*h+1)//2,H['img']); return np.stack([b&15,b>>4],1).reshape(-1)[:w*h].reshape(h,w)
    return np.frombuffer(d,np.uint8,w*h,H['img']).reshape(h,w)
def rgba(d,o=0):
    H=hdr(d,o); w,h=H['w'],H['h']
    if H['it']>=4: a=clut(d,H)[idx(d,H)]
    elif H['it']==3: a=np.frombuffer(d,np.uint8,w*h*4,H['img']).reshape(h,w,4).copy()
    elif H['it']==2: a=np.concatenate([np.frombuffer(d,np.uint8,w*h*3,H['img']).reshape(h,w,3),np.full((h,w,1),128,np.uint8)],2)
    else:
        v=np.frombuffer(d,'<u2',w*h,H['img']).astype(int).reshape(h,w); a=np.stack([(v&31)<<3,(v>>5&31)<<3,(v>>10&31)<<3,(v>>15)*128],2).astype(np.uint8)
    a=a.copy(); a[...,3]=np.minimum(a[...,3].astype(int)*2,255); return Image.fromarray(a,'RGBA')
def find(d):
    r=[];i=d.find(b'TIM2')
    while i>=0:
        if d[i+4] in(3,4) and d[i+5] in(0,1) and d[i+6:i+8]!=b'\0\0':
            try:
                H=hdr(d,i)
                if 0<H['w']<=2048 and 0<H['h']<=2048 and H['hs']>=48 and 1<=H['it']<=5 and H['end']<=len(d): r.append((i,H))
            except struct.error: pass
        i=d.find(b'TIM2',i+4)
    return r
