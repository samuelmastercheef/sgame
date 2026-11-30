#!/usr/bin/env python3
"""Vẽ 28 biểu tượng thành tựu Steam (14 thành tựu x 2 trạng thái) cỡ 256x256.

Ghép từ hình có sẵn trong game (quái, thẻ, chân dung, Con Lạc) đặt trong huy hiệu trống đồng:
nền sơn mài đỏ, vành đồng có vạch kiểu mặt trống, số / sao ở dải dưới.
  - <ID>.png       : đã mở (màu)
  - <ID>_khoa.png  : chưa mở (xám tối, Steam hiện khi chưa đạt)

Cách chạy (cần Pillow):  python3 cong-cu/ve_thanh_tuu.py steam/thanh-tuu
Thêm thành tựu: thêm 1 dòng vào BANG (id phải trùng steam/cau_hinh_steam.gd).
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
FONT = os.path.join(GOC, "fonts", "PaytoneOne-Regular.ttf")
N = 256          # cỡ xuất
K = 4            # vẽ to gấp 4 rồi thu nhỏ cho mịn
S = N * K

SON_MAI = (150, 32, 22)
SON_MAI_TOI = (70, 14, 8)
DONG = (212, 160, 76)
DONG_TOI = (92, 56, 20)
VANG = (255, 214, 90)
KEM = (255, 244, 220)

# id, [hình (đường dẫn trong assets, không đuôi)], chữ dải dưới, màu nền chủ đạo (pha vào sơn mài)
BANG = [
    ("TRUNG_NO_DAU_TIEN", ["cards/o_trung"], "", (170, 60, 40)),
    ("QUA_DAM_NGU_TINH", ["enemies/boss"], "1-10", (30, 90, 120)),
    ("QUA_RUNG_MOC_TINH", ["enemies/moc_tinh"], "2-10", (50, 100, 40)),
    ("QUA_HANG_HO_TINH", ["enemies/ho_tinh"], "3-10", (120, 60, 110)),
    ("CHIN_MUOI_SAO", ["@sao"], "90", (170, 110, 20)),
    ("SAU_ANH_HUNG", ["heroes/chan-dung/auco", "heroes/chan-dung/sontinh", "heroes/chan-dung/giong"], "6", (150, 32, 22)),
    ("MUOI_HAI_ANH_HUNG", ["@muoi_hai"], "12", (170, 110, 20)),
    ("DU_BO_THE", ["cards/roi", "cards/tre", "cards/no_than"], "50", (120, 70, 30)),
    ("BA_MUOI_CON_LAC", ["con-lac/lac_01", "con-lac/lac_05", "con-lac/lac_09"], "30", (40, 110, 110)),
    ("SAU_TRANG_TRUYEN", ["cards/dan_than"], "6", (110, 60, 30)),
    ("MOT_NGHIN_QUAI", ["enemies/thuy", "enemies/kim", "enemies/moc"], "1.000", (90, 40, 30)),
    ("MUOI_NGHIN_QUAI", ["enemies/tom_yeu", "enemies/cua_gom", "enemies/nam_doc", "enemies/thuy", "enemies/kim"], "10.000", (60, 20, 20)),
    ("VO_TAN_MUOI_PHUT", ["ui/trong_mat"], "10'", (40, 80, 90)),
    ("NAM_TIEN_HOA", ["cards/ga_chin_cua", "@mui_ten"], "5", (170, 110, 20)),
]

CHAN_DUNG_12 = ["giong", "auco", "thachsanh", "sontinh", "adv", "coc", "tam", "cuoi",
                "maiantiem", "langlieu", "anhkhoai", "chudongtu"]


def mo(p):
    return Image.open(os.path.join(GOC, p + ".webp")).convert("RGBA")


def cat_trong(im):
    """Cắt bớt viền trong suốt."""
    bb = im.getchannel("A").getbbox()
    return im.crop(bb) if bb else im


def vua(im, w, h):
    im = cat_trong(im)
    k = min(w / im.width, h / im.height)
    return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)


def bong(im, r=10, a=150):
    """Bóng đổ mềm dưới hình."""
    sh = Image.new("RGBA", (im.width + r * 4, im.height + r * 4), (0, 0, 0, 0))
    m = im.getchannel("A").point(lambda v: v * a // 255)
    sh.paste((20, 6, 2, 255), (r * 2, r * 2 + r // 2), m)
    return sh.filter(ImageFilter.GaussianBlur(r))


def dan(nen, im, cx, cy):
    sh = bong(im, r=int(S * 0.012))
    nen.alpha_composite(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2 + S * 0.01)))
    nen.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def sao(d, cx, cy, r, mau, vien):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    d.polygon(pts, fill=mau, outline=vien, width=int(r * 0.12))


def huy_hieu(mau_nen):
    """Nền tròn sơn mài + vành đồng kiểu mặt trống."""
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    R = S * 0.49
    d.ellipse((c - R, c - R, c + R, c + R), fill=DONG_TOI)
    R1 = R * 0.965
    d.ellipse((c - R1, c - R1, c + R1, c + R1), fill=DONG)
    # vạch quanh vành (như răng cưa mặt trống)
    for i in range(48):
        a = i * 2 * math.pi / 48
        p1 = (c + math.cos(a) * R1 * 0.9, c + math.sin(a) * R1 * 0.9)
        p2 = (c + math.cos(a + 0.05) * R1 * 0.985, c + math.sin(a + 0.05) * R1 * 0.985)
        d.line((p1, p2), fill=DONG_TOI, width=int(S * 0.008))
    R2 = R * 0.86
    d.ellipse((c - R2, c - R2, c + R2, c + R2), fill=DONG_TOI)
    R3 = R * 0.835
    # nền trong: chuyển màu tròn từ sáng giữa ra tối viền
    nen = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    g = Image.radial_gradient("L").resize((S, S))
    base = tuple(int(SON_MAI[i] * 0.45 + mau_nen[i] * 0.55) for i in range(3))
    sang = Image.new("RGBA", (S, S), tuple(min(255, int(v * 1.35 + 25)) for v in base) + (255,))
    toi = Image.new("RGBA", (S, S), tuple(int(v * 0.45) for v in base) + (255,))
    nen = Image.composite(toi, sang, g)
    m = Image.new("L", (S, S), 0)
    ImageDraw.Draw(m).ellipse((c - R3, c - R3, c + R3, c + R3), fill=255)
    im.paste(nen, (0, 0), m)
    # vòng mặt trời mờ ở giữa (hoạ tiết trống đồng)
    d = ImageDraw.Draw(im, "RGBA")
    for i in range(14):
        a = i * 2 * math.pi / 14 - math.pi / 2
        pts = [(c + math.cos(a) * R3 * 0.62, c + math.sin(a) * R3 * 0.62),
               (c + math.cos(a + 0.13) * R3 * 0.18, c + math.sin(a + 0.13) * R3 * 0.18),
               (c + math.cos(a - 0.13) * R3 * 0.18, c + math.sin(a - 0.13) * R3 * 0.18)]
        d.polygon(pts, fill=(255, 220, 140, 26))
    for rr in (0.7, 0.76):
        d.ellipse((c - R3 * rr, c - R3 * rr, c + R3 * rr, c + R3 * rr), outline=(255, 220, 140, 30), width=int(S * 0.006))
    return im, m


def ve_mot(id_, hinh, chu, mau_nen):
    im, mat_na = huy_hieu(mau_nen)
    lop = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    c = S / 2
    cy = c - (S * 0.04 if chu else 0)
    if hinh == ["@sao"]:
        d = ImageDraw.Draw(lop)
        sao(d, c, cy - S * 0.03, S * 0.2, VANG, DONG_TOI)
        sao(d, c - S * 0.22, cy + S * 0.06, S * 0.12, VANG, DONG_TOI)
        sao(d, c + S * 0.22, cy + S * 0.06, S * 0.12, VANG, DONG_TOI)
    elif hinh == ["@muoi_hai"]:
        o = int(S * 0.175)
        for i, ten in enumerate(CHAN_DUNG_12):
            hc = vua(mo("heroes/chan-dung/" + ten), o, o)
            x = c + (i % 4 - 1.5) * o * 1.02
            y = cy + (i // 4 - 1) * o * 1.02
            lop.alpha_composite(hc, (int(x - hc.width / 2), int(y - hc.height / 2)))
    elif len(hinh) == 1:
        h = vua(mo(hinh[0]), S * 0.6, S * 0.56)
        dan(lop, h, c, cy)
    else:
        that = [p for p in hinh if not p.startswith("@")]
        n = len(that)
        if n == 2 or "@mui_ten" in hinh:
            h = vua(mo(that[0]), S * 0.5, S * 0.52)
            dan(lop, h, c - S * 0.04, cy)
        elif n == 3:
            cho = [(-0.2, 0.04, 0.38), (0.2, 0.04, 0.38), (0.0, -0.02, 0.46)]
            for p, (dx, dy, k) in zip(that, cho):
                h = vua(mo(p), S * k, S * k * 1.1)
                if p.startswith("cards/"):
                    h = h.rotate(-dx * 60, expand=True, resample=Image.BICUBIC)
                dan(lop, h, c + dx * S, cy + dy * S)
        else:
            cho = [(-0.25, 0.08), (0.25, 0.08), (-0.13, -0.1), (0.13, -0.1), (0.0, 0.06)]
            for p, (dx, dy) in zip(that, cho):
                h = vua(mo(p), S * 0.3, S * 0.3)
                dan(lop, h, c + dx * S, cy + dy * S)
        if "@mui_ten" in hinh:
            d = ImageDraw.Draw(lop)
            x0, y0 = c + S * 0.2, cy + S * 0.12
            w = S * 0.08
            d.polygon([(x0 - w, y0), (x0 + w, y0), (x0 + w, y0 - S * 0.12), (x0 + w * 2, y0 - S * 0.12),
                       (x0, y0 - S * 0.26), (x0 - w * 2, y0 - S * 0.12), (x0 - w, y0 - S * 0.12)],
                      fill=VANG, outline=DONG_TOI, width=int(S * 0.012))
    # hình không tràn khỏi vòng trong
    a = ImageChopsMul(lop.getchannel("A"), mat_na)
    lop.putalpha(a)
    im.alpha_composite(lop)
    if chu:
        d = ImageDraw.Draw(im)
        fs = int(S * (0.2 if len(chu) <= 3 else 0.15 if len(chu) <= 5 else 0.12))
        f = ImageFont.truetype(FONT, fs)
        bw = d.textlength(chu, font=f) + S * 0.1
        bh = S * 0.17
        y = S * 0.73
        d.rounded_rectangle((c - bw / 2, y, c + bw / 2, y + bh), radius=bh / 2, fill=SON_MAI, outline=DONG, width=int(S * 0.016))
        d.text((c, y + bh / 2), chu, font=f, fill=KEM, anchor="mm", stroke_width=int(S * 0.008), stroke_fill=SON_MAI_TOI)
    return im.resize((N, N), Image.LANCZOS)


def ImageChopsMul(a, b):
    from PIL import ImageChops
    return ImageChops.multiply(a, b)


def khoa(im):
    """Bản chưa mở: xám, tối, tương phản thấp (chuẩn Steam)."""
    a = im.getchannel("A")
    g = ImageOps.grayscale(im.convert("RGB"))
    g = ImageEnhance.Contrast(g).enhance(0.75)
    g = ImageEnhance.Brightness(g).enhance(0.55)
    out = Image.merge("RGBA", (g, g, g, a))
    return out


def main():
    ra = sys.argv[1] if len(sys.argv) > 1 else "thanh-tuu"
    os.makedirs(ra, exist_ok=True)
    open(os.path.join(ra, ".gdignore"), "w").close()
    for id_, hinh, chu, mau in BANG:
        im = ve_mot(id_, hinh, chu, mau)
        im.save(os.path.join(ra, id_ + ".png"))
        khoa(im).save(os.path.join(ra, id_ + "_khoa.png"))
        print("ok", id_)


if __name__ == "__main__":
    main()
