"""Tripo GLB (hàng triệu tam giác) -> bản nhẹ để đứng tĩnh ở màn mở đầu.
Dùng: Blender -b -P tripo_nhe.py -- <vao.glb> <ra.glb> [so_tam_giac=60000] [anh=2048]
Giữ ảnh màu gốc (thu nhỏ), bỏ ảnh pháp tuyến / độ nhám để file gọn."""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]
VAO, RA = a[0], a[1]
NT = int(a[2]) if len(a) > 2 else 60000
AT = int(a[3]) if len(a) > 3 else 2048
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=VAO)
ms = [o for o in bpy.context.scene.objects if o.type == 'MESH']
for o in bpy.context.scene.objects:
    o.select_set(o in ms)
bpy.context.view_layer.objects.active = ms[0]
if len(ms) > 1:
    bpy.ops.object.join()
ob = bpy.context.object
tris = sum(len(p.vertices) - 2 for p in ob.data.polygons)
mod = ob.modifiers.new('giam', 'DECIMATE')
mod.ratio = min(1.0, NT / max(tris, 1))
mod.use_collapse_triangulate = True
bpy.ops.object.modifier_apply(modifier=mod.name)
print('TAM_GIAC', tris, '->', len(ob.data.polygons))
for m in bpy.data.materials:
    if not m.use_nodes:
        continue
    nt = m.node_tree
    bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if bsdf is None:
        continue
    for name in ('Normal', 'Metallic', 'Roughness'):
        for l in list(bsdf.inputs[name].links):
            nt.links.remove(l)
    bsdf.inputs['Metallic'].default_value = 0.0
    bsdf.inputs['Roughness'].default_value = 0.8
for img in bpy.data.images:
    if img.size[0] > AT:
        img.scale(AT, AT)
bpy.ops.export_scene.gltf(filepath=RA, export_format='GLB', export_image_format='JPEG', export_jpeg_quality=88,
                          use_selection=False, export_animations=False, export_normals=True, export_apply=True)
print('XONG', RA)
