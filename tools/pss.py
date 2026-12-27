"""PSS(MPEG-2 PS + SShd/SSbd 음성) 읽기"""
import struct,subprocess,numpy as np,imageio_ffmpeg
from iso import *
FF=imageio_ffmpeg.get_ffmpeg_exe()
def demux(d):
    v=bytearray();a=bytearray();i=0;n=len(d);seen={}
    while i<n-4:
        if d[i:i+3]!=b'\0\0\1':
            i=d.find(b'\0\0\1',i)
            if i<0: break
            continue
        c=d[i+3]
        if c==0xba: i+=14+(d[i+13]&7); continue
        if c==0xb9: break
        if c<0xbb: i+=4; continue
        L=struct.unpack_from('>H',d,i+4)[0]; seen[c]=seen.get(c,0)+1
        if 0xe0<=c<0xf0: h=9+d[i+8]; v+=d[i+h:i+6+L]
        elif c==0xbd: h=9+d[i+8]; a+=d[i+h+4:i+6+L]
        i+=6+L
    return bytes(v),bytes(a),seen
def pcm(a):
    p=a.find(b'SShd'); sz,typ,rate,ch,inter=struct.unpack_from('<5I',a,p+4); b=a.find(b'SSbd')
    x=a[b+8:]; info=(typ,rate,ch,inter)
    if typ in(0,1):
        k=len(x)//(inter*ch)*inter*ch; s=np.frombuffer(x[:k],'<i2').reshape(-1,ch,inter//2).transpose(1,0,2).reshape(ch,-1)
        return info,s.T
    return info,x
def src(n):
    l,s=T[n]; return f'subfile,,start,{l*2048},end,{l*2048+s},,:{SRC}'
