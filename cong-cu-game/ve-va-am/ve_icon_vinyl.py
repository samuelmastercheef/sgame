# Vẽ biểu tượng giao diện kiểu đồ chơi vinyl (Pop Mart chibi) bằng khối thủ tục trong Blender.
# Chạy:  Blender -b -P cong-cu/ve_icon_vinyl.py -- <thư mục ra> [tên1,tên2,...] [co=512]
# Mỗi biểu tượng: các khối tròn mềm (remesh voxel + làm mịn hoặc subsurf), chất vinyl bóng nhẹ,
# 3 đèn (chính trái-trên, phụ, viền), máy quay trực giao nhìn chéo 3/4, nền trong suốt.
import bpy, bmesh, math, sys, os
from mathutils import Vector, Euler

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/icon"
CHI = argv[1].split(",") if len(argv) > 1 and argv[1] not in ("", "all") else None
CO = 512
for a in argv[2:]:
    if a.startswith("co="):
        CO = int(a[3:])
os.makedirs(OUT, exist_ok=True)

def hexc(h, a=1.0):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    return (*lin, a)

# Bảng màu: đất Lạc Việt, đậm hơn cảnh ~20% (biểu tượng đứng cạnh nhân vật, không phải nền).
P = {
    "kem": "#f4e6c8", "dat_nung": "#c4412b", "son_mai": "#b8261c", "ngoc": "#22a396",
    "la": "#62a83c", "go": "#8a5a35", "rom": "#e2b660", "dong": "#dba236",
    "dong_dam": "#a86e1e", "trang": "#fbf6ea", "den": "#3a2414", "hong": "#f08a7a",
    "troi": "#7cc0e8", "vang": "#ffd042",
}

_mats = {}
def mat(name, metal=0.0, rough=0.38, coat=0.45):
    key = (name, metal, rough, coat)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(f"{name}_{metal}_{rough}")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexc(P.get(name, name))
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    for k, v in (("Coat Weight", coat), ("Coat Roughness", 0.12), ("Specular IOR Level", 0.55)):
        if k in b.inputs:
            b.inputs[k].default_value = v
    _mats[key] = m
    return m

BRONZE = dict(metal=0.35, rough=0.34, coat=0.3)

def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()

def finish(o, m, sub=2, bevel=0.0, remesh=0.0, smooth=0, shade=True):
    o.data.materials.clear()
    o.data.materials.append(m)
    if bevel:
        md = o.modifiers.new("bv", "BEVEL"); md.width = bevel; md.segments = 4; md.limit_method = "ANGLE"
    if remesh:
        md = o.modifiers.new("rm", "REMESH"); md.mode = "VOXEL"; md.voxel_size = remesh; md.use_smooth_shade = True
    if smooth:
        md = o.modifiers.new("sm", "SMOOTH"); md.factor = 0.8; md.iterations = smooth
    if sub:
        md = o.modifiers.new("ss", "SUBSURF"); md.levels = sub; md.render_levels = sub
    if shade:
        for p in o.data.polygons:
            p.use_smooth = True
    return o

def prim(kind, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), **kw):
    ops = {
        "cube": bpy.ops.mesh.primitive_cube_add,
        "sphere": lambda **a: bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, **a),
        "cyl": lambda **a: bpy.ops.mesh.primitive_cylinder_add(vertices=kw.get("verts", 48), **a),
        "cone": lambda **a: bpy.ops.mesh.primitive_cone_add(vertices=kw.get("verts", 48), radius1=1, radius2=kw.get("r2", 0), **a),
        "torus": lambda **a: bpy.ops.mesh.primitive_torus_add(major_segments=64, minor_segments=24,
                                                             major_radius=kw.get("R", 1), minor_radius=kw.get("r", 0.25), **a),
    }
    ops[kind](location=loc, rotation=[math.radians(r) for r in rot])
    o = bpy.context.active_object
    o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return o

