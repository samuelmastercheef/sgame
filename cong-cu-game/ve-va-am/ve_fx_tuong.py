# Vẽ hoạ tiết chiêu riêng của 12 tướng + hình bạn đồng hành (PNG trong suốt).
# Hình phẳng kiểu tranh Đông Hồ / hoa văn Đông Sơn, viền nâu đậm cho dễ nhìn trên sân.
# Chạy: python3 cong-cu/ve_fx_tuong.py assets/fx
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

out = sys.argv[1] if len(sys.argv) > 1 else "assets/fx"
os.makedirs(out, exist_ok=True)
SS = 3
INK = (52, 30, 16, 255)


def cv(w, h=None):
    h = h or w
    img = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def P(pts):
    return [(x * SS, y * SS) for x, y in pts]


def E(box):
    return [v * SS for v in box]


def fin(img, w, h, name, glow=False):
    if glow:
        a = img.split()[3].filter(ImageFilter.GaussianBlur(3 * SS))
        g = Image.new("RGBA", img.size, (255, 255, 255, 0)); g.putalpha(a.point(lambda v: v * 0.5))
        img = Image.alpha_composite(g, img)
    img.resize((w, h), Image.LANCZOS).save(os.path.join(out, name))


def outline_poly(d, pts, fill, w=3):
    d.polygon(P(pts), fill=fill)
    d.line(P(pts + [pts[0]]), fill=INK, width=w * SS, joint="curve")


# ---------------------------------------------------------------- Núi (Sơn Tinh)
img, d = cv(256)
outline_poly(d, [(8, 240), (70, 110), (100, 140), (140, 40), (190, 130), (215, 105), (248, 240)], (98, 120, 70, 255), 4)
d.polygon(P([(140, 40), (120, 85), (132, 80), (140, 95), (150, 78), (162, 88)]), fill=(236, 232, 214, 255))
for x0 in range(30, 240, 28):
    d.line(P([(x0, 238), (x0 + 22, 190)]), fill=(70, 88, 50, 255), width=3 * SS)
fin(img, 256, 256, "nui.png")

# ---------------------------------------------------------------- Trăng khuyết (Chú Cuội) – trắng để nhuộm
img, d = cv(256)
d.ellipse(E([28, 28, 228, 228]), fill=(255, 255, 255, 255))
d.ellipse(E([78, 10, 268, 200]), fill=(0, 0, 0, 0))
fin(img, 256, 256, "trang.png", glow=True)

# ---------------------------------------------------------------- Hạc (Âu Cơ) – trắng
img, d = cv(256)
body = [(30, 140), (90, 120), (128, 128), (170, 110), (230, 60), (200, 120), (240, 128), (186, 140), (150, 150), (110, 158), (60, 150)]
d.polygon(P(body), fill=(255, 255, 255, 255))
d.polygon(P([(110, 128), (80, 40), (150, 120)]), fill=(255, 255, 255, 255))
d.polygon(P([(140, 130), (200, 210), (120, 150)]), fill=(255, 255, 255, 230))
d.ellipse(E([222, 52, 236, 66]), fill=(230, 60, 50, 255))
fin(img, 256, 256, "hac.png", glow=True)

# ---------------------------------------------------------------- Nón (Chử Đồng Tử)
img, d = cv(256)
outline_poly(d, [(14, 170), (128, 40), (242, 170)], (226, 196, 120, 255), 4)
for k in range(1, 6):
    y = 40 + k * 22
    half = (y - 40) / 130 * 114
    d.line(P([(128 - half, y), (128 + half, y)]), fill=(170, 130, 60, 255), width=2 * SS)
d.ellipse(E([10, 160, 246, 184]), fill=(196, 160, 86, 255), outline=INK, width=3 * SS)
fin(img, 256, 256, "non.png")

# ---------------------------------------------------------------- Dưa hấu (Mai An Tiêm)
img, d = cv(256)
d.ellipse(E([20, 40, 236, 216]), fill=(48, 120, 52, 255), outline=INK, width=4 * SS)
for k in range(-3, 4):
    d.arc(E([60 + k * 26, 40, 196 + k * 26, 216]), 250, 290, fill=(26, 76, 34, 255), width=6 * SS)
d.ellipse(E([60, 70, 110, 100]), fill=(120, 190, 110, 160))
fin(img, 256, 256, "dua.png")

