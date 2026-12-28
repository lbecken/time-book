"""A station clock with two minute hands: local time in black, London time in red.
usage: station.py out.png scale samples"""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from common import *
import random; out,k,sm=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); s=reset(sm,int(2300*k),int(2760*k),False); world((.012,.022,.045),1)
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonts')
iron=mat('iron',(.018,.022,.028),.7,.42,.25,30); enamel=mat('enamel',(.93,.90,.82),0,.22,coat=.5); paint=mat('paint',(.012,.012,.015),0,.4); red=mat('red',(.62,.03,.02),0,.35,coat=.4); brass=mat('brass',(.75,.50,.18),1,.28)
# clock faces -y
cyl((0,.34,0),(0,-.10,0),1.20,iron,.02,128); torus((0,-.10,0),1.14,.075,iron,(math.pi/2,0,0)); torus((0,-.155,0),1.075,.016,brass,(math.pi/2,0,0)); cyl((0,-.09,0),(0,-.12,0),1.07,enamel,.002,160)
b=enamel.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.86,.60,1); b.inputs['Emission Strength'].default_value=.42
Y=-.124
def flat(pts,m,y=Y,th=.004,an=0): # polygon in dial plane, rotated clockwise by an
    c,sn=math.cos(an),math.sin(an); q=[(x*c+z*sn,-x*sn+z*c) for x,z in pts]; n=len(q); V=[(x,y,z) for x,z in q]+[(x,y-th,z) for x,z in q]
    return mesh('f',V,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,bev=0)
for i in range(60):
    w=.0125 if i%5==0 else .0055; flat([(-w,.955),(w,.955),(w,1.005),(-w,1.005)],paint,an=i*math.pi/30)
torus((0,Y,0),.953,.004,paint,(math.pi/2,0,0)); torus((0,Y,0),1.008,.004,paint,(math.pi/2,0,0))
fs=[f for f in os.listdir(F) if f.startswith('Serif-') and f.endswith('latin.ttf') and 'i-' not in f]; fnt=bpy.data.fonts.load(os.path.join(F,sorted(fs)[-1])); arch=bpy.data.fonts.load(os.path.join(F,'Archivo-100-600-latin.ttf'))
def text(t,x,z,size,m,rot=0,font=fnt,y=Y-.002):
    cu=bpy.data.curves.new('t','FONT'); cu.body=t; cu.font=font; cu.size=size; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.002; o=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(math.pi/2,-rot,0) if False else (math.pi/2,rot,0); cu.materials.append(m); return o
for i,t in enumerate(['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']):
    a=i*math.pi/6; o=text(t,.80*math.sin(a),.80*math.cos(a),.235,paint,a); o.scale=(.80,1.05,1)
text('LONDON TIME',0,-.34,.066,red,0,arch); text('BRISTOL TIME',0,-.45,.066,paint,0,arch)
def hand(L,w,an,m,y,tail=.2,kind='min'):
    if kind=='hour': pts=[(-w*.45,-tail),(w*.45,-tail),(w*.5,L*.52),(w*1.9,L*.66),(w*1.5,L*.78),(w*.35,L*.86),(0,L),(-w*.35,L*.86),(-w*1.5,L*.78),(-w*1.9,L*.66),(-w*.5,L*.52)]
    else: pts=[(-w,-tail),(w,-tail),(w*.55,0),(w*.75,L*.55),(w*.2,L),(-w*.2,L),(-w*.75,L*.55),(-w*.55,0)]
    flat(pts,m,y,.012,an)
