"""tare — herramientas de Blender para los mockups (se importa desde Blender 5.2).
import sys; sys.path.append(r'D:\\Desktop\\Claude\\tare\\08_scripts'); import tare_bl as T"""
import bpy, bmesh, math, os
from mathutils import Vector

R = r'D:\Desktop\Claude\tare'
mm = 0.001
PW, PH, PD = 71.5 * mm, 147.0 * mm, 7.9 * mm

def hx(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

PAPER, INK, GRAPHITE, FOG, READOUT = '#F4F3EF', '#0F0F0F', '#5E5E5A', '#DCDBD5', '#FF5A36'

def sc(): return bpy.context.window_manager.windows[0].scene

def mat(name, col, metal=0.0, rough=0.4, coat=0.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat
    return m

def rounded_box(name, wd, ht, dp, rc, rb, seg=16, coll=None):
    me = bpy.data.meshes.new(name); ob = bpy.data.objects.new(name, me)
    (coll or sc().collection).objects.link(ob)
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * wd, v.co.y * ht, v.co.z * dp))
    bm.to_mesh(me); bm.free()
    att = me.attributes.new('bevel_weight_edge', 'FLOAT', 'EDGE')
    for e in me.edges:
        a, b = me.vertices[e.vertices[0]].co, me.vertices[e.vertices[1]].co
        att.data[e.index].value = 1.0 if abs(a.z - b.z) > 1e-7 else 0.0
    m1 = ob.modifiers.new('esquinas', 'BEVEL'); m1.limit_method = 'WEIGHT'; m1.width = rc; m1.segments = seg
    if rb > 0:
        m2 = ob.modifiers.new('filo', 'BEVEL'); m2.limit_method = 'ANGLE'; m2.width = rb; m2.segments = 5
    for p in me.polygons: p.use_smooth = True
    return ob

def screen_mat(screen):
    name = 'scr_' + screen
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Roughness'].default_value = 0.05
    b.inputs['Coat Weight'].default_value = 0.06; b.inputs['Coat Roughness'].default_value = 0.35
    b.inputs['Specular IOR Level'].default_value = 0.0
    tc = nt.nodes.new('ShaderNodeTexCoord'); tx = nt.nodes.new('ShaderNodeTexImage')
    tx.image = bpy.data.images.load(R + rf'\02_app\pantallas\{screen}.png', check_existing=True); tx.interpolation = 'Cubic'
    nt.links.new(tc.outputs['Generated'], tx.inputs['Vector'])
    nt.links.new(tx.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.35
    return m

def phone(name, color='paper', screen='today', loc=(0, 0, 0), rot=(0, 0, 0)):
    """Celular genérico (sin marca). Origen en el centro del cuerpo; pantalla mira a +Z."""
    if name in bpy.data.objects: return bpy.data.objects[name]
    s = sc()
    tit = mat('marco_paper', hx('#CFCCC4'), 1.0, 0.32) if color == 'paper' else mat('marco_ink', hx('#1A1A1A'), 1.0, 0.38)
    back_m = mat('dorso_paper', hx('#E9E7E1'), 0.0, 0.55, 0.6) if color == 'paper' else mat('dorso_ink', hx('#141414'), 0.0, 0.5, 0.6)
    black = mat('negro_vidrio', (0.003, 0.003, 0.003), 0.0, 0.08, 1.0)
    lens = mat('lente', (0.01, 0.01, 0.012), 0.0, 0.05, 1.0)
    root = bpy.data.objects.new(name, None); s.collection.objects.link(root); root.empty_display_size = 0.05
    def add(o, m): o.data.materials.append(m); o.parent = root; return o
    add(rounded_box(name + '_cuerpo', PW, PH, PD, 10.5 * mm, 1.6 * mm), tit)
    o = add(rounded_box(name + '_dorso', PW - 1.2 * mm, PH - 1.2 * mm, 0.4 * mm, 9.9 * mm, 0), back_m); o.location.z = -PD / 2 - 0.05 * mm
    o = add(rounded_box(name + '_frente', PW - 1.0 * mm, PH - 1.0 * mm, 0.5 * mm, 9.9 * mm, 0), black); o.location.z = PD / 2 + 0.02 * mm
    o = add(rounded_box(name + '_pantalla', PW - 4.4 * mm, PH - 4.4 * mm, 0.2 * mm, 8.4 * mm, 0), screen_mat(screen)); o.location.z = PD / 2 + 0.18 * mm
    o = add(rounded_box(name + '_isla', 19 * mm, 5.6 * mm, 0.2 * mm, 2.79 * mm, 0), black); o.location = (0, PH / 2 - 7.0 * mm, PD / 2 + 0.32 * mm)
    for (x, y, h) in ((PW / 2 + 0.35 * mm, 22 * mm, 16 * mm), (-PW / 2 - 0.35 * mm, 30 * mm, 9 * mm), (-PW / 2 - 0.35 * mm, 15 * mm, 9 * mm), (-PW / 2 - 0.35 * mm, 0, 9 * mm)):
        o = add(rounded_box(name + '_boton', 1.0 * mm, h, 2.6 * mm, 0.45 * mm, 0), tit); o.location = (x, y, 0)
    cx, cy = -PW / 2 + 20 * mm, PH / 2 - 20 * mm
    o = add(rounded_box(name + '_modcam', 30 * mm, 30 * mm, 1.4 * mm, 7 * mm, 0.5 * mm), back_m); o.location = (cx, cy, -PD / 2 - 0.8 * mm)
    for (dx, dy) in ((-6.5 * mm, 6.5 * mm), (6.5 * mm, -6.5 * mm)):
        me = bpy.data.meshes.new(name + '_lente'); bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=5.6 * mm, radius2=5.6 * mm, depth=1.6 * mm); bm.to_mesh(me); bm.free()
        for p in me.polygons: p.use_smooth = True
        l = bpy.data.objects.new(name + '_lente', me); s.collection.objects.link(l)
        l.location = (cx + dx, cy + dy, -PD / 2 - 1.4 * mm); add(l, lens)
    root.location = loc; root.rotation_euler = rot
    return root

def set_screen(root, screen):
    for c in root.children:
        if c.name.endswith('_pantalla'): c.data.materials[0] = screen_mat(screen)

def show(root, vis=True):
    root.hide_render = not vis; root.hide_viewport = not vis
    for c in root.children_recursive: c.hide_render = not vis; c.hide_viewport = not vis

def look(cam, target, loc=None):
    if loc: cam.location = loc
    cam.rotation_euler = (Vector(target) - cam.location).to_track_quat('-Z', 'Y').to_euler()

def render(nombre, pct=100, samples=128):
    s = sc(); s.cycles.samples = samples; s.render.resolution_percentage = pct
    s.render.image_settings.media_type = 'IMAGE'; s.render.image_settings.file_format = 'PNG'
    s.render.filepath = R + rf'\03_mockups\render\{nombre}.png'
    w = bpy.context.window_manager.windows[0]
    with bpy.context.temp_override(window=w, scene=s):
        bpy.ops.render.render(write_still=True)
    return s.render.filepath

def save():
    w = bpy.context.window_manager.windows[0]
    with bpy.context.temp_override(window=w, scene=sc()):
        bpy.ops.wm.save_mainfile()
