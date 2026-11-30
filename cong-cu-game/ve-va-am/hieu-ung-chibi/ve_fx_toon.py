# Vẽ lại hoạ tiết dùng chung assets/fx theo kiểu kẹo gốm (thân trắng xám + viền tối,
# để game nhuộm màu bằng modulate mà vẫn giữ viền cùng tông). Giữ đúng tên + kích thước.
import sys, math, numpy as np
from PIL import Image
import toonfx as T
from toonfx import M, toon, over, blank, star, leaf, crescent, ring_saw, bolt, drop, D
TR = {'o': (78, 78, 88), 'd': (178, 178, 190), 'm': (222, 222, 230), 'l': (244, 244, 250), 'c': (255, 255, 255)}
OUTDIR = sys.argv[1]
rng = np.random.default_rng(7)

def save(rgba, name, w, h=None, crop=None):
    arr = rgba.copy(); arr[..., 3] *= 255
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGBA')
    if crop: im = im.crop(crop)
    im.resize((w, h or w), Image.LANCZOS).save(f'{OUTDIR}/{name}.png')

# glow: viên kẹo tròn có lõi sáng
m = M().circle(0, 0, 0.78); save(toon(m, TR, ow=0.05, rim=0.08, hl=0.16, core=0.36), 'glow', 128)
# spark: sao 4 cánh
m = M().poly(star(0, 0, 0.92, 0.3, 4, -math.pi / 2)); save(toon(m, TR, ow=0.05, rim=0.06, hl=0.08, core=0.18), 'spark', 128)
# khoi: cụm 3 viên bông
m = M().circle(-0.3, 0.15, 0.42).circle(0.3, 0.18, 0.4).circle(0.0, -0.22, 0.48)
save(toon(m, TR, ow=0.05, rim=0.07, hl=0.12, core=0.3, alpha=0.95), 'khoi', 128)
# la_tre: lá thon
m = M().poly(leaf(0, 0, 1.8, 0.75, 0)); save(toon(m, TR, ow=0.06, rim=0.07, hl=0.08, no_core=True), 'la_tre', 64)
# manh_gom: mảnh men tam giác lệch
m = M().poly([(-0.7, 0.55), (0.1, -0.8), (0.75, 0.35), (0.1, 0.7)]); save(toon(m, TR, ow=0.06, rim=0.08, hl=0.1, core=0.3), 'manh_gom', 64)
# vet_dam: vệt chém hình thấu kính thon hai đầu
pts = []
for i in range(41):
    u = i / 40; x = -0.95 + 1.9 * u; pts.append((x, -0.34 * math.sin(math.pi * u) ** 0.8 * (0.4 + 0.6 * u)))
for i in range(40, -1, -1):
    u = i / 40; x = -0.95 + 1.9 * u; pts.append((x, 0.12 * math.sin(math.pi * u) * (0.4 + 0.6 * u)))
save(toon(M().poly(pts), TR, ow=0.025, rim=0.03, hl=0.05, core=0.1), 'vet_dam', 256)
# vong: vành tròn
m = M().circle(0, 0, 0.9).cut(M().circle(0, 0, 0.72)); save(toon(m, TR, ow=0.022, rim=0.03, hl=0.03, no_core=True, alpha=0.95), 'vong', 256)
# vong_rang: vành răng cưa Đông Sơn
m = M().poly(ring_saw(0, 0, 0.78, 0.95, 28)).cut(M().circle(0, 0, 0.64)); save(toon(m, TR, ow=0.02, rim=0.03, hl=0.03, no_core=True), 'vong_rang', 256)
# gio_xoay: 3 lưỡi gió cong
m = M()
for k in range(3):
    a = k * 2 * math.pi / 3
    m.poly(crescent(0, 0, 0.72, 0.17, a, a + 1.9))
    m.poly(crescent(0, 0, 0.38, 0.11, a + 1.0, a + 2.4))
save(toon(m, TR, ow=0.02, rim=0.03, hl=0.03, no_core=True), 'gio_xoay', 384)
# mua: giọt mưa xiên
m = M()
for i in range(11):
    x, y = rng.uniform(-0.8, 0.8), rng.uniform(-0.8, 0.8)
    m.poly(drop(x, y, 0.07, ang=-math.pi / 2 - 0.25, tail=3.2))
save(toon(m, TR, ow=0.02, rim=0.02, hl=0.02, no_core=True), 'mua', 256)
# trang: trăng lưỡi liềm
m = M().circle(0, 0, 0.8).cut(M().circle(0.34, -0.2, 0.68)); save(toon(m, TR, ow=0.03, rim=0.05, hl=0.08, core=0.2), 'trang', 256)
# set: tia sét dọc (vẽ ở dải giữa rồi cắt)
m = M()
m.poly(bolt(0.0, -0.98, 0.02, 0.98, 0.07, rng, seg=9, jit=0.09))
save(toon(m, TR, ow=0.018, rim=0.02, hl=0.02, no_core=True), 'set', 128, 512, crop=(D * 3 // 8, 0, D * 5 // 8, D))
# mat_troi: mặt trời trống đồng 14 tia + vành + răng cưa
m = M().poly(star(0, 0, 0.4, 0.15, 14, -math.pi / 2))
m.circle(0, 0, 0.6).cut(M().circle(0, 0, 0.53)); mm = M().poly(star(0, 0, 0.4, 0.15, 14, -math.pi / 2)); m.poly(star(0, 0, 0.4, 0.15, 14, -math.pi / 2))
m2 = M().poly(ring_saw(0, 0, 0.66, 0.76, 36)).cut(M().circle(0, 0, 0.64))
m3 = M().circle(0, 0, 0.96).cut(M().circle(0, 0, 0.88))
img = blank(); img = over(img, toon(m3, TR, ow=0.012, rim=0.015, hl=0.02, no_core=True)); img = over(img, toon(m2, TR, ow=0.01, rim=0.015, hl=0.02, no_core=True))
img = over(img, toon(m, TR, ow=0.012, rim=0.02, hl=0.03, core=0.08))
# chim Lạc nhỏ quanh vành (chấm dẹt đơn giản)
mb = M()
for k in range(6):
    a = k * math.pi / 3; cx, cy = math.cos(a) * 0.82, math.sin(a) * 0.82
    mb.poly(leaf(cx, cy, 0.16, 0.06, a + math.pi / 2))
img = over(img, toon(mb, TR, ow=0.01, rim=0.01, hl=0.01, no_core=True))
save(img, 'mat_troi', 512)
print('ok')
