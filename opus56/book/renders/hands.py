"""Hand stencils on a cave wall, drawn (not photographed). usage: python hands.py out.jpg width"""
import sys, math, numpy as np; from PIL import Image, ImageDraw, ImageFilter
out=sys.argv[1]; W=int(sys.argv[2]); H=int(W*1.2); r=np.random.default_rng(67800)
def noise(oct0=3,n=7,p=.55,seed=1):
    q=np.random.default_rng(seed); a=np.zeros((H,W),np.float32); amp=1; t=0
    for o in range(n):
        g=q.random((int(oct0*1.2*2**o)+2,int(oct0*2**o)+2)).astype('float32'); a+=amp*np.asarray(Image.fromarray(g).resize((W,H),Image.BICUBIC)); t+=amp; amp*=p
    a/=t; return (a-a.min())/(a.max()-a.min())
n1,n2,n3=noise(2,8,.6,1),noise(5,7,.62,2),noise(40,4,.8,3); gy,gx=np.gradient(noise(4,8,.58,5)); sh=np.clip(.5-(gx*.8+gy*1.1)*W*.055,0,1)
base=np.array([204,170,122])[None,None]*(.72+.42*n1[...,None])+np.array([24,6,-14])[None,None]*(n2[...,None]-.5)*2.2; base*=(.74+.52*sh[...,None])
cr=np.abs(noise(3,7,.6,9)-.5)<.0055; base[cr]*=.62
def hand(L,seed,spread=1,short=()):
    """mask of a left hand, L px from wrist to middle fingertip; supersampled"""
    q=np.random.default_rng(seed); k=2; Z=int(L*2.4*k); im=Image.new('L',(Z,Z),0); d=ImageDraw.Draw(im); u=L*k; cx,cy=Z/2,Z*.62
    def cap(p,a,l,w0,w1):
        a=math.radians(a); N=26; pts=[]
        for i in range(N+1):
            f=i/N; x=p[0]+math.sin(a)*l*f; y=p[1]-math.cos(a)*l*f; w=(w0+(w1-w0)*f)*(1+.07*math.sin(f*9)); d.ellipse((x-w,y-w,x+w,y+w),fill=255)
    pw=.215*u; d.rounded_rectangle((cx-pw,cy-.40*u,cx+pw,cy+.02*u),radius=int(.13*u),fill=255)
    F=[(-.165,-.36,-15,.31),(-.058,-.40,-5,.385),(.055,-.40,4,.42),(.160,-.375,14,.38)]
    for i,(x,y,a,l) in enumerate(F): cap((cx+x*u,cy+y*u),a*spread+q.normal(0,1.6),l*u*(.45 if i in short else 1)*q.uniform(.96,1.03),.054*u,.040*u)
    cap((cx+.15*u,cy-.10*u),50+q.normal(0,3),.34*u,.075*u,.046*u); cap((cx,cy-.02*u),180+q.normal(0,3),.55*u,.150*u,.135*u); return im.resize((Z//k,Z//k),Image.LANCZOS)
pig={'r':(142,42,24),'d':(84,28,20),'b':(34,26,24),'o':(186,86,34)}
HH=[(.27,.60,.27,-14,'r',0,()),(.62,.52,.29,10,'d',0,()),(.83,.70,.25,24,'r',1,()),(.45,.80,.27,-4,'r',1,()),(.14,.84,.23,-30,'d',0,()),(.70,.91,.26,16,'b',0,()),(.86,.40,.22,30,'o',1,()),(.40,.42,.24,-8,'o',1,(0,)),(.13,.40,.19,-24,'r',1,()),(.63,.72,.15,2,'r',0,()),(.30,.95,.24,8,'o',0,()),(.93,.93,.2,-12,'d',1,()),(.52,.27,.16,-6,'r',0,())]
cov=np.zeros((H,W,3),np.float32)+base
for i,(x,y,L,rot,c,fl,sh_) in enumerate(HH):
    Lp=L*W; m=hand(Lp,i+3,1+r.uniform(-.15,.4),sh_); m=m.transpose(Image.FLIP_LEFT_RIGHT) if fl else m; m=m.rotate(rot,Image.BICUBIC); full=Image.new('L',(W,H),0); full.paste(m,(int(x*W-m.width/2),int(y*H-m.height*.45)))
    a=np.asarray(full).astype('float32')/255; blob=np.asarray(full.resize((W//8,H//8)).filter(ImageFilter.GaussianBlur(Lp*.115/8)).resize((W,H),Image.BICUBIC)).astype('float32')/255; wide=np.asarray(full.resize((W//8,H//8)).filter(ImageFilter.GaussianBlur(Lp*.27/8)).resize((W,H),Image.BICUBIC)).astype('float32')/255
    sp=np.clip(blob*2.5,0,1)*.88+np.clip(wide*1.6,0,1)*.34; sp*=(.62+.62*n2)*(1-np.clip(a*1.02,0,1)); sp=np.where(sp<.42,sp*np.where(n3+.35*r.random((H,W))>.62,1.5,.35),sp); sp=np.clip(sp*(.80+.42*n3),0,.93)[...,None]
    cov=cov*(1-sp)+np.array(pig[c])[None,None]*(.72+.5*sh[...,None])*sp
Y,X=np.mgrid[0:H,0:W]; v=1-.62*np.clip(np.hypot((X/W-.5)*1.05,(Y/H-.62)*1.0)-.28,0,1)**1.1*1.55; top=np.clip(1-(.23-Y/H)*2.6,.30,1); cov*=np.minimum(v,1)[...,None]*np.where(Y/H<.23,top,1)[...,None]
Image.fromarray(cov.clip(0,255).astype('uint8')).save(out,quality=88)
