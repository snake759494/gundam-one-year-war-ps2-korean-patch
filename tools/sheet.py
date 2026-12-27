import sys;sys.path.insert(0,'tools')
from PIL import Image,ImageDraw
def sheet(items,out,W=1500,bg=(70,70,110),maxw=520):
    """items=[(이름,그림)]"""
    x=y=0;row=0;P=[]
    for n,im in items:
        if im.width>maxw: im=im.resize((maxw,im.height*maxw//im.width))
        w=max(im.width,len(n)*6)+6
        if x+w>W: x=0;y+=row;row=0
        P.append((x,y,n,im)); x+=w; row=max(row,im.height+16)
    s=Image.new('RGB',(W,y+row),bg);D=ImageDraw.Draw(s)
    for x,y,n,im in P: D.text((x,y),n,fill=(255,255,0)); s.paste(im,(x,y+12),im if im.mode=='RGBA' else None)
    s.save(out);return s.size
