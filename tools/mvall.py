"""자막본을 한 편씩. 번역이 그대로고 크기가 맞으면 건너뜀. python tools/mvall.py 이름..."""
import sys,os,json,hashlib,subprocess,ctypes;sys.path.insert(0,'tools')
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
import iso
T='work/mv/done.json'
for n in sys.argv[1:]:
    J=json.load(open(T)) if os.path.exists(T) else {}
    h=hashlib.md5('\n'.join(l for l in open('trans/movie_ko.txt',encoding='utf8') if l.split('\t')[0]==n).encode()).hexdigest(); p='work/mv/'+n.replace('/','_')+'.PSS'
    if J.get(n)==h and os.path.exists(p) and os.path.getsize(p)==iso.T['/'+n+'.PSS'][1]: continue
    r=subprocess.run([sys.executable,'tools/mvsub.py',n],capture_output=True,text=True,encoding='utf8',errors='replace'); print(r.stdout[-700:],r.stderr[-400:],flush=True)
    if r.returncode==0:
        J[n]=h; json.dump(J,open(T+'.t','w')); os.replace(T+'.t',T)
