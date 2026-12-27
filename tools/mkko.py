"""trans/mv*.txt(읽기 쉬운 형식) → trans/movie_ko.txt, 시간·너비 검사"""
import glob,re,wave,os
R=[];n=None;bad=0
for f in sorted(glob.glob('trans/mv*.txt')):
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if l[:1]=='#': n=l[1:]; pe=0; w=wave.open('work/wav/'+n.replace('/','_')+'.wav'); L=w.getnframes()/w.getframerate(); continue
        if not l.strip(): continue
        a,b,t=l.split(' ',2); a=float(a);b=float(b)
        for c,m in((a>=b,'거꾸로'),(a<pe-1e-6,'겹침'),(b>L+.1,f'끝 넘음 {L:.1f}'),(t.count('/')>1,'세 줄'),(max(map(len,t.split('/')))>25,'긴 줄'),(len(t)/(b-a)>14,'빠름 %.0f자/초'%(len(t)/(b-a)))):
            if c: print(n,l,m)
        pe=b; R.append(f'{n}\t{a:.2f}\t{b:.2f}\t{t}')
open('trans/movie_ko.txt','w',encoding='utf8').write('\n'.join(R)+'\n'); print(len(R),'줄',len({r.split(chr(9))[0] for r in R}),'편')
