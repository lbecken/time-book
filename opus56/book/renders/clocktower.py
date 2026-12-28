"""A tower of station clocks, each a little further on than the one below. usage: python clocktower.py out.png scale samples"""
import sys,os,math; sys.path.insert(0,os.path.dirname(__file__)); from common import *
out=sys.argv[1]; k=float(sys.argv[2]); smp=int(sys.argv[3]); s=reset(smp,int(2000*k),int(2400*k),True); world((.035,.07,.22),.9); s.view_settings.exposure=.1
steel=mat('steel',(.045,.055,.085),.7,.38); rim=mat('rim',(.02,.025,.04),.6,.28,coat=.5); face=mat('face',(1,.95,.84),0,.5,emit=1.25); ink=mat('ink',(.004,.004,.008),0,.5); red=mat('red',(.75,.05,.02),0,.4,emit=.35)
import mathutils
def bx(M,loc,dim,m):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=dim; bpy.ops.object.transform_apply(location=False,rotation=False); o.matrix_world=M@mathutils.Matrix.Translation(loc); o.data.materials.append(m); return o
def cy(M,loc,r,d,m,bev=0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,vertices=96); o=bpy.context.object; o.matrix_world=M@mathutils.Matrix.Translation(loc)@mathutils.Matrix.Rotation(math.pi/2,4,'X'); o.data.materials.append(m); 
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4; b.limit_method='ANGLE'
    bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') else None; return o
N=11
for i in range(N):
    z=.95+i*1.42; turn=math.radians((-17,15)[i%2]*(1 if i else .35)); M=mathutils.Matrix.Translation((0,0,z))@mathutils.Matrix.Rotation(turn,4,'Z')@mathutils.Matrix.Translation((0,-.34,0))
    cy(M,(0,0,0),.66,.30,rim,.05); cy(M,(0,-.135,0),.575,.05,face); bx(M,(0,.25,0),(.12,.4,.12),steel)
    for h in range(60):
        a=math.radians(h*6); big=h%5==0; L=(.10 if h%15 else .15) if big else .04; R=.54-L/2; o=bx(M@mathutils.Matrix.Rotation(a,4,'Y'),(0,-.163,R),(.03 if big else .010,.006,L),ink)
    mins=180+i*3.1; A=math.radians(mins/2); Bm=math.radians(mins*6)
    bx(M@mathutils.Matrix.Rotation(A,4,'Y'),(0,-.175,.12),(.05,.012,.40),ink); bx(M@mathutils.Matrix.Rotation(Bm,4,'Y'),(0,-.19,.18),(.034,.012,.56),ink); cy(M,(0,-.2,0),.045,.03,red)
    bpy.ops.object.light_add(type='POINT',location=(M@mathutils.Vector((0,-.9,-.1)))); o=bpy.context.object; o.data.energy=9; o.data.color=(1,.80,.52); o.data.shadow_soft_size=.4
cyl((0,.0,-1),(0,.0,40),.11,steel); cyl((0,0,-1),(0,0,.12),.26,steel)
for i in range(8): cyl((0,0,.24+i*1.42*1.4),(0,0,.30+i*1.42*1.4),.15,rim)
cam((.7,-3.75,.35),(-.04,0,2.72),lens=20.5); c=bpy.context.object.data; c.dof.use_dof=True; c.dof.focus_distance=3.1; c.dof.aperture_fstop=3.2
area((-6,-4,9),(0,0,5),5,500,(.35,.5,1)); area((6,3,3),(0,0,3),3,420,(1,.45,.2))
render(out)
# dusk behind it
import numpy as np; from PIL import Image
im=Image.open(out).convert('RGBA'); W,H=im.size; y=np.linspace(0,1,H)[:,None]; x=np.linspace(-1,1,W)[None]; t=np.clip(y+.10*x*x,0,1)[...,None]
st=[(0,(5,8,26)),(.35,(14,28,88)),(.68,(38,70,176)),(.88,(122,120,190)),(1,(228,150,120))]; g=np.zeros((H,W,3)); 
for c in range(3): g[...,c]=np.interp(t[...,0],[a for a,_ in st],[b[c] for _,b in st])
r=np.random.default_rng(8); n=700; sx=(r.random(n)*W).astype(int); sy=(r.random(n)**1.6*H*.55).astype(int); m=(r.pareto(1.6,n)*40+30).clip(0,220); g[sy,sx]=np.maximum(g[sy,sx],m[:,None])
g+=r.normal(0,1.2,g.shape); bg=Image.fromarray(g.clip(0,255).astype('uint8')).convert('RGBA'); bg.alpha_composite(im); bg.convert('RGB').save(out.rsplit('.',1)[0]+'.jpg',quality=92)
