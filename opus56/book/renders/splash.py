"""A splash, frozen: the crown that a drop makes in a dish of paint. usage: python splash.py out.png scale samples"""
import sys,os,math,random; sys.path.insert(0,os.path.dirname(__file__)); from common import *
out=sys.argv[1]; k=float(sys.argv[2]); smp=int(sys.argv[3]); s=reset(smp,int(4000*k),int(2400*k),False); world((.075,.010,.055),.6); s.view_settings.exposure=.05
paint=mat('paint',(.60,.012,.23),0,.10,coat=1); r=random.Random(19)
NF=17; ph=[r.uniform(-.16,.16) for _ in range(NF)]; hs=[r.uniform(.75,1.35) for _ in range(NF)]
def lip(a):   # height factor of the wall at angle a: a finger every 2pi/NF
    t=a/(2*math.pi)*NF; i=round(t)%NF; d=(t-round(t))-ph[i]; return .82+.34*hs[i]*math.exp(-(d/.24)**2)
def prof(v,a):
    """v 0..1: from the outer pool, up the outside of the wall, over the lip, down the inside, to the middle"""
    H=1.12*lip(a); f=lambda q:q*q*(3-2*q)
    if v<.45: q=v/.45; R=11*(1-q)**2.2+1.62; z=.085*math.sin((R-1.6)*5.2)*math.exp(-(R-1.6)*.42)*(1 if R>1.7 else 0); lift=math.exp(-((R-1.62)/.26)**1.2)*.30; return R,z+lift
    if v<.70: q=(v-.45)/.25; return 1.62+.42*q**1.7-.02,.30+H*q
    if v<.74: q=(v-.70)/.04; return 2.02-.055*q,.30+H+.03*math.sin(q*math.pi)
    if v<.92: q=(v-.74)/.18; return 1.965-.50*f(q)**.8,.30+H-(H+.42)*q
    q=(v-.92)/.08; return 1.465*(1-q)+.002,-.12-.06*math.sin(q*math.pi/2)
NA,NV=720,260; vs=[]; fs=[]
for j in range(NV):
    for i in range(NA):
        a=2*math.pi*i/NA; R,z=prof(j/(NV-1),a); w=1+.018*math.sin(3*a+1)+.012*math.sin(5*a); vs.append((R*w*math.cos(a),R*w*math.sin(a),z))
for j in range(NV-1):
    for i in range(NA): fs.append((j*NA+i,j*NA+(i+1)%NA,(j+1)*NA+(i+1)%NA,(j+1)*NA+i))
o=mesh('crown',vs,fs,paint,bev=0)
for p in o.data.polygons: p.use_smooth=True
m=o.modifiers.new('s','SMOOTH'); m.factor=.6; m.iterations=6
def drop(c,R,st=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=R,location=c,segments=64,ring_count=32,rotation=rot); q=bpy.context.object; q.scale=st; q.data.materials.append(paint); bpy.ops.object.shade_smooth(); return q
def neck(p0,p1,r0,r1,r2):
    N=14; M=24; V=[]; F=[]; d=[p1[i]-p0[i] for i in range(3)]; L=math.sqrt(sum(x*x for x in d)); d=[x/L for x in d]; u=(-d[1],d[0],0); n=math.hypot(u[0],u[1]) or 1; u=(u[0]/n,u[1]/n,0); w=(d[1]*u[2]-d[2]*u[1],d[2]*u[0]-d[0]*u[2],d[0]*u[1]-d[1]*u[0])
    for i in range(N+1):
        t=i/N; R=(1-t)**2*r0+2*t*(1-t)*r1+t*t*r2
        for j in range(M): a=2*math.pi*j/M; V.append(tuple(p0[c]+d[c]*L*t+R*(math.cos(a)*u[c]+math.sin(a)*w[c]) for c in range(3)))
    for i in range(N):
        for j in range(M): F.append((i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j))
    q=mesh('neck',V,F,paint,bev=0)
    for p in q.data.polygons: p.use_smooth=True
for i in range(NF):
    a=2*math.pi*(i+ph[i])/NF; H=1.12*lip(a)+.30; e=hs[i]; R0=1.98; L=.24*e+.10; p0=(R0*math.cos(a),R0*math.sin(a),H-.10); R1=R0+L*.55; p1=(R1*math.cos(a),R1*math.sin(a),H+L); rb=.070+.045*e*r.uniform(.7,1.2)
    neck(p0,p1,.105,.030,.050); drop(p1,rb,(1,1,1.14))
    if r.random()<.75:
        g=r.uniform(.35,.95); R2=R1+g*.55; drop((R2*math.cos(a+.03),R2*math.sin(a+.03),H+L+g),rb*r.uniform(.45,.95))
    if r.random()<.45:
        g=r.uniform(1.1,1.9); R2=R1+g*.55; drop((R2*math.cos(a-.03),R2*math.sin(a-.03),H+L+g),rb*r.uniform(.3,.6))
drop((.05,-.1,4.05),.23,(1,1,1.04))
cam((.9,-11.6,3.0),(2.05,0,1.55),lens=48); c=bpy.context.object.data; c.dof.use_dof=True; c.dof.focus_distance=10.5; c.dof.aperture_fstop=1.1
area((-6,-3,7),(0,0,.5),4,900,(1,.93,.95)); area((6,4,5),(0,0,1),5,900,(1,.55,.75)); area((-1,9,3.4),(0,0,1),9,300,(1,.62,.80)); area((-7,-8,1.5),(0,0,1),2,160,(.7,.75,1))
render(out)
