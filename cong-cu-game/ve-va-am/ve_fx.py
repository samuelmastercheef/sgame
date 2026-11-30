# Vẽ hoạ tiết hiệu ứng chiêu thức (PNG trong suốt, dùng blend cộng sáng).
# Chạy: python3 cong-cu/ve_fx.py assets/fx
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

out = sys.argv[1] if len(sys.argv) > 1 else "assets/fx"
os.makedirs(out, exist_ok=True)
SS = 2  # vẽ to gấp đôi rồi thu nhỏ cho mịn


def canvas(n):
    return Image.new("RGBA", (n * SS, n * SS), (0, 0, 0, 0))


def finish(img, n, name, blur=0):
    if blur:
        img = img.filter(ImageFilter.GaussianBlur(blur * SS))
    img.resize((n, n), Image.LANCZOS).save(os.path.join(out, name))


def radial(n, power=2.0):
    y, x = np.mgrid[0:n, 0:n] / (n - 1) * 2 - 1
    r = np.sqrt(x * x + y * y)
    return np.clip(1 - r, 0, 1) ** power, r, np.arctan2(y, x)


def save_arr(rgb, a, name):
    arr = np.dstack([np.broadcast_to(np.array(rgb, dtype=np.float32), a.shape + (3,)) * 255, a * 255])
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(os.path.join(out, name))


# Quầng sáng mềm
a, r, t = radial(128, 2.2)
save_arr((1, 1, 1), a, "glow.png")

# Tia lửa sao 4 cánh + lõi
n = 128
a, r, t = radial(n, 3.0)
ray = np.clip(1 - np.abs(np.sin(t * 2)) * 6 * r, 0, 1) * np.clip(1 - r, 0, 1) ** 1.2
save_arr((1, 1, 1), np.clip(a * 1.4 + ray, 0, 1), "spark.png")

