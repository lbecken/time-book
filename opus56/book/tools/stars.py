"""stars.py in.png out.jpg [seed] : put a drawn star field behind a transparent render"""
import sys; import numpy as np; from PIL import Image, ImageFilter
im=Image.open(sys.argv[1]).convert('RGBA'); w,h=im.size; r=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 4); a=np.zeros((h,w,3)); a[:]=(7,9,18); k=w/2500
n=2600; X=r.integers(3,w-3,n); Y=r.integers(3,h-3,n); m=r.pareto(1.6,n)*26+16
for x,y,b in zip(X,Y,m):
    c=np.array([1,.93+.07*r.random(),.86+.2*r.random()])*min(b,255); a[y,x]=np.maximum(a[y,x],c)
    if b>120 and k>.4: a[y,x+1]=a[y+1,x]=a[y+1,x+1]=a[y,x]
bg=Image.fromarray(a.clip(0,255).astype('uint8')); gl=im.filter(ImageFilter.GaussianBlur(26*k)); bg=Image.alpha_composite(bg.convert('RGBA'),Image.merge('RGBA',(*gl.split()[:3],gl.split()[3].point(lambda v:int(v*.30))))); bg.alpha_composite(im); bg.convert('RGB').save(sys.argv[2],quality=92)
