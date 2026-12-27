import glob
SRC=glob.glob('*(Japan).iso')[0]
T={}
for l in open('work/files.txt',encoding='utf8').read().split('\n')[1:]:
    if l:
        a,b,c=l.split(' ',2);T[c.split(';')[0]]=(int(a),int(b))
def rd(n,o=0,c=None):
    l,s=T[n]
    with open(SRC,'rb') as f: f.seek(l*2048+o); return f.read(s-o if c is None else min(c,s-o))