# Khói / bụi tròn mềm có vân
n = 128
a, r, t = radial(n, 1.3)
rng = np.random.default_rng(3)
nz = Image.fromarray((rng.random((16, 16)) * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC)
nz = np.asarray(nz, dtype=np.float32) / 255
save_arr((1, 1, 1), np.clip(a * (0.55 + 0.6 * nz), 0, 1), "khoi.png")

# Mặt trời 14 cánh trống đồng (dấu sét đánh, lên cấp)
n = 512
img = canvas(n); d = ImageDraw.Draw(img)
c = n * SS / 2
W = (255, 255, 255, 255)
for rr, w in [(0.97, 7), (0.90, 3), (0.62, 5), (0.56, 2), (0.30, 4)]:
    R = rr * c
    d.ellipse([c - R, c - R, c + R, c + R], outline=W, width=w * SS)
pts = []
for i in range(28):
    ang = i / 28 * math.tau - math.pi / 2
    R = (0.28 if i % 2 == 0 else 0.10) * c
    pts.append((c + math.cos(ang) * R, c + math.sin(ang) * R))
d.polygon(pts, fill=W)
# Vành chim Lạc cách điệu giữa 0.62 và 0.90: các "lông vũ" xiên
for i in range(18):
    ang = i / 18 * math.tau
    for k in range(3):
        a0 = ang + k * 0.05
        p1 = (c + math.cos(a0) * 0.66 * c, c + math.sin(a0) * 0.66 * c)
        p2 = (c + math.cos(a0 + 0.18) * 0.86 * c, c + math.sin(a0 + 0.18) * 0.86 * c)
        d.line([p1, p2], fill=W, width=3 * SS)
# Răng lược vành 0.30..0.56
for i in range(60):
    ang = i / 60 * math.tau
    p1 = (c + math.cos(ang) * 0.33 * c, c + math.sin(ang) * 0.33 * c)
    p2 = (c + math.cos(ang) * 0.53 * c, c + math.sin(ang) * 0.53 * c)
    d.line([p1, p2], fill=W, width=2 * SS)
finish(img, n, "mat_troi.png", blur=0.6)

# Vòng sóng xung kích có hoa văn răng cưa
n = 256
img = canvas(n); d = ImageDraw.Draw(img)
c = n * SS / 2
for i in range(48):
    ang = i / 48 * math.tau
    p = [(c + math.cos(ang) * 0.80 * c, c + math.sin(ang) * 0.80 * c),
         (c + math.cos(ang + 0.065) * 0.98 * c, c + math.sin(ang + 0.065) * 0.98 * c),
         (c + math.cos(ang + 0.13) * 0.80 * c, c + math.sin(ang + 0.13) * 0.80 * c)]
    d.polygon(p, fill=(255, 255, 255, 200))
R = 0.80 * c
d.ellipse([c - R, c - R, c + R, c + R], outline=(255, 255, 255, 255), width=6 * SS)
finish(img, n, "vong_rang.png", blur=0.8)

# Vòng mờ đơn giản (sóng lan)
n = 256
a, r, t = radial(n, 1)
ring = np.exp(-((r - 0.85) / 0.06) ** 2) + 0.35 * np.exp(-((r - 0.7) / 0.12) ** 2)
save_arr((1, 1, 1), np.clip(ring, 0, 1), "vong.png")

# Vệt chém / đâm: lưỡi liềm sáng, đầu nhọn
n = 256
y, x = np.mgrid[0:n, 0:n] / (n - 1)
# trục x: dọc theo hướng đâm (0 = gốc, 1 = mũi); y: ngang
along = x
half = 0.5 - np.abs(y - 0.5)
width = 0.42 * np.sin(np.clip(along, 0, 1) * math.pi) ** 0.7 * (1 - along * 0.55)
core = np.clip(1 - np.abs(y - 0.5) / np.maximum(width, 1e-3), 0, 1)
fade = np.clip(along * 3, 0, 1)
save_arr((1, 1, 1), core ** 1.5 * fade, "vet_dam.png")

# Gió xoáy: các nét cong xoắn ốc
n = 384
img = canvas(n); d = ImageDraw.Draw(img)
c = n * SS / 2
for arm in range(5):
    base = arm / 5 * math.tau
    pts = []
    for k in range(60):
        s = k / 59
        ang = base + s * 2.6
        R = (0.15 + 0.82 * s) * c
        pts.append((c + math.cos(ang) * R, c + math.sin(ang) * R))
    for k in range(len(pts) - 1):
        w = int((2 + 9 * math.sin(k / 59 * math.pi)) * SS)
        al = int(255 * math.sin(k / 59 * math.pi))
        d.line([pts[k], pts[k + 1]], fill=(255, 255, 255, al), width=w)
finish(img, n, "gio_xoay.png", blur=1.0)

# Lá tre
n = 64
img = canvas(n); d = ImageDraw.Draw(img)
s = SS
pts = [(4 * s, 32 * s), (20 * s, 22 * s), (44 * s, 24 * s), (61 * s, 32 * s), (44 * s, 40 * s), (20 * s, 42 * s)]
d.polygon(pts, fill=(255, 255, 255, 255))
d.line([(6 * s, 32 * s), (60 * s, 32 * s)], fill=(200, 200, 200, 255), width=s)
finish(img, n, "la_tre.png")

# Mảnh gốm vỡ (tam giác góc cạnh, có viền men)
n = 64
img = canvas(n); d = ImageDraw.Draw(img)
s = SS
d.polygon([(8 * s, 50 * s), (30 * s, 6 * s), (58 * s, 40 * s), (36 * s, 58 * s)], fill=(255, 255, 255, 255))
d.line([(30 * s, 6 * s), (58 * s, 40 * s)], fill=(255, 255, 255, 255), width=3 * s)
finish(img, n, "manh_gom.png")

# Tia sét dọc (zigzag) có quầng
n = 256
img = Image.new("RGBA", (n // 2 * SS, n * SS * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
w, h = img.size
rng = np.random.default_rng(5)
x = w / 2; pts = [(x, 0)]
for k in range(1, 15):
    x = w / 2 + rng.uniform(-0.28, 0.28) * w
    pts.append((x, k / 14 * h))
d.line(pts, fill=(255, 255, 255, 120), width=26 * SS)
glow = img.filter(ImageFilter.GaussianBlur(10 * SS))
d2 = ImageDraw.Draw(glow)
d2.line(pts, fill=(255, 255, 255, 255), width=7 * SS)
# nhánh phụ
for k in (4, 8, 11):
    bx, by = pts[k]
    d2.line([(bx, by), (bx + rng.uniform(-0.4, 0.4) * w, by + 0.08 * h)], fill=(255, 255, 255, 220), width=3 * SS)
glow.resize((n // 2, n * 2), Image.LANCZOS).save(os.path.join(out, "set.png"))
print("xong", sorted(os.listdir(out)))
