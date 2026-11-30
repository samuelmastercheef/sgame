# Vẽ hình TẠM cho thẻ Dân quân + Công trình (PNG trong suốt), cùng nét với ve_fx_tuong.py:
# hình phẳng kiểu tranh Đông Hồ, viền nâu đậm. Khi có hình Pop Mart thật thì chép đè cùng tên.
# Chạy: python3 cong-cu/ve_fx_dan_cong.py assets/fx
import sys, os, math
from PIL import Image, ImageDraw, ImageFilter

out = sys.argv[1] if len(sys.argv) > 1 else "assets/fx"
os.makedirs(out, exist_ok=True)
SS = 3
INK = (52, 30, 16, 255)
SKIN = (240, 196, 150, 255)


def cv(w, h=None):
    h = h or w
    img = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def P(pts):
    return [(x * SS, y * SS) for x, y in pts]


def E(box):
    return [v * SS for v in box]


def fin(img, w, h, name):
    img.resize((w, h), Image.LANCZOS).save(os.path.join(out, name))


def poly(d, pts, fill, w=3):
    d.polygon(P(pts), fill=fill)
    d.line(P(pts + [pts[0]]), fill=INK, width=w * SS, joint="curve")


def oval(d, box, fill, w=3):
    d.ellipse(E(box), fill=fill, outline=INK, width=w * SS)


def face(d, cx, cy, s=1.0):
    d.ellipse(E([cx - 14 * s, cy - 4 * s, cx - 6 * s, cy + 4 * s]), fill=INK)
    d.ellipse(E([cx + 6 * s, cy - 4 * s, cx + 14 * s, cy + 4 * s]), fill=INK)
    d.arc(E([cx - 8 * s, cy + 4 * s, cx + 8 * s, cy + 16 * s]), 20, 160, fill=INK, width=int(3 * SS))
    d.ellipse(E([cx - 24 * s, cy + 6 * s, cx - 14 * s, cy + 13 * s]), fill=(240, 140, 130, 190))
    d.ellipse(E([cx + 14 * s, cy + 6 * s, cx + 24 * s, cy + 13 * s]), fill=(240, 140, 130, 190))


# ---------------------------------------------------------------- Thợ săn nỏ: nón lá, áo nâu, cầm nỏ
img, d = cv(192, 256)
poly(d, [(58, 250), (64, 150), (128, 150), (134, 250)], (122, 92, 52, 255))
d.line(P([(64, 196), (128, 196)]), fill=(186, 44, 34, 255), width=6 * SS)
oval(d, [56, 78, 136, 158], SKIN)
face(d, 96, 118)
poly(d, [(36, 92), (96, 34), (156, 92)], (226, 200, 130, 255))
d.line(P([(96, 40), (96, 88)]), fill=(180, 150, 90, 255), width=2 * SS)
d.line(P([(116, 186), (176, 160)]), fill=(110, 70, 30, 255), width=7 * SS)
d.arc(E([150, 130, 196, 196]), 120, 260, fill=INK, width=4 * SS)
fin(img, 192, 256, "ban_tho_san.png")

# ---------------------------------------------------------------- Phó rèn: khăn đỏ, tạp dề da, búa
img, d = cv(192, 256)
poly(d, [(46, 250), (54, 146), (138, 146), (146, 250)], (92, 72, 62, 255))
poly(d, [(70, 156), (122, 156), (126, 246), (66, 246)], (150, 100, 56, 255), 2)
oval(d, [52, 70, 140, 156], SKIN)
face(d, 96, 112)
d.chord(E([52, 60, 140, 120]), 180, 360, fill=(186, 44, 34, 255), outline=INK, width=3 * SS)
d.line(P([(146, 230), (170, 96)]), fill=(120, 80, 40, 255), width=8 * SS)
poly(d, [(146, 74), (192, 84), (186, 116), (140, 106)], (90, 90, 96, 255))
fin(img, 192, 256, "ban_pho_ren.png")

# ---------------------------------------------------------------- Trâu mộng: thân xám đen, sừng cong
img, d = cv(256, 224)
oval(d, [24, 70, 232, 210], (86, 84, 92, 255), 4)
for x in (52, 92, 164, 204):
    poly(d, [(x - 10, 190), (x + 10, 190), (x + 10, 222), (x - 10, 222)], (70, 68, 76, 255), 2)
oval(d, [70, 40, 186, 150], (100, 98, 108, 255), 4)
d.arc(E([10, 0, 120, 110]), 170, 300, fill=(236, 226, 196, 255), width=12 * SS)
d.arc(E([136, 0, 246, 110]), 240, 370, fill=(236, 226, 196, 255), width=12 * SS)
d.ellipse(E([98, 82, 112, 96]), fill=INK); d.ellipse(E([144, 82, 158, 96]), fill=INK)
oval(d, [100, 108, 156, 144], (196, 170, 160, 255), 2)
d.ellipse(E([114, 120, 122, 128]), fill=INK); d.ellipse(E([134, 120, 142, 128]), fill=INK)
fin(img, 256, 224, "ban_trau.png")