# ---------------------------------------------------------------- Bánh chưng / bánh dày (Lang Liêu)
img, d = cv(256)
d.rounded_rectangle(E([30, 30, 226, 226]), 14 * SS, fill=(66, 132, 60, 255), outline=INK, width=4 * SS)
for v in (98, 158):
    d.line(P([(v, 30), (v, 226)]), fill=(214, 196, 140, 255), width=6 * SS)
    d.line(P([(30, v), (226, v)]), fill=(214, 196, 140, 255), width=6 * SS)
fin(img, 256, 256, "banh_chung.png")
img, d = cv(256)
d.ellipse(E([24, 40, 232, 216]), fill=(246, 242, 228, 255), outline=INK, width=4 * SS)
d.ellipse(E([70, 70, 140, 110]), fill=(255, 255, 255, 255))
fin(img, 256, 256, "banh_day.png")

# ---------------------------------------------------------------- Rìu (Thạch Sanh, Chú Cuội)
img, d = cv(256)
d.line(P([(60, 220), (170, 60)]), fill=(120, 76, 40, 255), width=14 * SS)
outline_poly(d, [(140, 40), (226, 30), (236, 110), (176, 96)], (190, 196, 204, 255), 4)
fin(img, 256, 256, "riu.png")

# ---------------------------------------------------------------- Đốt tre (Anh Khoai) – dải dài lát ngang
img, d = cv(512, 64)
d.rounded_rectangle(E([0, 10, 512, 54]), 8 * SS, fill=(150, 176, 70, 255), outline=INK, width=3 * SS)
for x in range(0, 512, 64):
    d.line(P([(x + 2, 8), (x + 2, 56)]), fill=(90, 110, 40, 255), width=5 * SS)
d.line(P([(0, 22), (512, 22)]), fill=(200, 220, 120, 200), width=3 * SS)
fin(img, 512, 64, "tre_dot.png")

# ---------------------------------------------------------------- Tường thành Cổ Loa (An Dương Vương)
img, d = cv(256, 192)
outline_poly(d, [(10, 186), (10, 60), (40, 60), (40, 40), (70, 40), (70, 60), (110, 60), (110, 40), (146, 40), (146, 60),
                 (186, 60), (186, 40), (216, 40), (216, 60), (246, 60), (246, 186)], (176, 140, 96, 255), 4)
