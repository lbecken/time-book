"""A generic split-flap bedside clock showing 6:00 (or the given time). usage: python flipclock.py out.png scale samples [6:01]"""
import sys,os,math; sys.path.insert(0,os.path.dirname(__file__)); from common import *
out=sys.argv[1]; k=float(sys.argv[2]); smp=int(sys.argv[3]); tm=sys.argv[4] if len(sys.argv)>4 else "6:00"; s=reset(smp,int(3000*k),int(1800*k),False); world((.05,.07,.13),.55); s.view_settings.exposure=.25
case=mat('case',(.80,.70,.54),0,.34,.03,60,coat=.4); flap=mat('flap',(.012,.012,.014),0,.42,.08,90); dig=mat('dig',(.94,.9,.8),0,.5,emit=.55); trim=mat('trim',(.75,.72,.66),1,.25); amber=mat('am',(1,.42,.08),0,.4,emit=5); wood=mat('wood',(.20,.095,.04),0,.42,.25,4,(.09,.04,.018),coat=.25)
box((0,0,-.06),(26,7,.12),wood,.02)
W,H,D=3.7,1.62,1.35
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,H/2+.05)); o=bpy.context.object; o.scale=(W,D,H); bpy.ops.object.transform_apply(location=False,rotation=False); add(o,case,.2,True,10)
box((0,-D/2-.005,H/2+.05),(W-.32,.06,H-.34),mat('in',(.004,.004,.005),0,.6),.05)
for x,t in((-1.12,'6'),(.52,'0'),(1.16,'0')): pass
font=None
import glob
for c in ('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',)+tuple(glob.glob(os.path.dirname(__file__)+'/../fonts/Archivo-86-800-latin.ttf')):
    if os.path.exists(c): font=bpy.data.fonts.load(c)
def digit(x,t,w=.62):
    zc=H/2+.05; hh=.46; y=-D/2-.05
    box((x,y,zc+hh/2+.008),(w,.03,hh),flap,.012); box((x,y+.012,zc-hh/2-.008),(w,.03,hh),flap,.012)
    bpy.ops.object.text_add(location=(x,y-.0155,zc),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.body=t; o.data.font=font; o.data.size=1.0; o.data.align_x='CENTER'; o.data.align_y='CENTER'; o.data.extrude=.0006; o.data.materials.append(dig); o.scale=(1,.98,1)
    box((x,y-.0168,zc),(w,.0012,.011),mat('gap',(0,0,0),0,1),0)
    for sx in(-1,1): cyl((x+sx*(w/2+.018),y,zc-.05),(x+sx*(w/2+.018),y,zc+.05),.014,trim)
digit(-.92,tm[0],.74); digit(.34,tm[2]); digit(1.04,tm[3])
for z in(-.13,.13): sphere((-.27,-D/2-.05,H/2+.05+z),.04,amber,(1,.5,1))
box((0,-.1,H+.12),(1.5,.34,.07),trim,.03)
for sx in(-1,1): cyl((sx*1.4,-.35,0),(sx*1.4,-.35,.1),.12,case)
cam((1.0,-10.2,2.25),(-1.72,0,1.02),lens=46.5); bpy.context.object.data.dof.use_dof=True; bpy.context.object.data.dof.focus_distance=8.6; bpy.context.object.data.dof.aperture_fstop=1.2
area((7,-3.2,3.6),(0,0,.6),1.5,900,(1,.50,.22)); area((-5,-5,4),(0,0,.5),4,130,(.35,.5,1)); area((3.5,2.9,.6),(1,3.6,2.4),2.2,150,(1,.36,.16))
box((0,3.6,2),(30,.1,10),mat('wall',(.06,.08,.13),0,.9),0); render(out)
