"""불확실한 구간을 짧게 끊어 다시 받아쓰기 → work/clip.txt"""
import sys,glob,os,wave,ctypes,numpy as np
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x40)
from faster_whisper import WhisperModel
m=WhisperModel(glob.glob(os.path.expanduser('~')+'/.cache/huggingface/hub/models--Systran--faster-whisper-large-v3/snapshots/*')[0],device='cpu',compute_type='int8',cpu_threads=2,local_files_only=True)
J=[('MOVIE_M29',0,30),('MOVIE_M29',30,60),('MOVIE_M29',60,90),('MOVIE_M29',90,120),('MOVIE_M29',120,150),('MOVIE_M29',150,180),('MOVIE_M27',48,74),('MOVIE_M07',62,82),('MOVIE_M07',80,100),('MOVIE_M07',99,118),('MOVIE_M07',116,142),
('MOVIE_M28',44,75),('MOVIE_M28',75,105),('DEMO_M02',0,15),('DEMO_M02',14,32),('DEMO_M02',31,46),('DEMO_M02',44,58),('DEMO_M02',57,75),('DEMO_M03',0,12),('DEMO_M03',11,23),('DEMO_M03',23,36),('DEMO_M03',36,60),('DEMO_M01',0,24),('DEMO_M01',22,60),
('MAMOVIE_MA14',0,20),('MAMOVIE_MA14',18,40),('MAMOVIE_MA14',38,70),('MAMOVIE_MA08',0,40),('MAMOVIE_MA01',0,40),('MAMOVIE_MA10',0,30),('MAMOVIE_MA11',0,30),('MAMOVIE_MA12',0,30),('MAMOVIE_MA04',0,20),('MAMOVIE_MA02',0,20),('MAMOVIE_MA03',0,20),('MAMOVIE_MA05',0,25),('MAMOVIE_MA06',0,22),('MAMOVIE_MA06',22,45),('MAMOVIE_MA07',0,28)]
T='work/clip.txt'; D={l.split(' /')[0] for l in open(T,encoding='utf8') if l[:2]=='##'}; o=open(T,'a',encoding='utf8')
for n,a,b in J:
    w=wave.open(f'work/wav/{n}.wav'); r=w.getframerate(); L=w.getnframes()/r
    if a>=L-.5: continue
    if f'## {n} {a}-{min(b,round(L,1))}' in D: continue
    w.setpos(int(a*r)); x=np.frombuffer(w.readframes(int((b-a)*r)),np.int16).astype(np.float32)/32768
    s,_=m.transcribe(x,language='ja',beam_size=5,condition_on_previous_text=False,word_timestamps=True)
    o.write(f'## {n} {a}-{min(b,round(L,1))} / {L:.1f}\n'+''.join(f'{t.start+a:.2f}-{t.end+a:.2f} [{t.no_speech_prob:.1f} {t.avg_logprob:.2f}] {t.text}\n' for t in s)); o.flush()
