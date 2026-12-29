"""An egg in pieces: breaking, or putting itself together. usage: python egg.py out.png scale samples"""
import sys,os,math,random; sys.path.insert(0,os.path.dirname(__file__)); from common import *
import numpy as np, mathutils
out=sys.argv[1]; k=float(sys.argv[2]); smp=int(sys.argv[3]); s=reset(smp,int(2000*k),int(2400*k),False); world((.16,.02,.09),.5); s.view_settings.exposure=.1
shell=mat('shell',(.80,.47,.30),0,.48,.06,60,(.72,.40,.25)); inner=mat('inner',(.93,.90,.84),0,.6); yolk=mat('yolk',(1.0,.30,.012),0,.10,coat=1); white=mat('white',(1,.95,.86),0,.03,trans=1,ior=1.34)
r=random.Random(31); g=np.random.default_rng(5)
def egg(u,v,R=1.0):  # u azimuth, v polar angle; pointed end up
    c=math.cos(v); w=math.sin(v)*(1-.16*c); return (R*w*math.cos(u),R*w*math.sin(u),R*1.30*c)
NU,NV=640,420; P=np.array([[egg(2*math.pi*i/NU,math.pi*(j+.5)/NV) for i in range(NU)] for j in range(NV)]); D=P/np.linalg.norm(P,axis=2,keepdims=True)
NS=46; sd=g.normal(size=(NS,3)); sd/=np.linalg.norm(sd,axis=1,keepdims=True)
for _ in range(3):  # spread them out a little
    lab=(D.reshape(-1,3)@sd.T).argmax(1)
    for q in range(NS):
        m=D.reshape(-1,3)[lab==q]
        if len(m): sd[q]=.6*sd[q]+.4*m.mean(0)
    sd/=np.linalg.norm(sd,axis=1,keepdims=True)
jag=.05*np.stack([np.sin(D@g.normal(size=3)*9+a) for a in (0,2,4)],2)+.02*np.stack([np.sin(D@g.normal(size=3)*26+a) for a in (1,3,5)],2); dist=((D+jag).reshape(-1,3)@sd.T); lab=dist.argmax(1).reshape(NV,NU)
for q in range(NS):
    vs=[]; fs=[]; ix={}
    def vi(j,i):
        i%=NU
        if (j,i) not in ix: ix[(j,i)]=len(vs); vs.append(tuple(P[j,i]))
        return ix[(j,i)]
    for j in range(NV-1):
        for i in range(NU):
            if lab[j,i]==q: fs.append((vi(j,i),vi(j+1,i),vi(j+1,i+1),vi(j,i+1)))
    if len(fs)<160: continue
    n=sd[q]; c=np.array(vs).mean(0); me=bpy.data.meshes.new('f'); me.from_pydata([tuple(np.array(v)-c) for v in vs],[],fs); o=bpy.data.objects.new('f',me); bpy.context.collection.objects.link(o)
    me.materials.append(shell); me.materials.append(inner)
    for p in me.polygons: p.use_smooth=True
    sm=o.modifiers.new('sm','SMOOTH'); sm.factor=.5; sm.iterations=14; so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.035; so.offset=-1; so.material_offset=1; so.material_offset_rim=1
    low=n[2]; d=(.42+.55*r.random()**1.3)*(1+.25*abs(low)); o.location=tuple(c+n*d+np.array([0,0,.10*low])); ax=mathutils.Vector(g.normal(size=3)).normalized(); o.rotation_mode='QUATERNION'; o.rotation_quaternion=mathutils.Quaternion(ax,r.uniform(-.75,.75))
def blob(R,z,amp,seed,m,sc=(1,1,1),loc=(0,0,0)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=R,location=loc); o=bpy.context.object; o.scale=sc; tx=bpy.data.textures.new('t','CLOUDS'); tx.noise_scale=.75; dm=o.modifiers.new('d','DISPLACE'); dm.texture=tx; dm.strength=amp; dm.mid_level=.5; dm.texture_coords='GLOBAL'; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
blob(.50,0,.05,1,yolk,(1,1,.96),(.02,-.02,-.10)); blob(.74,0,.42,2,white,(1,1,1.10),(0,0,-.05))
for i in range(26):
    n=g.normal(size=3); n/=np.linalg.norm(n); d=r.uniform(1.0,2.5); R=.022+.06*r.random()**2; bpy.ops.mesh.primitive_uv_sphere_add(radius=R,location=tuple(n*d*np.array([1,1,1.15])),segments=32,ring_count=20); o=bpy.context.object; o.data.materials.append(white if r.random()<.62 else yolk); bpy.ops.object.shade_smooth()
cam((0,-12.6,1.0),(0,0,-.02),lens=70)
area((-5,-6,6),(0,0,0),3,900,(1,.94,.88)); area((6,2,3),(0,0,0),3,700,(1,.42,.68)); area((-3,6,-2),(0,0,0),4,380,(1,.55,.75)); area((3,-8,-3),(0,0,0),4,120,(.9,.8,1))
render(out)
