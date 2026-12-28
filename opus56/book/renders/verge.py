"""Verge-and-foliot movement, c.1300: drum + weight, great wheel, lantern pinion, crown wheel, verge with two pallets, foliot.
usage: python verge.py out.png [scale] [samples]"""
import sys,os,math,json; sys.path.insert(0,os.path.dirname(__file__)); from common import *
out=sys.argv[1]; k=float(sys.argv[2]) if len(sys.argv)>2 else .4; smp=int(sys.argv[3]) if len(sys.argv)>3 else 24
s=reset(smp,int(2000*k),int(2800*k)); world((.95,.97,1),.55)
iron=mat('iron',(.12,.12,.13),.9,.42,.25,14,(.045,.042,.045)); brass=mat('brass',(.86,.55,.16),1,.24,.05,30,(.72,.42,.10)); steel=mat('steel',(.55,.57,.6),1,.26,.05,30)
stone=mat('stone',(.42,.39,.35),0,.95,.9,5,(.26,.24,.215)); rope=mat('rope',(.52,.40,.24),0,.95,.6,60,(.36,.27,.15)); red=mat('red',(.72,.07,.035),.1,.35,coat=.4)
# axis of the wheels: X. Crown-wheel teeth point to +X; verge is vertical just in front of the tips.
R=1.0; N=13; zc=3.2; xc=.0
V=[];F=[];h0=.16;h1=.42;ro,ri=R,R-.07; K=12
for i in range(N):
    for j in range(K+1):
        u=j/K; a=2*math.pi*(i+u)/N
        t=h0+(h1-h0)*max(0,(u-.12)/.88)**1.0
        for r in(ro,ri):
            for x in(-.12,t): V.append((x,r*math.cos(a),r*math.sin(a)))
P=(K+1)*4
for i in range(N):
    b=i*P
    for j in range(K):
        q=b+j*4; n=q+4; F+=[(q,q+1,n+1,n),(q+2,n+2,n+3,q+3),(q+1,q+3,n+3,n+1),(q,n,n+2,q+2)]
    e=b+K*4; g=((i+1)%N)*P; F+=[(e+1,e+3,g+3,g+1)]
rot0=math.radians(90-360/N*0+0)
o=mesh('crown',V,F,brass,(xc,0,zc),(rot0*0+.0,0,0),.006)
o.rotation_euler=(math.radians(-6),0,0)
for a in range(4):
    ang=a*math.pi/2+.5; box((xc-.06,math.cos(ang)*.48,zc+math.sin(ang)*.48),(.07,.96,.11),brass,.012,(ang,0,0))
cyl((xc-.16,0,zc),(xc+.06,0,zc),.15,brass)
cyl((xc-1.75,0,zc),(xc+.3,0,zc),.055,steel)                                       # crown arbor
# lantern pinion
px=-1.12
for x in(px-.2,px+.2): cyl((x-.025,0,zc),(x+.025,0,zc),.2,iron)
for i in range(8):
    a=i*math.pi/4+.2; cyl((px-.2,.145*math.cos(a),zc+.145*math.sin(a)),(px+.2,.145*math.cos(a),zc+.145*math.sin(a)),.028,steel)
# great wheel, drum, rope, weight
zg=zc-1.62; gear((px,0,zg),1.52,60,.17,iron,spokes=4,td=.1,rim=.17,hub=.2,phase=.35)
cyl((px-.72,0,zg),(px+1.35,0,zg),.075,steel); cyl((px+.22,0,zg),(px+1.02,0,zg),.4,mat('wood',(.34,.18,.08),0,.6,.5,9,(.2,.1,.045)),.02)
for x in(px+.2,px+1.04): cyl((x-.03,0,zg),(x+.03,0,zg),.5,iron)
for i in range(9): torus((px+.30+i*.075,0,zg),.43,.036,rope,(0,math.pi/2,0))
xr=px+.9; cyl((xr,-.43,zg),(xr,-.43,-.62),.036,rope); zw=-1.05
bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.42,depth=.95,location=(xr,-.43,zw)); w=bpy.context.object; add(w,stone,.07,True,4)
torus((xr,-.43,zw+.5),.09,.028,iron,(math.pi/2,0,0))
# verge + pallets + foliot
xv=xc+.47; swing=math.radians(16)
cyl((xv,0,zc-1.28),(xv,0,zc+1.62),.05,red); 
def pallet(z,ang):
    d=Vector((math.cos(ang),math.sin(ang),0)); c=Vector((xv,0,z))+d*.17; b=box(c,(.34,.035,.2),red,.008,(0,0,ang)); return tuple(Vector((xv,0,z))+d*.32)
pt=pallet(zc+R-.06,math.radians(180)-math.radians(28)); pb=pallet(zc-R+.06,math.radians(180)+math.radians(62))
zf=zc+1.62; d=Vector((math.sin(swing),math.cos(swing),0)); FL=1.55
box((xv,0,zf),(.13,2*FL,.09),iron,.015,(0,0,-swing)); cyl((xv,0,zf-.1),(xv,0,zf+.12),.11,iron)
for sgn in(-1,1):
    for i in range(9): c=Vector((xv,0,zf+.055))+d*sgn*(.55+i*.115); box(c,(.135,.03,.05),iron,.004,(0,0,-swing))
    c=Vector((xv,0,zf))+d*sgn*1.18; cyl(c+Vector((0,0,.09)),c+Vector((0,0,-.2)),.018,steel); cyl(c+Vector((0,0,-.2)),c+Vector((0,0,-.62)),.15,steel,.02)
cyl((xv,0,zf+.1),(xv,0,zf+.62),.014,rope)
# frame
for y in(-1.72,1.72):
    pass
fx0,fx1=px-.62,xv
for x in(fx0,):
    for y in(-1.25,1.25): box((x,y,1.6),(.13,.13,4.7),iron,.02)
    for z in(-.7,3.9): box((x,0,z),(.13,2.6,.13),iron,.02)
    box((x,0,zc),(.09,2.5,.16),iron,.015); box((x,0,zg),(.09,2.5,.16),iron,.015)
cam((8.6,-9.6,5.0),(-.25,-.05,1.78),lens=62)
area((4,-6,8),(0,0,2),4,900); area((-5,-5,4),(0,0,2),5,380,(.85,.92,1)); area((3,5,6),(0,0,3),3,500,(1,.9,.75))
pts=dict(foliot=tuple(Vector((xv,0,zf))+d*1.5),weightadj=tuple(Vector((xv,0,zf-.42))-d*1.18),verge=(xv,0,zc+1.25),pallet1=pt,pallet2=pb,crown=(xc+.1,-R*.72,zc-R*.69),great=(px,-1.5,zg+.1),drum=(px+.62,-.4,zg+.2),stone=(xr,-.8,zw+.1),pinion=(px,-.18,zc+.05))
print('LABELS',json.dumps(project(pts))); json.dump(project(pts),open(out.replace('.png','.json'),'w')); render(out)
