"""Shared Blender helpers for the book's own illustrations (Cycles, CPU)."""
import bpy, math, sys, time, bmesh
from mathutils import Vector
def reset(samples=64, w=1200, h=1200, transparent=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'
    s.cycles.samples=samples; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.use_adaptive_sampling=True
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=transparent; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True; return s
def world(c=(1,1,1),k=.6):
    b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=k
def mat(name,col,metal=0,rough=.5,bump=0,scale=20,mix=None,emit=0,trans=0,ior=1.45,coat=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['IOR'].default_value=ior
    b.inputs['Transmission Weight'].default_value=trans; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=emit
    if bump or mix:
        tc=n.nodes.new('ShaderNodeTexCoord'); t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=8; n.links.new(tc.outputs['Object'],t.inputs['Vector'])
        if bump: bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02; n.links.new(t.outputs['Fac'],bp.inputs['Height']); n.links.new(bp.outputs['Normal'],b.inputs['Normal'])
        if mix:
            r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=(*mix,1); r.color_ramp.elements[1].color=(*col,1)
            n.links.new(t.outputs['Fac'],r.inputs['Fac']); n.links.new(r.outputs['Color'],b.inputs['Base Color'])
    return m
def add(o,m,bev=0,smooth=False,seg=2):
    o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=.6
    if bev or smooth:
        try: w=o.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=True
        except Exception: pass
    return o
def box(c,s,m,bev=.01,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False); return add(o,m,bev)
def cyl(a,b,r,m,bev=.006,v=48,r2=None):
    a,b=Vector(a),Vector(b); d=b-a
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=d.length,location=(a+b)/2); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return add(o,m,bev)
def sphere(c,r,m,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=c); o=bpy.context.object; o.scale=s; return add(o,m,0,True)
def torus(c,R,r,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=20,location=c,rotation=rot); return add(bpy.context.object,m,0,True)
def mesh(name,verts,faces,m,loc=(0,0,0),rot=(0,0,0),bev=.006):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update(); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return add(o,m,bev)
def ring(profile_outer,ri,th,m,loc,rot,bev=.006):
    """extruded toothed ring; axis = local z"""
    N=len(profile_outer); V=[]; F=[]
    for z in(-th/2,th/2):
        for (r,a) in profile_outer: V.append((r*math.cos(a),r*math.sin(a),z))
        for (r,a) in profile_outer: V.append((ri*math.cos(a),ri*math.sin(a),z))
    for i in range(N):
        j=(i+1)%N; F+=[(i,j,N+j,N+i),(2*N+i,3*N+i,3*N+j,2*N+j),(i,2*N+i,2*N+j,j),(N+i,N+j,3*N+j,3*N+i)]
    return mesh('gear',V,F,m,loc,rot,bev)
def gear(loc,R,n,th,m,rot=(0,math.pi/2,0),spokes=4,td=.09,rim=.16,hub=.14,phase=0,bev=.006):
    prof=[]; p=2*math.pi/n
    for i in range(n):
        for f,r in((0,R-td),(.18,R-td),(.3,R),(.52,R),(.64,R-td),(.82,R-td)): prof.append((r,phase+(i+f)*p))
    o=ring(prof,R-td-rim,th,m,loc,rot,bev); from mathutils import Euler
    q=Euler(rot).to_matrix()
    for k in range(spokes):
        a=phase+k*2*math.pi/spokes; d=q@Vector((math.cos(a),math.sin(a),0)); L=R-td-rim*.6
        c=Vector(loc)+d*L/2; bpy.ops.mesh.primitive_cube_add(size=1,location=c); s=bpy.context.object; s.scale=(L,.1,th*.8); bpy.ops.object.transform_apply(location=False,rotation=False); s.rotation_mode='QUATERNION'; s.rotation_quaternion=(q@Euler((0,0,a)).to_matrix()).to_quaternion(); add(s,m,.012)
    ax=q@Vector((0,0,1)); cyl(Vector(loc)-ax*th*.8,Vector(loc)+ax*th*.8,hub,m); return o
def area(loc,target,size,power,col=(1,1,1)):
    bpy.ops.object.light_add(type='AREA',location=loc); o=bpy.context.object; o.data.size=size; o.data.energy=power; o.data.color=col; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,target,lens=60,ortho=None,shift=(0,0)):
    bpy.ops.object.camera_add(location=loc); o=bpy.context.object; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.data.lens=lens
    if ortho: o.data.type='ORTHO'; o.data.ortho_scale=ortho
    o.data.shift_x,o.data.shift_y=shift; bpy.context.scene.camera=o; return o
def project(pts):
    """image-space 0..1 coordinates (origin top left) for label leader lines"""
    from bpy_extras.object_utils import world_to_camera_view as w; s=bpy.context.scene; bpy.context.view_layer.update()
    return {k:(round(w(s,s.camera,Vector(p)).x,4),round(1-w(s,s.camera,Vector(p)).y,4)) for k,p in pts.items()}
def catcher(z,size=30):
    bpy.ops.mesh.primitive_plane_add(size=size,location=(0,0,z)); o=bpy.context.object; o.is_shadow_catcher=True; return o
def render(path):
    s=bpy.context.scene; s.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDERED',path,round(time.time()-t),'s')
