"""slitscan.py src out : stretch one face across two pages, slowly at first and then without end (art effect for pp. 76-77)"""
import sys; import numpy as np; from PIL import Image
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float); H,W,_=im.shape; OW,OH=3600,2160
x=np.arange(OW)/OW; speed=np.where(x<.38,1,np.maximum(.012,np.exp(-(x-.38)*9))) # how fast the slit moves over the painting
y0,y1=int(H*.10),int(H*.86); sc=(y1-y0)/OH; pos=np.cumsum(speed)*sc; pos=pos-pos[0]+W*.13
ys=np.linspace(y0,y1-1,OH); xi=np.clip(pos,0,W-2); a=xi.astype(int); f=(xi-a)[None,:,None]; src=im[ys.astype(int)]
out=src[:,a]*(1-f)+src[:,a+1]*f; print('last source column',pos[-1]/W); Image.fromarray(out.clip(0,255).astype('uint8')).save(sys.argv[2],quality=90)
