"""Exploded view of the surviving gear trains of the Antikythera mechanism. Tooth counts after Freeth et al. 2006; positions solved so that every meshing pair touches.
usage: antikythera.py out.png scale samples"""
import sys,os,json,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from common import *
out,k,sm=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); s=reset(sm,int(4600*k),int(2200*k)); world((.75,.82,1),.32)
U=1/50; M=.5; R=lambda t:t*M/2*U # 1 unit = 50 mm, module 0.5 mm
def circ(p,r,q,t,side): # intersection of two circles
    dx,dy=q[0]-p[0],q[1]-p[1]; d=math.hypot(dx,dy); a=(r*r-t*t+d*d)/(2*d); h=math.sqrt(max(0,r*r-a*a)); return (p[0]+a*dx/d-side*h*dy/d,p[1]+a*dy/d+side*h*dx/d)
D=lambda a,b:R(a)+R(b)
b=(0,0); e=(0,-D(32,32)); a=2.35
def pol(p,r,deg): return (p[0]+r*math.cos(math.radians(deg)),p[1]+r*math.sin(math.radians(deg)))
dd=pol(e,D(127,32),128); c=circ(b,D(64,38),dd,D(48,24),1); m=pol(e,D(223,27),75); l=circ(b,D(64,38),m,D(53,96),-1)
n=(0,m[1]+math.sqrt(max(0,D(15,53)**2-m[0]**2))) if abs(m[0])<D(15,53) else pol(m,D(15,53),150)
f=pol(e,D(188,53),-71); g=(0,f[1]+math.sqrt(max(0,D(30,54)**2-f[0]**2))) if abs(f[0])<D(30,54) else pol(f,D(30,54),160)
h=pol(g,D(20,60),215); i=pol(h,D(15,60),60); o=pol(n,D(57,60),-35); kk=pol(e,D(50,50),-25)
SP=1.26; X=lambda L:L*SP
bronze=mat('bronze',(.56,.32,.10),1,.3,.12,26,mix=(.40,.21,.07)); gold=mat('gold',(.86,.58,.16),1,.24,.08,26,mix=(.72,.44,.10)); silver=mat('silver',(.72,.76,.80),1,.24,.08,26,mix=(.52,.56,.62)); copper=mat('copper',(.80,.27,.13),1,.27,.08,26,mix=(.60,.17,.08)); rod=mat('rod',(.42,.40,.38),1,.34); plate=mat('plate',(.45,.30,.13),1,.42,.18,14,mix=(.24,.17,.09)); ink=mat('ink',(.07,.05,.03),.4,.6); moonm=mat('moon',(.95,.95,.95),0,.4); black=mat('blk',(.01,.01,.012),0,.3); sunm=mat('sun',(1,.72,.12),1,.2)
def wheel(L,p,t,m,sp=0,th=.055,ph=0):
    r=R(t); td=M*U*1.9*.8; prof=[]
    for j in range(t):
        for q,rr in((0,r-td/2),(.5,r+td/2)): prof.append((rr,ph+(j+q)*2*math.pi/t))
    ri=r-td/2-(.13 if r>.6 else .09 if r>.3 else 0) if sp else .012
    loc=(X(L),p[0],p[1]); ring(prof,ri,th,m,loc,(0,math.pi/2,0),.0025)
    if sp:
        for j in range(sp):
            an=ph+j*2*math.pi/sp+math.pi/4; L2=ri+.03; bpy.ops.mesh.primitive_cube_add(size=1); q=bpy.context.object; q.scale=(th*.85,.075 if r>.6 else .05,L2); bpy.ops.object.transform_apply(location=False,rotation=False); q.rotation_euler=(an,0,0); q.location=(X(L),p[0]-math.sin(an)*L2/2,p[1]+math.cos(an)*L2/2); add(q,m,.004)
        cyl((X(L)-th*.75,*p),(X(L)+th*.75,*p),.085 if r>.6 else .06,m,.004,32)
def shaft(p,L1,L2,r=.024,m=rod): cyl((X(L1),*p),(X(L2),*p),r,m,.003,24)
G=[(1.35,b,32,silver,0),(1.35,e,32,silver,0),(2.3,b,223,bronze,4),(3.2,b,64,bronze,0),(3.2,c,38,silver,0),(3.2,l,38,gold,0),(4.1,c,48,silver,0),(4.1,dd,24,silver,0),(4.1,l,53,gold,0),(4.1,m,96,gold,4),(5,dd,127,silver,4),(5,e,32,silver,0),(5.75,e,50,silver,0),(5.75,kk,50,silver,0),(6.05,kk,50,silver,0),(6.05,e,50,silver,0),(6.95,e,223,copper,4),(6.95,m,27,copper,0),(7.95,m,15,gold,0),(7.95,n,53,gold,0),(7.95,e,188,copper,4),(7.95,f,53,copper,0),(8.85,f,30,copper,0),(8.85,g,54,copper,0),(8.85,n,57,gold,0),(8.85,o,60,gold,0),(9.65,g,20,copper,0),(9.65,h,60,copper,0),(10.4,h,15,copper,0),(10.4,i,60,copper,0)]
for L,p,t,mm,sp in G: wheel(L,p,t,mm,sp)
shaft(b,.2,3.35); shaft(e,1.2,8.1); shaft(c,3.05,4.25); shaft(dd,3.95,5.15); shaft(l,3.05,4.25); shaft(m,3.95,8.1); shaft(kk,5.6,6.95); shaft(n,7.8,11.35); shaft(f,7.8,9); shaft(g,8.7,11.35); shaft(h,9.5,10.55); shaft(i,10.25,11.35); shaft(o,8.7,11.35)
# crank and crown wheel
ay=R(223)+.13; cyl((X(2.3)-.02,ay+.0,0),(X(2.3)-.02,ay+.09,0),R(48),bronze,.004,48); cyl((X(2.3)-.02,ay,0),(X(2.3)-.02,ay+.62,0),.03,rod); box((X(2.3)-.02,ay+.62,.14),(.05,.05,.34),bronze,.01); cyl((X(2.3)-.02,ay+.6,.3),(X(2.3)-.02,ay+.86,.3),.04,bronze)
# front dial
def tick(L,p,r1,r2,an,w,mm,dx=-.03):
    q=box((X(L)+dx,p[0]+math.sin(an)*(r1+r2)/2,p[1]+math.cos(an)*(r1+r2)/2),(.012,w,r2-r1),mm,0,(-an,0,0))
