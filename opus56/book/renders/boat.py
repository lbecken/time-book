# A paper boat, folded from a calendar page, on the river.  boat.py out.png scale samples
import sys, math, random, bpy
sys.path.insert(0, 'renders'); from common import *
out, sc, sm = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); W, H = int(5000*sc), int(3000*sc)
reset(sm, W, H, False); random.seed(7)
# calendar page texture
from PIL import Image, ImageDraw, ImageFont
import os
tx = os.path.join(os.path.dirname(os.path.abspath(out)), 'calpage.png'); im = Image.new('RGB', (1600, 1600), (247, 243, 232)); d = ImageDraw.Draw(im)
def F(s):
    f = ImageFont.truetype('fonts/BookSerif.ttf', s) if os.path.exists('fonts/BookSerif.ttf') else ImageFont.load_default(s); return f
for r in range(8):
    for c in range(8):
        n = r*8+c+1; n = (n-1) % 31+1; x, y = c*200, r*200; d.rectangle((x, y, x+200, y+200), outline=(150, 175, 180), width=3); d.text((x+100, y+100), str(n), font=F(96), fill=(200, 60, 40) if c == 6 else (30, 60, 72), anchor='mm')
im.save(tx)
paper = bpy.data.materials.new('paper'); paper.use_nodes = True; nt = paper.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(tx); nt.links.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .75
tr = nt.nodes.new('ShaderNodeBsdfTranslucent'); nt.links.new(t.outputs[0], tr.inputs[0]); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .35; nt.links.new(b.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0])
# classic folded boat: hull = two leaning sides meeting at bow, stern and keel; sail = triangle
L, B_, h = 2.0, .62, .62
bow, st = (L, 0, 1.12), (-L, 0, 1.12); kb, ks = (.95, 0, 0), (-.95, 0, 0)
def quadmesh(name, vs, fs, uv):
    m = bpy.data.meshes.new(name); m.from_pydata(vs, [], fs); m.update(); ul = m.uv_layers.new()
    for p in m.polygons:
        for li in p.loop_indices: v = m.vertices[m.loops[li].vertex_index].co; ul.data[li].uv = uv(v)
    o = bpy.data.objects.new(name, m); bpy.context.collection.objects.link(o); m.materials.append(paper); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .018; s.offset = 0; return o
parts = []
for sgn in (1, -1):
    mid = (0, sgn*B_, h+.06)
    q1 = (.95, sgn*.40, h+.23); q2 = (-.95, sgn*.40, h+.23)
    parts.append(quadmesh('side', [bow, q1, mid, q2, st, ks, kb], [(0, 1, 6), (1, 2, 3, 5, 6), (3, 4, 5)], lambda v: (v.x*.24+.5+.02*sgn, v.z*.30+.08+.3*(sgn > 0))))
    # the fold turned up on the outside
    k = 1.03; parts.append(quadmesh('fold', [(bow[0]*.995, sgn*.012, bow[2]+.0), (q1[0], q1[1]*k+sgn*.02, q1[2]+.02), (0, sgn*(B_*k+.02), h+.08), (q2[0], q2[1]*k+sgn*.02, q2[2]+.02), (st[0]*.995, sgn*.012, st[2]), (-1.2, sgn*.26, .42), (0, sgn*.44, .34), (1.2, sgn*.26, .42)], [(0, 1, 7), (1, 2, 6, 7), (2, 3, 5, 6), (3, 4, 5)], lambda v: (v.x*.24+.31, v.z*.30+.5)))
    parts.append(quadmesh('sail', [(-1.0, sgn*.10, .35), (1.0, sgn*.10, .35), (0, sgn*.015, 1.92)], [(0, 1, 2)], lambda v: (v.x*.24+.46, v.z*.24+.12)))
emp = bpy.data.objects.new('e', None); bpy.context.collection.objects.link(emp)
for o in parts: o.parent = emp
emp.rotation_euler = (math.radians(3), math.radians(-3.5), math.radians(24)); emp.location = (-2.45, .5, -.24)
# river: displaced grid, long waves plus ripples, and rings around the boat
import numpy as np
nx, ny = (900, 700) if sc > .4 else (420, 330); xs = np.linspace(-1, 1, nx); ys = np.concatenate([np.linspace(-9, 14, int(ny*.75)), np.geomspace(14.2, 170, ny-int(ny*.75))]); X, Y = np.meshgrid(xs, ys); rg = np.random.default_rng(3); X = X*(13+np.maximum(0, Y+3)*.95); Z = np.zeros_like(X)
for i in range(46):
    lam = 5.5*(.86**i)+.16; a = math.radians(18)+rg.normal(0, .42); k = 2*math.pi/lam; Z += .0105*lam**.95*np.sin(k*(X*math.cos(a)+Y*math.sin(a))+rg.uniform(0, 6.28))*np.exp(-np.maximum(0, Y-10)/70)
R = np.hypot((X+2.55)*.75, Y-.5); Z += .035*np.sin(R*7.5)*np.exp(-np.abs(R-1.7)/1.5)*(R > .7)
m = bpy.data.meshes.new('w'); n1 = len(xs); vs = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1); idx = np.arange(n1*len(ys)).reshape(len(ys), n1); fs = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4); m.from_pydata(vs.tolist(), [], fs.tolist()); m.shade_smooth(); wo = bpy.data.objects.new('w', m); bpy.context.collection.objects.link(wo); wat = mat('water', (.004, .075, .088), 0, .045, coat=.6); m.materials.append(wat)
# sky: teal dusk with a warm horizon
w = bpy.context.scene.world or bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); O = nt.nodes.new('ShaderNodeOutputWorld'); BG = nt.nodes.new('ShaderNodeBackground'); TC = nt.nodes.new('ShaderNodeTexCoord'); SP = nt.nodes.new('ShaderNodeSeparateXYZ'); CR = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(TC.outputs['Generated'], SP.inputs[0]); nt.links.new(SP.outputs['Z'], CR.inputs[0]); nt.links.new(CR.outputs[0], BG.inputs[0]); nt.links.new(BG.outputs[0], O.inputs[0]); e = CR.color_ramp.elements
e[0].position = 0; e[0].color = (1.0, .52, .22, 1); e[1].position = 1; e[1].color = (.003, .02, .035, 1)
for p, c in ((.018, (.95, .56, .27, 1)), (.06, (.42, .45, .36, 1)), (.13, (.07, .27, .29, 1)), (.30, (.008, .085, .11, 1))): q = e.new(p); q.color = c
BG.inputs[1].default_value = .72
area((-9, -5, 6), (-3, 0, .6), 3, 1250, (.86, .95, 1)).visible_glossy = False; sphere((23, 160, 7.2), 4.6, mat('sun', (1, .50, .16), emit=9)); area((-1, 7, 2.6), (-2.6, .5, .7), 1.2, 160, (1, .62, .32)).visible_glossy = False
cam((-.15, -8.6, 2.5), (.05, 3, .62), 34.5); render(out)