for y in (90, 120, 150):
    d.line(P([(12, y), (244, y)]), fill=(120, 90, 60, 255), width=2 * SS)
    for x in range(20 + (y // 30 % 2) * 20, 240, 40):
        d.line(P([(x, y), (x, y + 30)]), fill=(120, 90, 60, 255), width=2 * SS)
fin(img, 256, 192, "tuong_thanh.png")

# ---------------------------------------------------------------- Mưa (Cóc) – vệt trắng
img, d = cv(256)
rng = np.random.default_rng(3)
for _ in range(40):
    x, y = rng.uniform(0, 256, 2)
    d.line(P([(x, y), (x - 10, y + 40)]), fill=(255, 255, 255, int(rng.uniform(120, 255))), width=2 * SS)
fin(img, 256, 256, "mua.png")

# ---------------------------------------------------------------- Bạn đồng hành (hình đứng, billboard)
# Chim Lạc (Con Lạc / Tấm hóa chim)
img, d = cv(256)
outline_poly(d, [(40, 150), (100, 120), (150, 118), (196, 70), (250, 60), (206, 96), (190, 130), (160, 160), (110, 176), (70, 172)],
             (232, 180, 60, 255), 4)
outline_poly(d, [(100, 130), (70, 40), (140, 126)], (200, 140, 40, 255), 3)
outline_poly(d, [(60, 160), (8, 200), (20, 150)], (200, 140, 40, 255), 3)
d.ellipse(E([206, 70, 218, 82]), fill=INK)
for k in range(4):
    d.line(P([(120 + k * 14, 128), (110 + k * 14, 160)]), fill=(168, 38, 30, 255), width=3 * SS)
fin(img, 256, 256, "ban_chim_lac.png")

# Con trứng (con của Âu Cơ)
img, d = cv(192, 256)
d.ellipse(E([26, 40, 166, 236]), fill=(250, 236, 206, 255), outline=INK, width=4 * SS)
d.rectangle(E([34, 92, 158, 108]), fill=(186, 44, 34, 255))
d.ellipse(E([66, 128, 80, 142]), fill=INK); d.ellipse(E([112, 128, 126, 142]), fill=INK)
d.arc(E([80, 150, 112, 172]), 20, 160, fill=INK, width=3 * SS)
d.ellipse(E([50, 150, 66, 162]), fill=(240, 150, 140, 200)); d.ellipse(E([126, 150, 142, 162]), fill=(240, 150, 140, 200))
d.line(P([(150, 100), (182, 60)]), fill=(130, 90, 40, 255), width=6 * SS)
fin(img, 192, 256, "ban_con.png")

# Tháp nỏ (An Dương Vương)
img, d = cv(192, 256)
outline_poly(d, [(40, 250), (56, 110), (136, 110), (152, 250)], (168, 120, 70, 255), 4)
outline_poly(d, [(30, 116), (96, 60), (162, 116)], (168, 44, 34, 255), 4)
d.line(P([(40, 150), (152, 150)]), fill=INK, width=4 * SS)
d.arc(E([60, 120, 132, 190]), 200, 340, fill=(220, 190, 110, 255), width=6 * SS)
d.line(P([(96, 150), (96, 196)]), fill=(220, 190, 110, 255), width=5 * SS)
fin(img, 192, 256, "ban_thap.png")

# Âm binh (Lang Liêu / Lễ Tổ) – lính có giáo, xanh ngọc mờ
img, d = cv(192, 256)
outline_poly(d, [(56, 250), (66, 140), (126, 140), (136, 250)], (60, 150, 140, 230), 3)
d.ellipse(E([66, 80, 126, 140]), fill=(90, 180, 165, 240), outline=INK, width=3 * SS)
outline_poly(d, [(60, 92), (96, 56), (132, 92)], (40, 110, 100, 240), 3)
d.line(P([(150, 250), (150, 40)]), fill=(120, 80, 40, 255), width=5 * SS)
outline_poly(d, [(150, 20), (140, 50), (160, 50)], (210, 200, 180, 255), 2)
fin(img, 192, 256, "ban_linh.png")

# Cọp (Cóc gọi bạn)
img, d = cv(256, 224)
d.ellipse(E([30, 40, 226, 214]), fill=(232, 140, 46, 255), outline=INK, width=4 * SS)
outline_poly(d, [(46, 70), (60, 20), (100, 52)], (232, 140, 46, 255), 3)
outline_poly(d, [(210, 70), (196, 20), (156, 52)], (232, 140, 46, 255), 3)
for x in (80, 128, 176):
    d.line(P([(x, 44), (x, 84)]), fill=INK, width=6 * SS)
d.ellipse(E([86, 104, 108, 126]), fill=INK); d.ellipse(E([148, 104, 170, 126]), fill=INK)
d.ellipse(E([90, 140, 166, 196]), fill=(250, 240, 220, 255))
d.polygon(P([(118, 148), (138, 148), (128, 160)]), fill=INK)
fin(img, 256, 224, "ban_cop.png")

# Ong (Cóc gọi bạn)
img, d = cv(192)
d.ellipse(E([40, 70, 170, 150]), fill=(240, 200, 50, 255), outline=INK, width=4 * SS)
for x in (80, 110, 140):
    d.line(P([(x, 74), (x, 146)]), fill=INK, width=8 * SS)
d.ellipse(E([60, 20, 110, 80]), fill=(220, 236, 250, 200), outline=INK, width=2 * SS)
d.ellipse(E([100, 16, 150, 76]), fill=(220, 236, 250, 200), outline=INK, width=2 * SS)
fin(img, 192, 192, "ban_ong.png")

# Dây dưa (Mai An Tiêm gieo hạt) – cây bắn hạt
img, d = cv(192, 256)
d.line(P([(96, 250), (96, 120)]), fill=(70, 120, 40, 255), width=10 * SS)
for (x0, y0, x1, y1) in [(96, 200, 30, 170), (96, 170, 160, 140), (96, 140, 40, 110)]:
    outline_poly(d, [(x0, y0), (x1, y1 - 20), (x1 + (20 if x1 < 96 else -20), y1 + 10)], (90, 160, 60, 255), 2)
d.ellipse(E([50, 40, 142, 130]), fill=(48, 120, 52, 255), outline=INK, width=4 * SS)
d.ellipse(E([70, 64, 122, 106]), fill=(220, 60, 60, 255))
fin(img, 192, 256, "ban_day_dua.png")

print("xong", sorted(f for f in os.listdir(out) if f.endswith(".png")))