F=1.70; bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,0)); q=bpy.context.object; q.scale=(.05,2*F,2*F); bpy.ops.object.transform_apply(location=False,rotation=False); add(q,plate,.02)
for r in(1.18,1.38,1.60): torus((-.03,0,0),r,.010,ink,(0,math.pi/2,0))
for j in range(12): tick(0,b,1.18,1.60,j*math.pi/6,.012,ink)
for j in range(72): tick(0,b,1.31,1.38,j*2*math.pi/72,.008,ink); tick(0,b,1.38,1.44,j*2*math.pi/72+.02,.008,ink)
cyl((-.05,0,0),(-.075,0,0),1.12,mat('disc',(.42,.27,.11),1,.42,.15,18),.004,96)
for an,ln,mm,sz in((.7,1.30,sunm,.10),(2.6,1.05,moonm,.10)):
    tick(0,b,0,ln,an,.03,gold,-.12 if sz and mm is sunm else -.17); sp_=(-.16,math.sin(an)*.80,math.cos(an)*.80); sphere(sp_,sz,mm)
    if mm is moonm: sphere((sp_[0]+.004,sp_[1]+.016,sp_[2]-.012),sz*.995,black)
cyl((-.02,0,0),(-.2,0,0),.05,gold)
# back plate with two spirals
BX=X(11.4); zc=(n[1]+g[1])/2; H=n[1]-g[1]+2*1.05; bpy.ops.mesh.primitive_cube_add(size=1,location=(BX,0,zc)); q=bpy.context.object; q.scale=(.05,2.45,H); bpy.ops.object.transform_apply(location=False,rotation=False); add(q,plate,.02)
def spiral(p,turns,r0,r1,cells):
    cu=bpy.data.curves.new('sp','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.013; sp_=cu.splines.new('POLY'); N=turns*90; sp_.points.add(N)
    for j in range(N+1):
        t=j/N; an=t*turns*2*math.pi; r=r0+(r1-r0)*t; sp_.points[j].co=(BX+.03,p[0]+r*math.sin(an),p[1]+r*math.cos(an),1)
    ob=bpy.data.objects.new('sp',cu); bpy.context.collection.objects.link(ob); cu.materials.append(gold if p is n else copper)
    return ob
# seen from the front the plate's face is turned away, so the spirals are cut right through and shown on the near side as well
for p,t in((n,5),(g,4)):
    ob=spiral(p,t,.42,.98,0); ob.location.x=-.062; spiral(p,t,.42,.98,0)
    tick(11.4,p,0,.96,.9 if p is n else 2.2,.03,gold if p is n else copper,-.09); cyl((BX-.12,*p),(BX+.1,*p),.045,rod)
area((-6,-7,9),(4,0,0),7,1300,(1,.95,.86)); area((8,-10,5),(7,0,0),8,850,(1,.93,.82)); area((18,-6,7),(12,0,0),6,900,(1,.94,.86)); area((6,6,8),(7,0,0),8,500,(.7,.82,1)); area((6,-6,-7),(7,0,0),9,220,(.6,.75,1))
cx=X(5.72); an=math.radians(48); el=math.radians(8); d=40; cam((cx-d*math.cos(an)*math.cos(el),-d*math.sin(an)*math.cos(el),.12+d*math.sin(el)),(cx,0,.12),ortho=13.9)
P=dict(front=(X(0),-1.2,1.2),sunp=(-.16,math.sin(.7)*.8,math.cos(.7)*.8),moonp=(-.16,math.sin(2.6)*.8,math.cos(2.6)*.8),b1=(X(2.3),-.4,R(223)*.86),crank=(X(2.3),ay+.6,.3),b2=(X(3.2),0,R(64)*.7),c1=(X(3.2),*c),l1=(X(3.2),*l),m1=(X(4.1),m[0],m[1]+R(96)*.88),d2=(X(5),dd[0],dd[1]+R(127)*.88),e2=(X(5),*e),pin=(X(5.75),kk[0],kk[1]),e3=(X(6.95),e[0]-.3,e[1]-R(223)*.9),e4=(X(7.95),e[0]-.2,e[1]-R(188)*.9),n1=(X(7.95),n[0],n[1]+R(53)*.6),g1=(X(8.85),*g),o1=(X(8.85),*o),i1=(X(10.4),*i),metonic=(BX,n[0],n[1]+.9),saros=(BX,g[0],g[1]-.9))
json.dump(project(P),open(out.replace('.png','.json'),'w')); print({k_:tuple(round(v,2) for v in p) for k_,p in dict(b=b,c=c,d=dd,e=e,l=l,m=m,n=n,f=f,g=g,h=h,i=i,o=o,k=kk).items()}); render(out)
