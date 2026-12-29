"""Balloons, glasses and nobody there. usage: python party.py out.png scale samples"""
import sys,os,math,random; sys.path.insert(0,os.path.dirname(__file__)); from common import *
out=sys.argv[1]; k=float(sys.argv[2]); smp=int(sys.argv[3]); s=reset(smp,int(2000*k),int(2400*k),False); world((.09,.06,.22),.7); s.view_settings.exposure=.1; r=random.Random(28); s.cycles.max_bounces=32; s.cycles.transmission_bounces=32; s.cycles.glossy_bounces=12; s.cycles.transparent_max_bounces=32
glass=bpy.data.materials.new('glass'); glass.use_nodes=True; nt=glass.node_tree; nt.nodes.clear(); O=nt.nodes.new('ShaderNodeOutputMaterial'); X=nt.nodes.new('ShaderNodeMixShader'); TR=nt.nodes.new('ShaderNodeBsdfTransparent'); TR.inputs[0].default_value=(.95,.95,.99,1); GL=nt.nodes.new('ShaderNodeBsdfGlossy'); GL.inputs['Roughness'].default_value=.02; LW=nt.nodes.new('ShaderNodeLayerWeight'); LW.inputs[0].default_value=.22; nt.links.new(LW.outputs['Fresnel'],X.inputs[0]); nt.links.new(TR.outputs[0],X.inputs[1]); nt.links.new(GL.outputs[0],X.inputs[2]); nt.links.new(X.outputs[0],O.inputs[0])
wine=mat('wine',(1,.80,.36),0,.02,trans=1,ior=1.34); cloth=mat('cloth',(.80,.78,.88),0,.8,.15,60); wall=mat('wall',(.060,.030,.19),0,.75); gold=mat('gold',(.90,.64,.26),1,.22)
box((0,3.4,3),(30,.1,20),wall,0); box((0,0,-.05),(9,2.7,.1),cloth,.02); box((0,-1.33,-1.5),(9,.03,3),cloth,.0)
def lathe(prof,loc,m,n=72):
    vs=[];fs=[]
    for R,z in prof:
        for j in range(n): a=2*math.pi*j/n; vs.append((loc[0]+R*math.cos(a),loc[1]+R*math.sin(a),loc[2]+z))
    for i in range(len(prof)-1):
        for j in range(n): fs.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    o=mesh('l',vs,fs,m,bev=0)
    for p in o.data.polygons: p.use_smooth=True
    return o
def flute(x,y):
    out_=[(0,0),(.20,0),(.205,.012),(.19,.022),(.05,.04),(.020,.08),(.018,.50),(.030,.56),(.085,.66),(.118,.82),(.122,1.05),(.105,1.32)]; inn=[(.099,1.32),(.114,1.05),(.110,.83),(.076,.675),(.024,.60),(0,.59)]
    lathe(out_+inn,(x,y,.004),glass); lathe([(0,.592),(.023,.602),(.075,.677),(.1085,.83),(.1125,1.05),(.1125,1.10),(0,1.10)],(x,y,0),wine)
    for i in range(16): a=r.uniform(0,6.28); q=r.uniform(0,.07); sphere((x+q*math.cos(a),y+q*math.sin(a),r.uniform(.70,1.08)),.0065,glass)
for x,y in((-1.30,-.55),(-.92,-.15),(-1.72,-.10),(-.52,-.62),(-1.32,.40),(-.10,-.20),(-.60,.35),(.32,-.60)): flute(x,y)
# the card that nobody has read
box((1.28,-.62,.47),(1.22,.02,.92),mat('card',(.96,.94,.90),0,.6),.004,(-.20,0,-.12)); import glob
def words(t,z,size,f):
    bpy.ops.object.text_add(location=(1.28-.012*math.sin(.12),-.62-.0135-math.sin(.20)*0,.47),rotation=(math.pi/2-.20,0,-.12)); o=bpy.context.object; o.data.body=t; o.data.size=size; o.data.align_x='CENTER'; o.data.align_y='CENTER'; o.data.extrude=.0004; o.data.materials.append(mat('ink',(.05,.02,.16),0,.6)); ff=[q for q in glob.glob(f)]
    if ff: o.data.font=bpy.data.fonts.load(ff[0])
    o.location=o.location+o.rotation_euler.to_matrix()@Vector((0,z,.006))
F='/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
words('You are cordially invited',.20,.092,F); words('to a reception for',.07,.075,F); words('Time Travellers',-.09,.142,F) 
cols=[(.30,.06,.80),(.55,.24,.95),(.16,.03,.50),(.92,.55,.12),(.80,.10,.45),(.42,.16,.92),(.95,.90,1.0)]
P=[(-1.75,1.3,3.25,.62),(-.55,1.7,3.95,.70),(.75,1.35,3.45,.64),(1.85,1.75,4.15,.72),(-2.35,1.9,4.45,.66),(.15,2.2,5.05,.72),(1.45,2.1,5.35,.66),(-1.25,2.2,5.35,.70),(2.6,1.5,3.05,.58),(-.55,1.15,2.55,.50)]
for i,(x,y,z,R) in enumerate(P):
    m=mat('b%d'%i,cols[i%len(cols)],0,.16,coat=1); o=sphere((x,y,z),R,m,(1,1,1.2)); cyl((x,y,z-R*1.2-.05),(x,y,z-R*1.2+.03),.055,m,.004,24,.02)
    a=(x*.22+.9,.55,.0); n=14; pts=[]
    for j in range(n+1): t=j/n; pts.append((x+(a[0]-x)*t+.10*math.sin(t*5+i),y+(a[1]-y)*t,(z-R*1.2-.05)*(1-t)**1.25+a[2]*t))
    for j in range(n): cyl(pts[j],pts[j+1],.006,cloth,0,8)
sphere((.9,.55,.09),.14,gold)
cam((.05,-8.4,1.95),(.05,0,2.22),lens=48); c=bpy.context.object.data; c.dof.use_dof=True; c.dof.focus_distance=8.0; c.dof.aperture_fstop=2.0
area((-5,-4,6.5),(0,0,1.6),3,760,(1,.90,.82)); area((5,-2,4.5),(0,.6,2.2),3,420,(.60,.45,1)); area((0,2.9,.8),(0,1,2.4),4,130,(1,.55,.75)); render(out)