def lathe(profile, segs=64, loc=(0, 0, 0), name="lathe"):
    """profile: [(r, z), ...] từ dưới lên; quay quanh trục Z."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    rings = []
    for i in range(segs):
        a = 2 * math.pi * i / segs
        rings.append([bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for r, z in profile])
    for i in range(segs):
        r0, r1 = rings[i], rings[(i + 1) % segs]
        for j in range(len(profile) - 1):
            bm.faces.new((r0[j], r1[j], r1[j + 1], r0[j + 1]))
    # nắp trên / dưới nếu bán kính đầu/cuối > 0
    if profile[0][0] > 1e-4:
        bm.faces.new([rings[i][0] for i in reversed(range(segs))])
    if profile[-1][0] > 1e-4:
        bm.faces.new([rings[i][-1] for i in range(segs)])
    bm.normal_update()
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    o.location = loc
    return o

def poly_prism(pts2d, depth, loc=(0, 0, 0), rot=(0, 0, 0), name="prism"):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bot = [bm.verts.new((x, y, -depth / 2)) for x, y in pts2d]
    top = [bm.verts.new((x, y, depth / 2)) for x, y in pts2d]
    bm.faces.new(list(reversed(bot)))
    bm.faces.new(top)
    n = len(pts2d)
    for i in range(n):
        bm.faces.new((bot[i], bot[(i + 1) % n], top[(i + 1) % n], top[i]))
    bm.normal_update()
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = Euler([math.radians(r) for r in rot])
    return o

def star_pts(n, r_out, r_in, rot=90):
    pts = []
    for i in range(n * 2):
        a = math.radians(rot) + math.pi * i / n
        r = r_out if i % 2 == 0 else r_in
        pts.append((r * math.cos(a), r * math.sin(a)))
    return pts

def union(objs, name="khoi"):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    o = bpy.context.active_object
    o.name = name
    return o

def cut(o, cutter):
    md = o.modifiers.new("cut", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = cutter
    cutter.hide_render = True; cutter.hide_viewport = True
    return o

# ---------------------------------------------------------------- các biểu tượng
def trong_dong():
    """Phiêu Lưu: trống đồng Đông Sơn chibi, mặt trời nổi giữa, 4 tượng cóc nhỏ."""
    body = lathe([(0.0, -0.62), (0.78, -0.62), (0.82, -0.55), (0.70, -0.30), (0.62, 0.05),
                  (0.80, 0.30), (0.90, 0.42), (0.90, 0.48), (0.0, 0.48)], name="trong")
    finish(body, mat("dong", **BRONZE), sub=2)
    band = prim("torus", (0, 0, 0.28), R=0.80, r=0.06)
    band.scale = (1, 1, 0.8); finish(band, mat("dong_dam", **BRONZE), sub=1)
    band2 = prim("torus", (0, 0, -0.45), R=0.76, r=0.05)
    finish(band2, mat("dong_dam", **BRONZE), sub=1)
    star = poly_prism(star_pts(14, 0.5, 0.2), 0.06, (0, 0, 0.5), name="sao")
    finish(star, mat("vang", **BRONZE), sub=0, bevel=0.012)
    ring = prim("torus", (0, 0, 0.49), R=0.66, r=0.035)
    finish(ring, mat("vang", **BRONZE), sub=1)
    boss = prim("sphere", (0, 0, 0.52), (0.14, 0.14, 0.07))
    finish(boss, mat("vang", **BRONZE), sub=1)
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2
        x, y = 0.78 * math.cos(a), 0.78 * math.sin(a)
        frog = prim("sphere", (x, y, 0.56), (0.11, 0.09, 0.075), rot=(0, 0, math.degrees(a)))
        finish(frog, mat("ngoc"), sub=1)
        for s in (-1, 1):
            eye = prim("sphere", (x * 0.97 + s * 0.04 * -math.sin(a), y * 0.97 + s * 0.04 * math.cos(a), 0.62), (0.03, 0.03, 0.03))
            finish(eye, mat("ngoc"), sub=1)
    return dict(az=-25, el=34, size=2.3, z=0.0)

def the_bai():
    """Thẻ bài: ba thẻ dày bo tròn xoè quạt."""
    cols = [("ngoc", -22, -0.42), ("dat_nung", -6, -0.12), ("kem", 12, 0.22)]
    for i, (c, ang, x) in enumerate(cols):
        card = prim("cube", (x, -i * 0.12, 0.0), (0.48, 0.07, 0.66), rot=(0, ang, 0))
        finish(card, mat(c), sub=2, bevel=0.06)
        if c == "kem":
            frame = prim("cube", (x, -i * 0.12 - 0.07, 0.0), (0.40, 0.02, 0.58), rot=(0, ang, 0))
            finish(frame, mat("son_mai"), sub=2, bevel=0.03)
            inner = prim("cube", (x, -i * 0.12 - 0.09, 0.0), (0.33, 0.02, 0.51), rot=(0, ang, 0))
            finish(inner, mat("kem"), sub=2, bevel=0.03)
            st = poly_prism(star_pts(8, 0.24, 0.11), 0.05, (x + 0.0, -i * 0.12 - 0.11, 0.02), rot=(90, ang, 0), name="sao")
            finish(st, mat("dong", **BRONZE), sub=0, bevel=0.012)
            dot = prim("sphere", (x, -i * 0.12 - 0.13, 0.02), (0.07, 0.04, 0.07))
            finish(dot, mat("son_mai"), sub=1)
    return dict(az=-8, el=12, size=2.3, z=0.0)

def mu_tru():
    """Tướng: đầu chibi (mắt to bóng, má hồng) đội mũ trụ đồng có tua đỏ."""
    head = prim("sphere", (0, 0, 0), (0.62, 0.58, 0.56))
    finish(head, mat("#f6cfa6", rough=0.45, coat=0.25), sub=1)
    for s_ in (-1, 1):
        eye = prim("sphere", (s_ * 0.22, -0.5, -0.04), (0.1, 0.06, 0.13))
        finish(eye, mat("den", rough=0.15, coat=0.8), sub=1)
        hl = prim("sphere", (s_ * 0.22 - 0.035, -0.555, 0.02), (0.035, 0.02, 0.035))
        finish(hl, mat("trang", rough=0.2), sub=1)
        ck = prim("sphere", (s_ * 0.36, -0.44, -0.2), (0.09, 0.04, 0.055))
        finish(ck, mat("hong", rough=0.5), sub=1)
    mouth = prim("sphere", (0, -0.555, -0.2), (0.05, 0.02, 0.03))
    finish(mouth, mat("dat_nung", rough=0.4), sub=1)
    dome = lathe([(0.0, 0.08), (0.68, 0.08), (0.7, 0.2), (0.62, 0.44), (0.44, 0.64), (0.22, 0.76), (0.0, 0.79)], name="mu")
    finish(dome, mat("dong", **BRONZE), sub=2)
    brim = prim("torus", (0, 0, 0.1), R=0.7, r=0.075)
    finish(brim, mat("son_mai"), sub=1)
    gem = prim("sphere", (0, -0.62, 0.3), (0.12, 0.06, 0.12))
    finish(gem, mat("ngoc"), sub=1)
    st = poly_prism(star_pts(8, 0.1, 0.05), 0.03, (0, -0.665, 0.3), rot=(90, 0, 0))
    finish(st, mat("vang", **BRONZE), sub=0, bevel=0.008)
    knob = prim("sphere", (0, 0, 0.82), (0.12, 0.12, 0.1))
    finish(knob, mat("vang", **BRONZE), sub=1)
    tassel = lathe([(0.0, 0.84), (0.1, 0.88), (0.22, 1.02), (0.27, 1.14), (0.2, 1.26), (0.0, 1.3)], name="tua")
    finish(tassel, mat("son_mai"), sub=2)
    return dict(az=-18, el=10, size=2.3, z=0.25)

def trung():
    """Thế giới: quả trứng tiên có dải hoa văn, vết nứt hé Con Lạc."""
    egg = lathe([(0.0, -0.78), (0.4, -0.72), (0.62, -0.45), (0.66, -0.1), (0.6, 0.25), (0.45, 0.55), (0.24, 0.76), (0.0, 0.82)], name="trung")
    finish(egg, mat("kem"), sub=2)
    band = lathe([(0.665, -0.2), (0.675, -0.1), (0.665, 0.02)], name="dai")
    band.scale = (1.02, 1.02, 1)
    finish(band, mat("dat_nung"), sub=1, shade=True)
    tri = []
    for i in range(18):
        a = 2 * math.pi * i / 18
        t = prim("cone", (0.66 * math.cos(a), 0.66 * math.sin(a), 0.1), (0.06, 0.06, 0.08), rot=(0, 0, 0), verts=12)
        finish(t, mat("ngoc"), sub=1)
    for i in range(10):
        a = 2 * math.pi * i / 10
        d = prim("sphere", (0.635 * math.cos(a), 0.635 * math.sin(a), -0.32), (0.05, 0.05, 0.05))
        finish(d, mat("dong", **BRONZE), sub=1)
    sp = prim("sphere", (0.18, -0.52, 0.48), (0.08, 0.04, 0.08))
    finish(sp, mat("vang"), sub=1)
    return dict(az=-15, el=14, size=2.1, z=0.0)

def gio_hang():
    """Cửa hàng: thúng tre đầy quà (bánh chưng, quả dưa, trứng)."""
    basket = lathe([(0.0, -0.5), (0.5, -0.5), (0.6, -0.42), (0.74, -0.05), (0.80, 0.12), (0.72, 0.12), (0.66, -0.0), (0.0, -0.0)], name="thung")
    finish(basket, mat("rom"), sub=2)
    for z in (-0.38, -0.22):
        b = prim("torus", (0, 0, z), R=0.62 + (z + 0.38) * 0.35, r=0.035)
        finish(b, mat("go"), sub=1)
    rim = prim("torus", (0, 0, 0.12), R=0.78, r=0.07)
    finish(rim, mat("go"), sub=1)
    handle = prim("torus", (0, 0, 0.12), R=0.62, r=0.07, rot=(90, 0, 10))
    hc = prim("cube", (0, 0, -0.6), (1.2, 1.2, 0.72))
    cut(handle, hc)
    finish(handle, mat("go"), sub=1)
    bc = prim("cube", (-0.18, 0.05, 0.22), (0.3, 0.3, 0.17), rot=(0, 0, 20))
    finish(bc, mat("la"), sub=2, bevel=0.05)
    for rot in (20, 110):
        s = prim("cube", (-0.18, 0.05, 0.22), (0.32, 0.05, 0.18), rot=(0, 0, rot))
        finish(s, mat("kem"), sub=2, bevel=0.02)
    mel = prim("sphere", (0.3, 0.12, 0.24), (0.3, 0.26, 0.24), rot=(0, 0, 30))
    finish(mel, mat("ngoc"), sub=1)
    e = prim("sphere", (0.1, -0.3, 0.16), (0.17, 0.17, 0.21))
    finish(e, mat("trang"), sub=1)
    e2 = prim("sphere", (0.4, -0.2, 0.12), (0.13, 0.13, 0.16), rot=(0, 20, 0))
    finish(e2, mat("hong"), sub=1)
    return dict(az=-18, el=26, size=2.2, z=0.0)

def bat_gao():
    """Gạo: bát men ngọc đầy cơm trắng, đôi đũa."""
    bowl = lathe([(0.0, -0.42), (0.26, -0.42), (0.28, -0.35), (0.5, -0.25), (0.74, 0.05), (0.82, 0.18), (0.74, 0.18), (0.66, 0.06), (0.0, 0.0)], name="bat")
    finish(bowl, mat("ngoc"), sub=2)
    lip = prim("torus", (0, 0, 0.18), R=0.78, r=0.045)
    finish(lip, mat("kem"), sub=1)
    stripe = prim("torus", (0, 0, -0.08), R=0.63, r=0.03)
    finish(stripe, mat("kem"), sub=1)
    rice = prim("sphere", (0, 0, 0.17), (0.7, 0.7, 0.42))
    finish(rice, mat("trang", rough=0.55, coat=0.15), sub=1)
    import random
    rnd = random.Random(4)
    for i in range(70):
        a = rnd.uniform(0, 2 * math.pi); r = math.sqrt(rnd.uniform(0, 1)) * 0.62
        z = 0.17 + 0.42 * math.sqrt(max(0, 1 - (r / 0.7) ** 2))
        g = prim("sphere", (r * math.cos(a), r * math.sin(a), z), (0.07, 0.035, 0.035),
                 rot=(rnd.uniform(0, 180), rnd.uniform(0, 180), rnd.uniform(0, 180)))
        finish(g, mat("trang", rough=0.5, coat=0.2), sub=0)
    for s in (0, 1):
        c = prim("cyl", (0.25 + s * 0.12, 0.1, 0.62), (0.045, 0.045, 0.7), rot=(0, 62 + s * 6, 25), verts=16)
        finish(c, mat("son_mai"), sub=1, bevel=0.02)
    return dict(az=-20, el=30, size=2.2, z=0.1)

def dong_xu():
    """Tiền Đồng: đồng xu dày lỗ vuông, vành nổi."""
    coin = prim("cyl", (0, 0, 0), (0.8, 0.8, 0.14), rot=(90, 0, 0), verts=64)
    hole = prim("cube", (0, 0, 0), (0.2, 0.5, 0.2), rot=(0, 0, 0))
    cut(coin, hole)
    finish(coin, mat("dong", **BRONZE), sub=0, bevel=0.05)
    rim = prim("torus", (0, -0.14, 0), R=0.72, r=0.06, rot=(90, 0, 0))
    finish(rim, mat("vang", **BRONZE), sub=1)
    sq = prim("cube", (0, -0.14, 0), (0.29, 0.05, 0.29))
    sqh = prim("cube", (0, -0.14, 0), (0.2, 0.3, 0.2))
    cut(sq, sqh)
    finish(sq, mat("vang", **BRONZE), sub=0, bevel=0.02)
    for i in range(4):
        a = i * math.pi / 2 + math.pi / 2
        d = prim("sphere", (0.48 * math.cos(a), -0.15, 0.48 * math.sin(a)), (0.09, 0.05, 0.09))
        finish(d, mat("vang", **BRONZE), sub=1)
    return dict(az=-28, el=10, size=2.1, z=0.0)

def banh_rang():
    """Cài đặt: bánh răng đồng tròn mập, mặt trời giữa."""
    parts = [prim("cyl", (0, 0, 0), (0.62, 0.62, 0.2), verts=48)]
    for i in range(8):
        a = 2 * math.pi * i / 8
        parts.append(prim("cube", (0.66 * math.cos(a), 0.66 * math.sin(a), 0), (0.18, 0.16, 0.2), rot=(0, 0, math.degrees(a))))
    g = union(parts, "banh_rang")
    finish(g, mat("dong", **BRONZE), sub=0, remesh=0.025, smooth=6)
    g.rotation_euler = (math.radians(90), 0, 0)
    c = prim("cyl", (0, -0.2, 0), (0.3, 0.3, 0.06), rot=(90, 0, 0), verts=48)
    finish(c, mat("son_mai"), sub=1, bevel=0.03)
    st = poly_prism(star_pts(8, 0.2, 0.09), 0.05, (0, -0.27, 0), rot=(90, 0, 0))
    finish(st, mat("vang", **BRONZE), sub=0, bevel=0.012)
    return dict(az=-25, el=18, size=2.3, z=0.0)

def ngoi_sao():
    """Sao: ngôi sao năm cánh phồng như gối."""
    s = poly_prism(star_pts(5, 0.85, 0.42), 0.36, name="sao")
    s.rotation_euler = (math.radians(90), 0, 0)
    finish(s, mat("vang", metal=0.1, rough=0.3, coat=0.5), sub=0, remesh=0.03, smooth=12)
    return dict(az=-18, el=10, size=2.1, z=0.0)

def o_khoa():
    """Khoá: ổ khoá đất nung mập, quai đồng."""
    body = prim("cube", (0, 0, -0.18), (0.55, 0.3, 0.45))
    finish(body, mat("dat_nung"), sub=2, bevel=0.14)
    sh = prim("torus", (0, 0, 0.27), R=0.34, r=0.1, rot=(90, 0, 0))
    hc = prim("cube", (0, 0, -0.5), (1, 1, 0.75))
    cut(sh, hc)
    finish(sh, mat("dong", **BRONZE), sub=1)
    for s in (-1, 1):
        leg = prim("cyl", (s * 0.34, 0, 0.18), (0.1, 0.1, 0.12), verts=24)
        finish(leg, mat("dong", **BRONZE), sub=1)
    kh = prim("cyl", (0, -0.31, -0.12), (0.09, 0.09, 0.04), rot=(90, 0, 0), verts=24)
    finish(kh, mat("den"), sub=1)
    k2 = prim("cube", (0, -0.31, -0.25), (0.04, 0.04, 0.1))
    finish(k2, mat("den"), sub=1, bevel=0.02)
    ring = prim("torus", (0, -0.3, -0.18), R=0.4, r=0.03, rot=(90, 0, 0))
    ring.scale = (1.0, 1, 0.82)
    finish(ring, mat("dong", **BRONZE), sub=1)
    return dict(az=-22, el=14, size=2.1, z=0.0)

def ngon_giao():
    """Tự đánh: ngọn giáo Gióng mập (cán tre đốt to, lưỡi đồng hình lá, tua đỏ)."""
    shaft = prim("cyl", (0, 0, -0.3), (0.12, 0.12, 0.8), verts=32)
    finish(shaft, mat("rom"), sub=1, bevel=0.04)
    for z in (-0.85, -0.5, -0.15):
        k = prim("torus", (0, 0, z), R=0.125, r=0.05)
        finish(k, mat("go"), sub=1)
    butt = prim("sphere", (0, 0, -1.12), (0.15, 0.15, 0.12))
    finish(butt, mat("dong", **BRONZE), sub=1)
    blade = lathe([(0.0, 0.5), (0.26, 0.6), (0.44, 0.85), (0.42, 1.12), (0.26, 1.4), (0.0, 1.62)], segs=48, name="luoi")
    blade.scale = (1, 0.42, 1)
    finish(blade, mat("dong", **BRONZE), sub=2)
    ridge = prim("cyl", (0, -0.17, 1.05), (0.05, 0.05, 0.45), verts=16)
    finish(ridge, mat("vang", **BRONZE), sub=1, bevel=0.02)
    col = prim("cyl", (0, 0, 0.5), (0.19, 0.19, 0.08), verts=32)
    finish(col, mat("vang", **BRONZE), sub=1, bevel=0.03)
    tas = lathe([(0.0, 0.48), (0.16, 0.46), (0.24, 0.32), (0.25, 0.22), (0.0, 0.18)], name="tua")
    finish(tas, mat("son_mai"), sub=2)
    for o in bpy.context.scene.objects:
        if o.type == "MESH":
            o.location.rotate(Euler((0, math.radians(-35), 0)))
            o.rotation_euler.rotate(Euler((0, math.radians(-35), 0)))
    return dict(az=-10, el=10, size=2.9, z=0.2, x=0.05)

def bao_thoc():
    """Tự lượm: bao thóc buộc dây, vài hạt thóc vàng tràn ra."""
    sack = lathe([(0.0, -0.6), (0.48, -0.58), (0.64, -0.35), (0.66, 0.0), (0.52, 0.3), (0.26, 0.46), (0.2, 0.5),
                  (0.32, 0.62), (0.34, 0.72), (0.0, 0.7)], name="bao")
    finish(sack, mat("kem", rough=0.5, coat=0.2), sub=2)
    tie = prim("torus", (0, 0, 0.48), R=0.22, r=0.06)
    finish(tie, mat("son_mai"), sub=1)
    patch = prim("sphere", (0, -0.6, -0.08), (0.24, 0.06, 0.24))
    finish(patch, mat("dat_nung"), sub=1)
    import random
    rnd = random.Random(7)
    for i in range(9):
        x = rnd.uniform(-0.7, 0.7); y = rnd.uniform(-0.8, -0.45)
        g = prim("sphere", (x, y, -0.58), (0.09, 0.05, 0.05), rot=(0, 0, rnd.uniform(0, 180)))
        finish(g, mat("vang", rough=0.35), sub=1)
    return dict(az=-18, el=24, size=2.2, z=0.0)

ICONS = {
    "phieu_luu": trong_dong, "the_bai": the_bai, "tuong": mu_tru, "the_gioi": trung,
    "cua_hang": gio_hang, "gao": bat_gao, "tien_dong": dong_xu, "cai_dat": banh_rang,
    "sao": ngoi_sao, "khoa": o_khoa, "tu_danh": ngon_giao, "tu_luom": bao_thoc,
}

def setup(view):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x = sc.render.resolution_y = CO
    sc.render.film_transparent = True
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    try:
        sc.eevee.taa_render_samples = 64
    except Exception:
        pass
    w = bpy.data.worlds.new("w"); sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = hexc("#fff4e4"); bg.inputs[1].default_value = 0.42
    # đèn
    def light(name, typ, loc, energy, size, col="#ffffff"):
        ld = bpy.data.lights.new(name, typ); ld.energy = energy; ld.color = hexc(col)[:3]
        if typ == "AREA":
            ld.size = size
        lo = bpy.data.objects.new(name, ld); sc.collection.objects.link(lo); lo.location = loc
        d = Vector((0, 0, 0)) - Vector(loc)
        lo.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    light("key", "AREA", (-3.0, -3.5, 4.0), 520, 3.0, "#fff1dc")
    light("fill", "AREA", (3.5, -2.5, 1.0), 170, 4.0, "#dfeaff")
    light("rim", "AREA", (1.0, 4.0, 3.0), 480, 2.0, "#ffffff")
    # máy quay trực giao
    cd = bpy.data.cameras.new("cam"); cd.type = "ORTHO"; cd.ortho_scale = view.get("size", 2.3)
    cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
    az, el = math.radians(view.get("az", -20)), math.radians(view.get("el", 20))
    target = Vector((view.get("x", 0.0), 0, view.get("z", 0.0)))
    d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    cam.location = target + d * 10
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()

for name, fn in ICONS.items():
    if CHI and name not in CHI:
        continue
    clear()
    view = fn()
    setup(view)
    bpy.context.scene.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("[icon]", name)
