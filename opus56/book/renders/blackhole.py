"""A black hole with a thin glowing disc, by tracing light backwards through Schwarzschild space (units: horizon radius = 1).
usage: python blackhole.py out.png width height band nbands   (bands are joined by blackhole_join in tools/stars.py style)"""
import sys, numpy as np
from PIL import Image
out,W,H,b,nb=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
y0,y1=H*b//nb,H*(b+1)//nb; aa=2; ys=(np.arange(y0*aa,y1*aa)+.5)/aa; xs=(np.arange(W*aa)+.5)/aa
D=26.; inc=np.radians(8.5); roll=np.radians(-14); fov=.80
cam=D*np.array([0,-np.cos(inc),np.sin(inc)]); f=-cam/D; r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f); cr,sr=np.cos(roll),np.sin(roll); r,u=r*cr+u*sr,u*cr-r*sr
R0,R1=3.0,11.5; rng=np.random.default_rng(1915); ph=rng.random((9,2))*6.283
# star field on the sky, as a lookup in (theta,phi)
SW,SH=6000,3000; sky=np.zeros((SH,SW,3),np.float32); n=52000; z=rng.uniform(-1,1,n); p=rng.uniform(0,6.2832,n); m=(rng.pareto(1.5,n)*.16+.07).clip(0,3.2)
band=np.exp(-((z-.25*np.sin(p+1))/.16)**2); keep=rng.random(n)<.32+.68*band; z,p,m=z[keep],p[keep],m[keep]; tx=(p/6.2832*SW).astype(int)%SW; ty=(np.arccos(z)/np.pi*SH).astype(int).clip(1,SH-2); t=rng.random(len(z))[:,None]; col=(1-t)*np.array([1,.84,.66])+t*np.array([.74,.86,1.])
for dx,dy,w in((0,0,1),(1,0,.55),(0,1,.55),(1,1,.32)): np.maximum.at(sky,(ty+dy,(tx+dx)%SW),(m[:,None]*w*col).astype('float32'))
def shade(x,y,g,rad):
    ang=np.arctan2(y,x)+7.5/np.sqrt(rad); q=0
    for i,(a,c) in enumerate(ph): k=2+i*2; q=q+np.sin(rad*(1.1+i*1.35)+a+np.sin(ang*k+c+rad*.4)*(.95/(1+i*.22)))/(1+i*.55)
    q=.62+.20*q; T=(3.0/rad)**.75*(1-np.sqrt(2.72/rad)*.92)**.25; fl=np.clip((R1-rad)/3.4,0,1)*np.clip((rad-R0)/.35,0,1); I=np.clip(q,.05,2)*T**2.6*fl*g**3.2; c=T*g
    return I,c
img=np.zeros((len(ys),len(xs),3),np.float32)
for j0 in range(0,len(ys),24):
    yy=ys[j0:j0+24]; X,Y=np.meshgrid((xs-W/2)/H*fov+.0,-(yy-H*.53)/H*fov); d=f+X[...,None]*r*1.0+Y[...,None]*u; d/=np.linalg.norm(d,axis=-1,keepdims=True); d=d.reshape(-1,3); N=len(d)
    P=np.tile(cam,(N,1)); V=d.copy(); h2=(np.cross(P,V)**2).sum(1); acc=np.zeros((N,3)); alpha=np.zeros(N); live=np.ones(N,bool); fell=np.zeros(N,bool)
    idx=np.arange(N)
    for step in range(1400):
        if not len(idx): break
        p,v,h=P[idx],V[idx],h2[idx]; rr=np.sqrt((p*p).sum(1)); dt=np.clip(.055*rr**1.15,.018,1.6)[:,None]
        A=lambda q: -1.5*h[:,None]*q/((q*q).sum(1)**2.5)[:,None]
        k1=A(p); pm=p+v*dt/2; vm=v+k1*dt/2; k2=A(pm); pn=p+vm*dt; vn=v+k2*dt
        cross=(p[:,2]*pn[:,2]<0)
        if cross.any():
            c=np.where(cross)[0]; w=(p[c,2]/(p[c,2]-pn[c,2]))[:,None]; q=p[c]+(pn[c]-p[c])*w; R=np.hypot(q[:,0],q[:,1]); ok=(R>R0)&(R<R1); c,q,R=c[ok],q[ok],R[ok]
            if len(c):
                om=np.sqrt(.5/R**3); vd=np.stack([-q[:,1]*om,q[:,0]*om,0*om],1)/np.sqrt(1-1/R)[:,None]; gam=1/np.sqrt(1-(vd**2).sum(1)); dv=v[c]/np.linalg.norm(v[c],axis=1,keepdims=True); g=np.sqrt(1-1/R)/(gam*(1+(vd*dv).sum(1))); I,T=shade(q[:,0],q[:,1],g,R)
                hot=np.clip(T,.25,1.7)[:,None]; C=np.concatenate([np.clip(1.25-.0*hot,0,2),np.clip(.20+.62*hot,0,1.1),np.clip(-.12+.60*hot**1.6,0,1.25)],1); ii=idx[c]; a=np.clip(.35+I*1.2,0,.94)*np.clip((R1-R)/2.4,0,1); acc[ii]+=((1-alpha[ii])*I*5.2)[:,None]*C; alpha[ii]+=(1-alpha[ii])*a
        P[idx]=pn; V[idx]=vn; rr=np.sqrt((pn*pn).sum(1)); inn=rr<1.01; fell[idx[inn]]=True; far=(rr>34)&((pn*vn).sum(1)>0); idx=idx[~(inn|far)]
    v=V/np.linalg.norm(V,axis=1,keepdims=True); st=sky[(np.arccos(v[:,2].clip(-1,1))/np.pi*SH).astype(int).clip(0,SH-1),((np.arctan2(v[:,1],v[:,0])%6.28318)/6.28318*SW).astype(int)%SW]; st=st*(~fell)[:,None]+np.array([.012,.015,.03])*(~fell)[:,None]
    img[j0:j0+24]=(acc+st*(1-alpha)[:,None]).reshape(len(yy),len(xs),3)
img=img.reshape(len(ys)//aa,aa,len(xs)//aa,aa,3).mean((1,3)); np.save(out+f'.{b}.npy',img.astype('float32'))
