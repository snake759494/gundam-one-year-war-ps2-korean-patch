import subprocess,numpy as np,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe()
def size(n):
    b=open(f'work/mv/{n}.SFD','rb').read(1<<16); j=b.find(b'\0\0\1\xb3'); r=b[j+4:]; return (r[0]<<4)|(r[1]>>4),((r[1]&15)<<8)|r[2]
def frames(n,a=0,b=10**9,src=None):
    w,h=size(n); p=subprocess.Popen([FF,'-v','quiet','-i',src or f'work/mv/{n}.SFD','-map','0:v','-vf',f"select='between(n,{a},{b})'",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
    k=w*h*3//2
    while True:
        d=p.stdout.read(k)
        if len(d)<k: break
        yield np.frombuffer(d,np.uint8).copy()
    p.stdout.close(); p.kill()
