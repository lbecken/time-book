"""join the bands of blackhole.py, add a little glow, write a jpg: python blackhole_join.py stem nbands out.jpg"""
import sys, numpy as np; from PIL import Image, ImageFilter
a=np.concatenate([np.load(f'{sys.argv[1]}.{i}.npy') for i in range(int(sys.argv[2]))]); hi=Image.fromarray((np.clip(a*.55-.25,0,1)*255).astype('uint8')); k=a.shape[1]/1000
gl=sum(np.asarray(hi.filter(ImageFilter.GaussianBlur(s*k))).astype('float32')/255*w for s,w in((3,.35),(12,.30),(45,.34))); a=a+gl; a=1-np.exp(-1.15*a); Image.fromarray((np.clip(a,0,1)**(1/1.75)*255).astype('uint8')).save(sys.argv[3],quality=92)
