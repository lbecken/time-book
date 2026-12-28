"""The young Earth and its close Moon, about 4.45 billion years ago. usage: python youngearth.py out.png scale samples (transparent sky; stars are added by tools/place2.py)"""
import sys,os,math; sys.path.insert(0,os.path.dirname(__file__)); from common import *
out=sys.argv[1]; k=float(sys.argv[2]); smp=int(sys.argv[3]); s=reset(smp,int(2500*k),int(3000*k),True); world((.02,.03,.06),.25); s.view_settings.exposure=.1
def lava(name,vscale,width,hot,crust,seed,sea=.9):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; L=n.links.new; N=n.nodes.new; b=n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.85
    tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Location'].default_value=(seed,seed*.7,0); L(tc.outputs['Object'],mp.inputs['Vector'])
    no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=vscale*1.1; no.inputs['Detail'].default_value=10; no.inputs['Roughness'].default_value=.62; L(mp.outputs[0],no.inputs['Vector'])
    mx=N('ShaderNodeVectorMath'); mx.operation='MULTIPLY_ADD'; mx.inputs[1].default_value=(.55/vscale*2,)*3; L(no.outputs['Color'],mx.inputs[0]); L(mp.outputs[0],mx.inputs[2])
    vo=N('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=vscale; L(mx.outputs[0],vo.inputs['Vector'])
    big=N('ShaderNodeTexNoise'); big.inputs['Scale'].default_value=1.3; big.inputs['Detail'].default_value=4; L(mp.outputs[0],big.inputs['Vector'])
    r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=0; r.inputs['From Max'].default_value=width; r.inputs['To Min'].default_value=1; r.inputs['To Max'].default_value=0; L(vo.outputs['Distance'],r.inputs['Value'])
    p=N('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=2.2; L(r.outputs[0],p.inputs[0])
    br=N('ShaderNodeMapRange'); br.inputs['From Min'].default_value=.47; br.inputs['From Max'].default_value=.62; L(big.outputs['Fac'],br.inputs['Value'])
    ad=N('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=1.05; ad.inputs[2].default_value=.05; L(br.outputs[0],ad.inputs[0])
    m0=N('ShaderNodeMath'); m0.operation='MULTIPLY'; L(p.outputs[0],m0.inputs[0]); L(ad.outputs[0],m0.inputs[1]); se=N('ShaderNodeTexNoise'); se.inputs['Scale'].default_value=.9; se.inputs['Detail'].default_value=9; se.inputs['Roughness'].default_value=.66; L(mp.outputs[0],se.inputs['Vector']); sm=N('ShaderNodeMapRange'); sm.inputs['From Min'].default_value=.56; sm.inputs['From Max'].default_value=.74; sm.inputs['To Max'].default_value=sea; L(se.outputs['Fac'],sm.inputs['Value']); mu=N('ShaderNodeMath'); mu.operation='MAXIMUM'; L(m0.outputs[0],mu.inputs[0]); L(sm.outputs[0],mu.inputs[1])
    ra=N('ShaderNodeValToRGB'); e=ra.color_ramp.elements; e[0].color=(.35,.01,0,1); e[1].color=(1,.62,.16,1); q=e.new(.45); q.color=(1,.13,.01,1); L(mu.outputs[0],ra.inputs['Fac']); L(ra.outputs[0],b.inputs['Emission Color'])
    st=N('ShaderNodeMath'); st.operation='MULTIPLY'; st.inputs[1].default_value=hot; L(mu.outputs[0],st.inputs[0]); L(st.outputs[0],b.inputs['Emission Strength'])
    cr=N('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(*[c*.35 for c in crust],1); cr.color_ramp.elements[1].color=(*crust,1); L(no.outputs['Fac'],cr.inputs['Fac']); L(cr.outputs[0],b.inputs['Base Color'])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.05; hm=N('ShaderNodeMath'); hm.operation='SUBTRACT'; L(no.outputs['Fac'],hm.inputs[0]); L(p.outputs[0],hm.inputs[1]); L(hm.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def ball(c,r,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=r,location=c); return add(bpy.context.object,m,0,True)
E=ball((0,0,0),3,lava('earth',3.3,.075,4.2,(.15,.115,.10),3.7))
M=ball((3.55,2.0,5.0),.78,lava('moon',3.6,.05,1.3,(.40,.36,.33),9.1,.35))
area((-9,-5,7),(0,0,0),2.5,2600,(1,.93,.82)); cam((1.5,-12.3,2.1),(1.5,0,2.1),lens=52); render(out)