# ---------------------------------------------------------------- Con Lạc cầm cung (Năm Mươi Con)
img, d = cv(192, 256)
poly(d, [(62, 250), (68, 160), (124, 160), (130, 250)], (46, 120, 96, 255))
d.line(P([(66, 200), (126, 200)]), fill=(230, 190, 80, 255), width=5 * SS)
oval(d, [54, 82, 138, 164], SKIN)
face(d, 96, 124)
for i, x in enumerate(range(60, 136, 15)):
    poly(d, [(x, 92), (x + 8, 52 - (i % 2) * 10), (x + 16, 92)], (196, 60, 40, 255), 2)
d.arc(E([126, 120, 186, 230]), 270, 450, fill=(130, 84, 36, 255), width=6 * SS)
d.line(P([(156, 122), (156, 228)]), fill=(240, 230, 200, 255), width=2 * SS)
fin(img, 192, 256, "ban_con_cung.png")

# ---------------------------------------------------------------- Trống đồng trên giá
img, d = cv(256, 224)
d.line(P([(60, 200), (90, 120)]), fill=(120, 80, 40, 255), width=8 * SS)
d.line(P([(196, 200), (166, 120)]), fill=(120, 80, 40, 255), width=8 * SS)
oval(d, [40, 96, 216, 196], (170, 120, 60, 255), 4)
oval(d, [40, 60, 216, 140], (214, 164, 84, 255), 4)
for r in (70, 52, 34):
    d.ellipse(E([128 - r, 100 - r * 0.42, 128 + r, 100 + r * 0.42]), outline=(140, 90, 40, 255), width=2 * SS)
for k in range(12):
    a = k * math.pi / 6
    d.line(P([(128, 100), (128 + math.cos(a) * 22, 100 + math.sin(a) * 9)]), fill=(250, 220, 140, 255), width=2 * SS)
d.ellipse(E([118, 95, 138, 105]), fill=(250, 220, 140, 255))
fin(img, 256, 224, "ban_trong_lang.png")

# ---------------------------------------------------------------- Cây nêu: cây tre cao, chuông khánh, bùa đỏ
img, d = cv(128, 320)
d.line(P([(64, 316), (64, 30)]), fill=(150, 170, 70, 255), width=9 * SS)
for y in range(60, 300, 40):
    d.line(P([(56, y), (72, y)]), fill=(100, 120, 40, 255), width=3 * SS)
poly(d, [(64, 30), (20, 10), (40, 40)], (100, 160, 60, 255), 2)
poly(d, [(64, 30), (108, 8), (90, 42)], (100, 160, 60, 255), 2)
d.line(P([(64, 70), (100, 110)]), fill=INK, width=2 * SS)
poly(d, [(88, 108), (112, 108), (116, 140), (84, 140)], (196, 46, 36, 255), 2)
d.line(P([(64, 70), (30, 116)]), fill=INK, width=2 * SS)
oval(d, [16, 112, 44, 136], (230, 190, 80, 255), 2)
fin(img, 128, 320, "ban_cay_neu.png")

# ---------------------------------------------------------------- Bãi chông tre (nhìn từ trên, đặt trên đất)
img, d = cv(256)
d.ellipse(E([14, 14, 242, 242]), fill=(110, 82, 48, 150))
for ring, n in ((92, 16), (60, 11), (28, 6)):
    for k in range(n):
        a = k * 2 * math.pi / n + ring
        x, y = 128 + math.cos(a) * ring, 128 + math.sin(a) * ring
        poly(d, [(x - 7, y + 8), (x + 7, y + 8), (x, y - 16)], (196, 214, 120, 255), 2)
fin(img, 256, 256, "ct_chong.png")

# ---------------------------------------------------------------- Nồi cơm trên bếp, vòng ấm (đặt trên đất)
img, d = cv(256)
d.ellipse(E([8, 8, 248, 248]), fill=(255, 220, 140, 70), outline=(240, 200, 110, 200), width=4 * SS)
for k in range(3):
    a = k * 2 * math.pi / 3 + 0.5
    oval(d, [128 + math.cos(a) * 54 - 16, 128 + math.sin(a) * 54 - 12, 128 + math.cos(a) * 54 + 16, 128 + math.sin(a) * 54 + 12], (150, 140, 130, 255), 2)
oval(d, [74, 74, 182, 182], (120, 70, 36, 255), 4)
oval(d, [90, 90, 166, 166], (250, 248, 236, 255), 2)
for k in range(5):
    a = k * 2 * math.pi / 5
    d.ellipse(E([128 + math.cos(a) * 18 - 5, 128 + math.sin(a) * 18 - 5, 128 + math.cos(a) * 18 + 5, 128 + math.sin(a) * 18 + 5]), fill=(236, 230, 210, 255))
fin(img, 256, 256, "ct_noi.png")

print("xong")
