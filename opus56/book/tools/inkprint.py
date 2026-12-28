"""inkprint.py in.jpg out.jpg paper ink [l t r b] : clean an old engraving: flatten the stained paper, then print it in two flat colours"""
import sys, numpy as np; from PIL import Image, ImageFilter, ImageColor
im=Image.open(sys.argv[1]).convert('L'); w,h=im.size
if len(sys.argv)>5: l,t,r,b=map(float,sys.argv[5:9]); im=im.crop((int(l*w),int(t*h),int(r*w),int(b*h)))
s=im.resize((max(1,im.width//8),max(1,im.height//8))).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(im.width/8/22)).resize(im.size,Image.BICUBIC)
a=np.asarray(im).astype('float32')/np.maximum(np.asarray(s).astype('float32'),40); a=np.clip((a-.30)/(.86-.30),0,1)[...,None]
P=np.array(ImageColor.getrgb(sys.argv[3])); I=np.array(ImageColor.getrgb(sys.argv[4])); Image.fromarray((I*(1-a)+P*a).clip(0,255).astype('uint8')).save(sys.argv[2],quality=90)
