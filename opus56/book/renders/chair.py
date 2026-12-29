"""An empty chair on rails: the time machine without a passenger. usage: python chair.py out.png scale samples"""
import sys,os,math,random; sys.path.insert(0,os.path.dirname(__file__)); from common import *
out=sys.argv[1]; k=float(sys.argv[2]); smp=int(sys.argv[3]); s=reset(smp,int(4000*k),int(2400*k),True); world((.020,.012,.062),.8); s.view_settings.exposure=.15
velvet=mat('velvet',(.20,.045,.62),0,.55,.10,90,(.13,.02,.44)); wood=mat('wood',(.085,.032,.014),0,.30,.12,14,(.045,.016,.008),coat=.6); brass=mat('brass',(.86,.60,.25),1,.24); steel=mat('steel',(.42,.44,.52),1,.26,.05,30); tie=mat('tie',(.030,.020,.018),0,.75,.4,9); floor=mat('floor',(.016,.013,.038),0,.34,.25,3.5); bulb=mat('bulb',(1,.62,.26),0,.3,emit=55)
box((0,40,-.33),(260,200,.2),floor,0)
# rails run away along +y and bend a little to the left
def cx(y): return .0105*max(y,0)**2 if y<30 else 9.45+.63*(y-30)
G=.62; N=90; ys=[-9+i*.75 for i in range(N)]
for y in ys:
    a=math.atan(2*.0105*min(max(y,0),30)); box((cx(y),y,-.17),(1.95,.27,.13),tie,.02,(0,0,-a))
for sx in(-1,1):
    vs=[]; fs=[]; Y=[-9+i*.4 for i in range(170)]
    for y in Y:
        x=cx(y)+sx*G
        for dx,z in((-.05,-.11),(.05,-.11),(.05,.03),(-.05,.03)): vs.append((x+dx,y,z))
    for i in range(len(Y)-1):
        for j in range(4): fs.append((i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j))
    mesh('rail',vs,fs,steel,bev=.01)
# truck
for sx in(-1,1):
    for y in(-.62,.62): cyl((sx*(G-.05),y,.19),(sx*(G+.05),y,.19),.19,brass,.02); cyl((sx*(G+.05),y,.19),(sx*(G+.09),y,.19),.06,steel,.01)
for y in(-.62,.62): cyl((-G,y,.19),(G,y,.19),.035,steel)
box((0,0,.38),(1.24,1.72,.10),wood,.03); box((0,-.86,.38),(1.30,.05,.13),brass,.01); box((0,.86,.38),(1.30,.05,.13),brass,.01)
# chair, facing the camera side (-y)
z=.43
for sx in(-1,1):
    cyl((sx*.40,-.38,z),(sx*.36,-.36,z+.36),.035,wood,.006,32,.052); cyl((sx*.38,.44,z),(sx*.36,.36,z+.36),.035,wood,.006,32,.05)
box((0,0,z+.42),(.92,.90,.13),wood,.03); box((0,-.02,z+.56),(.84,.82,.20),velvet,.085)
box((0,.43,z+1.16),(.92,.13,1.22),wood,.06,(-.12,0,0)); box((0,.365,z+1.17),(.76,.13,1.02),velvet,.06,(-.12,0,0))
for i in range(3):
    for j in range(4):
        x=(i-1)*.22; zz=z+.84+j*.22; sphere((x,.302+ (zz-z-1.17)*.12,zz),.017,brass,(1,.6,1))
cyl((-.50,.52,z+1.80),(.50,.52,z+1.80),.06,wood,.02)
for sx in(-1,1):
    sphere((sx*.50,.52,z+1.80),.085,brass); box((sx*.47,.02,z+.86),(.11,.86,.07),wood,.03); box((sx*.47,.0,z+.915),(.12,.60,.06),velvet,.028); cyl((sx*.46,-.36,z+.46),(sx*.47,-.38,z+.84),.032,wood,.006); sphere((sx*.47,-.42,z+.87),.062,wood)
# lever and lamp
cyl((.66,-.42,.43),(.66,-.60,1.26),.022,brass); sphere((.66,-.62,1.32),.065,mat('knob',(.85,.05,.10),0,.2,coat=1))
cyl((-.60,-.78,.43),(-.60,-.78,1.42),.024,brass); cyl((-.60,-.78,1.40),(-.60,-.78,1.45),.085,brass,.01); sphere((-.60,-.78,1.585),.115,bulb); torus((-.60,-.78,1.60),.17,.011,brass); torus((-.60,-.78,1.60),.17,.011,brass,(math.pi/2,0,0))
bpy.ops.object.light_add(type='POINT',location=(-.60,-.78,1.585)); o=bpy.context.object; o.data.energy=130; o.data.color=(1,.62,.28); o.data.shadow_soft_size=.12
# far light where the rails end
for i,(y,e) in enumerate(((26,2200),(44,5200))): area((cx(y),y,2.5+i*2),(0,0,1),4+i*4,e,(.55,.38,1))
sphere((cx(58),58,1.5),1.7,mat('far',(.84,.76,1),0,.5,emit=22))
cam((-2.2,-7.6,2.0),(1.75,0,1.08),lens=43); c=bpy.context.object.data; c.dof.use_dof=True; c.dof.focus_distance=7.7; c.dof.aperture_fstop=1.8
area((4.5,-3.5,5.2),(0,0,1),3,260,(.62,.50,1)); area((-4,2.5,4.4),(0,0,1.2),2,420,(.45,.30,1)); render(out)

import numpy as np; from PIL import Image, ImageFilter
im=Image.open(out).convert('RGBA'); W,H=im.size; r=np.random.default_rng(12); y=np.linspace(0,1,H)[:,None]; hz=.34
t=np.clip(y/hz,0,1); g=np.stack([t**2.2*70+10,t**2.2*44+8,t**1.7*140+30],2)*np.ones((1,W,1)); X=np.linspace(0,1,W)[None]; gl=np.exp(-((X-.60)/.20)**2-((y-hz)/.13)**2)[...,None]; g=g+gl*np.array([120,96,170])
n=2600; sx=(r.random(n)*W).astype(int); sy=(r.random(n)*H*hz).astype(int); m=(r.pareto(1.6,n)*34+26).clip(0,235)*(1-.8*(sy/(H*hz))**2); st=np.zeros((H,W)); st[sy,sx]=m; big=m>120
st2=np.asarray(Image.fromarray(st.astype('uint8')).filter(ImageFilter.GaussianBlur(W/3600))).astype(float)*3+st*.6; g=g+st2[...,None]; bg=Image.fromarray(g.clip(0,255).astype('uint8')).convert('RGBA'); bg.alpha_composite(im); bg.convert('RGB').save(out.rsplit('.',1)[0]+'.jpg',quality=92)