m2=49.67; hand(.62,.036,(11+m2/60)*math.pi/6,paint,-.15,.18,'hour'); hand(.93,.024,m2*math.pi/30,paint,-.172); hand(.95,.021,0,red,-.194); cyl((0,-.12,0),(0,-.225,0),.045,brass,.008)
# bracket: post at left, arm and scroll
cyl((-2.35,.12,-4),(-2.35,.12,4),.14,iron,.01,48); cyl((-2.35,.12,1.62),(.15,.12,1.62),.055,iron); cyl((0,.12,1.64),(0,.12,1.12),.05,iron); sphere((.17,.12,1.62),.09,iron); torus((0,.12,1.30),.085,.026,iron,(math.pi/2,0,0))
for z in(1.62,-.2,.55): torus((-2.35,.12,z),.155,.045,iron)
def scroll(cx,cz,r0,turns,start,dirn=1,w=.034):
    cu=bpy.data.curves.new('s','CURVE'); cu.dimensions='3D'; cu.bevel_depth=w; sp=cu.splines.new('POLY'); N=140; sp.points.add(N)
    for j in range(N+1): t=j/N; a=start+dirn*t*turns*2*math.pi; r=r0*(1-t)**.9+.03; sp.points[j].co=(cx+r*math.cos(a),.12,cz+r*math.sin(a),1)
    o=bpy.data.objects.new('s',cu); bpy.context.collection.objects.link(o); cu.materials.append(iron)
scroll(-1.72,1.10,.46,1.7,math.pi*.62,-1); scroll(-2.02,.42,.20,1.4,math.pi*.5,-1,.026); cyl((-2.35,.12,.18),(-1.35,.12,1.60),.03,iron)
# blurred hall behind
random.seed(4); warm=mat('lamp',(1,.42,.10),emit=5.5); cool=mat('win',(.35,.55,.9),emit=1.5)
for i in range(46):
    y=8+random.random()*30; sphere((random.uniform(-.44,.40)*y,y,random.uniform(-.46,-.10)*y),.045+.0045*y,warm)
for i in range(7):
    y=11+i*4.2
    for sx in(-1,1): cyl((sx*4.4,y,-8),(sx*4.4,y,5.2),.16,iron); 
    cu=bpy.data.curves.new('a','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.13; sp=cu.splines.new('POLY'); sp.points.add(40)
    for j in range(41): a=math.pi*j/40; sp.points[j].co=(4.4*math.cos(a),y,5.2+3.6*math.sin(a),1)
    o=bpy.data.objects.new('a',cu); bpy.context.collection.objects.link(o); cu.materials.append(iron)
bpy.ops.mesh.primitive_plane_add(size=70,location=(0,46,8),rotation=(math.pi/2,0,0)); q=bpy.context.object; w=bpy.data.materials.new('sky'); w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); ot=nt.nodes.new('ShaderNodeOutputMaterial'); em=nt.nodes.new('ShaderNodeEmission'); sx_=nt.nodes.new('ShaderNodeSeparateXYZ'); tc=nt.nodes.new('ShaderNodeTexCoord'); cr=nt.nodes.new('ShaderNodeValToRGB')
cr.color_ramp.elements[0].position=.26; cr.color_ramp.elements[0].color=(.34,.12,.035,1); cr.color_ramp.elements[1].position=.60; cr.color_ramp.elements[1].color=(.010,.035,.10,1)
nt.links.new(tc.outputs['Generated'],sx_.inputs[0]); nt.links.new(sx_.outputs['Y'],cr.inputs['Fac']); nt.links.new(cr.outputs['Color'],em.inputs['Color']); em.inputs['Strength'].default_value=.8; nt.links.new(em.outputs['Emission'],ot.inputs['Surface']); q.data.materials.append(w)
area((-4,-5,4),(0,0,0),3,230,(.75,.86,1)); area((4,-4,-2),(0,0,0),2.5,110,(1,.72,.42)); area((0,-2,5),(0,0,1),2,60,(.8,.9,1))
c=cam((.9,-8.2,-1.05),(-.28,0,.12),lens=62); c.data.sensor_fit='VERTICAL'; c.data.sensor_height=30; c.data.dof.use_dof=True; c.data.dof.focus_distance=8.3; c.data.dof.aperture_fstop=.55
render(out)
