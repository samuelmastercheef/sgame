"""Vẽ bộ khung/nút NỔI 3D (kiểu đồ chơi vinyl) làm ảnh 9 mảnh cho Godot StyleBoxTexture.

Chạy:  <python có Pillow> cong-cu/ve_khung_noi.py assets/giao-dien
Ra:    <thư mục>/<kieu>/nut_<mau>_<trang_thai>.png, khung_<loai>.png, va manifest.json (lề 9 mảnh).

Hai kiểu để chủ dự án chọn:
  A  "Sơn mài nổi": viền nâu đậm, thân dày, vành đồng mảnh quanh mặt nút, khung giấy có vành đồng chạm.
  B  "Vinyl kẹo":   không viền đậm, màu kẹo tươi, mặt bóng dày như đồ chơi Pop Mart, khung bo tròn mập.
Mọi ảnh vẽ ở 4x rồi thu về 2x (khung logic 1x = nửa kích thước ảnh), nên nét mịn trên màn Retina.
"""
import json, math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops

SS = 4          # siêu lấy mẫu
OUTX = 1        # ảnh ra = 1x logic (lề 9 mảnh tính bằng px logic)

def hx(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def mix(c1, c2, t):
    return tuple(int(round(c1[i] * (1 - t) + c2[i] * t)) for i in range(4))

def dark(c, t):
    return mix(c, (20, 8, 2, c[3]), t)

def light(c, t):
    return mix(c, (255, 252, 240, c[3]), t)

def rr_mask(size, box, r):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle(box, r, fill=255)
    return m

def vgrad(size, box, c_top, c_bot):
    """Ảnh RGBA cỡ size, dải dọc từ c_top (box top) đến c_bot (box bottom)."""
    w, h = size
    g = Image.new("RGBA", (1, h))
    y0, y1 = box[1], box[3]
    for y in range(h):
        t = min(1, max(0, (y - y0) / max(1, (y1 - y0))))
        g.putpixel((0, y), mix(c_top, c_bot, t))
    return g.resize((w, h))

def paste_mask(dst, src, mask):
    dst.alpha_composite(Image.composite(src, Image.new("RGBA", dst.size, (0, 0, 0, 0)), mask))

def shrink(m, px):
    return m.filter(ImageFilter.MinFilter(px * 2 + 1)) if px > 0 else m

# ------------------------------------------------------------------ nút
def nut(face, w, h, r, depth, kieu, pressed=False, disabled=False, rim=None):
    """Trả về ảnh RGBA (đã thu 2x) và lề nội dung (logic px)."""
    W, H, R, D = w * SS, h * SS, r * SS, depth * SS
    S = SS          # 1 px logic = S px vẽ
    pad = 6 * S                 # chừa chỗ bóng đổ
    size = (W + pad * 2, H + pad * 2)
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    if disabled:
        face = hx("#9a8f84")
        rim = hx("#b9ada0") if rim else None
    press = D * 0.65 if pressed else 0
    x0, y0, x1, y1 = pad, pad, pad + W, pad + H
    top = y0 + press
    # bóng đổ mềm
    sh = rr_mask(size, (x0 + 2 * S, top + 4 * S, x1 - 2 * S, y1 + 3 * S - press * 0.4), R)
    sh = sh.filter(ImageFilter.GaussianBlur(3.5 * S))
    im.alpha_composite(Image.merge("RGBA", (*[Image.new("L", size, 0)] * 3, sh.point(lambda v: v * (0.45 if kieu == "A" else 0.32)))))
    body_box = (x0, top, x1, y1)
    face_box = (x0, top, x1, y1 - D + press)
    side = dark(face, 0.42 if kieu == "A" else 0.3)
    # viền đậm (A) hoặc thân trơn (B)
    outline = 3 * S if kieu == "A" else 0
    if outline:
        paste_mask(im, Image.new("RGBA", size, hx("#2e1408")), rr_mask(size, body_box, R))
    inner_body = (body_box[0] + outline, body_box[1] + outline, body_box[2] - outline, body_box[3] - outline)
    paste_mask(im, vgrad(size, inner_body, dark(side, -0.1) if False else side, dark(side, 0.25)), rr_mask(size, inner_body, R - outline))
    fb = (face_box[0] + outline, face_box[1] + outline, face_box[2] - outline, face_box[3] - outline)
    fmask = rr_mask(size, fb, R - outline)
    # vành đồng quanh mặt (A)
    if rim is not None:
        paste_mask(im, vgrad(size, fb, light(rim, 0.35), dark(rim, 0.25)), fmask)
        rw = 3 * S
        fb2 = (fb[0] + rw, fb[1] + rw, fb[2] - rw, fb[3] - rw)
        fmask2 = rr_mask(size, fb2, R - outline - rw)
    else:
        fb2, fmask2 = fb, fmask
    paste_mask(im, vgrad(size, fb2, light(face, 0.18 if kieu == "A" else 0.28), dark(face, 0.08)), fmask2)
    # bóng mặt dưới (tối nhẹ đáy mặt nút) để mặt cong như vinyl
    low = Image.new("L", size, 0)
    ImageDraw.Draw(low).rounded_rectangle((fb2[0], (fb2[1] + fb2[3]) / 2, fb2[2], fb2[3]), R, fill=60 if kieu == "A" else 45)
    low = ImageChops.multiply(low.filter(ImageFilter.GaussianBlur(4 * S)), fmask2)
    im.alpha_composite(Image.merge("RGBA", (*[Image.new("L", size, 0)] * 3, low)))
    # vệt bóng trên (gloss)
    gl = Image.new("L", size, 0)
    gh = (fb2[3] - fb2[1]) * (0.42 if kieu == "A" else 0.5)
    inset = (6 if kieu == "A" else 5) * S
    ImageDraw.Draw(gl).rounded_rectangle((fb2[0] + inset, fb2[1] + 2.5 * S, fb2[2] - inset, fb2[1] + gh), max(4, R * 0.7), fill=255)
    gl = gl.filter(ImageFilter.GaussianBlur(1.6 * S))
    grad = vgrad(size, (0, fb2[1], 0, fb2[1] + gh), (255, 255, 255, 255 if kieu == "B" else 200), (255, 255, 255, 0)).split()[3]
    gl = ImageChops.multiply(ImageChops.multiply(gl, grad), fmask2).point(lambda v: v * (0.55 if kieu == "B" else 0.42))
    im.alpha_composite(Image.merge("RGBA", (Image.new("L", size, 255),) * 3 + (gl,)))
    # chấm sáng nhỏ góc trên trái (B: đặc trưng nhựa bóng)
    if kieu == "B":
        dot = Image.new("L", size, 0)
        dr = ImageDraw.Draw(dot)
        cx, cy = fb2[0] + R * 0.75, fb2[1] + R * 0.55
        dr.ellipse((cx - 3 * S, cy - 2.2 * S, cx + 7 * S, cy + 2.8 * S), fill=210)
        im.alpha_composite(Image.merge("RGBA", (Image.new("L", size, 255),) * 3 + (dot.filter(ImageFilter.GaussianBlur(0.8 * S)),)))
    out = im.resize((size[0] // SS, size[1] // SS), Image.LANCZOS)
    # lề (logic px): 9 mảnh phải ôm trọn góc bo + độ dày thân
    p = pad // S
    margins = dict(left=p + r + 2, right=p + r + 2, top=p + r + 2, bottom=p + max(r, depth) + 4)
    content = dict(left=p + 14, right=p + 14, top=p + 8 + (press // S if pressed else 0) + (3 if kieu == "A" else 0),
                   bottom=p + depth + 8 - (press // S if pressed else 0))
    return out, margins, content, p

# ------------------------------------------------------------------ hoạ tiết Đông Sơn (vẽ nét)
def sun(dr, cx, cy, r, col, rays=14, S=1):
    dr.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=max(1, int(r * 0.12)))
    pts = []
    for i in range(rays * 2):
        a = math.pi * i / rays - math.pi / 2
        rr = r * (0.82 if i % 2 == 0 else 0.3)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    dr.polygon(pts, fill=col)
    dr.ellipse((cx - r * 0.22, cy - r * 0.22, cx + r * 0.22, cy + r * 0.22), fill=col)

def circles_band(dr, x0, x1, y, r, col, w):
    n = max(1, int((x1 - x0) // (r * 3)))
    step = (x1 - x0) / n
    for i in range(n):
        cx = x0 + step * (i + 0.5)
        dr.ellipse((cx - r, y - r, cx + r, y + r), outline=col, width=w)
        dr.ellipse((cx - r * 0.35, y - r * 0.35, cx + r * 0.35, y + r * 0.35), fill=col)

def khung(kieu, loai):
    """Khung bảng (panel). loai: giay (kem), toi (sơn mài sẫm), the (ô thẻ nhỏ)."""
    S = SS
    w, h = (220, 220) if loai != "the" else (120, 120)
    r = (26 if kieu == "A" else 34) if loai != "the" else (16 if kieu == "A" else 22)
    W, H, R = w * S, h * S, r * S
    pad = 5 * S
    size = (W + pad * 2, H + pad * 2)
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    x0, y0, x1, y1 = pad, pad, pad + W, pad + H
    depth = (8 if kieu == "A" else 10) * S if loai != "the" else 6 * S
    sh = rr_mask(size, (x0 + 2 * S, y0 + 4 * S, x1 - 2 * S, y1 + 3 * S), R).filter(ImageFilter.GaussianBlur(2.5 * S))
    im.alpha_composite(Image.merge("RGBA", (*[Image.new("L", size, 0)] * 3, sh.point(lambda v: v * 0.42))))
    if loai == "toi":
        face, rim = hx("#5a1e10"), hx("#d6a03a")
    elif kieu == "A":
        face, rim = hx("#f6e8c8"), hx("#cf9434")
    else:
        face, rim = hx("#fff3dc"), hx("#ef8a5c")
    if kieu == "A":
        paste_mask(im, Image.new("RGBA", size, hx("#2e1408")), rr_mask(size, (x0, y0, x1, y1), R))
        o = 3 * S
    else:
        o = 0
    # thân (độ dày)
    b = (x0 + o, y0 + o, x1 - o, y1 - o)
    paste_mask(im, Image.new("RGBA", size, dark(rim, 0.4)), rr_mask(size, b, R - o))
    # vành nổi (gờ) có sáng trên tối dưới
    fb = (b[0], b[1], b[2], b[3] - depth)
    paste_mask(im, vgrad(size, fb, light(rim, 0.4), dark(rim, 0.15)), rr_mask(size, fb, R - o))
    rw = (13 if kieu == "A" else 12) * S if loai != "the" else 5 * S
    fmask = rr_mask(size, fb, R - o)
    ib = (fb[0] + rw, fb[1] + rw, fb[2] - rw, fb[3] - rw)
    # bóng vành trên (cắt theo vành, không lem ra góc)
    gl = Image.new("L", size, 0)
    ImageDraw.Draw(gl).rounded_rectangle((fb[0] + 3 * S, fb[1] + 1.5 * S, fb[2] - 3 * S, fb[1] + rw * 0.75), R * 0.8, fill=140)
    gl = ImageChops.multiply(gl.filter(ImageFilter.GaussianBlur(1.5 * S)), fmask)
    im.alpha_composite(Image.merge("RGBA", (Image.new("L", size, 255),) * 3 + (gl,)))
    dr = ImageDraw.Draw(im)
    p_ = pad // S
    m_ = p_ + r + 4
    if loai != "the":
        # dải hoa văn Đông Sơn trên vành trên + dưới: A vòng tròn tiếp tuyến chạm chìm, B chấm tròn nổi.
        # Chu kỳ chia hết phần giữa 9 mảnh để Godot lặp (TILE_FIT) không bị gãy.
        mid = (w + 2 * p_) - 2 * m_
        n = max(1, round(mid / 16)); per = mid / n
        col = dark(rim, 0.42) if kieu == "A" else light(rim, 0.6)
        for yy in (fb[1] + rw / 2, fb[3] - rw / 2):
            k = -3
            while True:
                cx = (m_ + per * (k + 0.5)) * S
                if cx > size[0]:
                    break
                k += 1
                if cx < fb[0] + R * 0.95 or cx > fb[2] - R * 0.95:
                    continue
                cr = rw * 0.3
                if kieu == "A":
                    dr.ellipse((cx - cr, yy - cr, cx + cr, yy + cr), outline=col, width=int(1.3 * S))
                    dr.ellipse((cx - cr * 0.3, yy - cr * 0.3, cx + cr * 0.3, yy + cr * 0.3), fill=col)
                else:
                    dr.ellipse((cx - cr * 0.55, yy - cr * 0.55, cx + cr * 0.55, yy + cr * 0.55), fill=col)
    # rãnh trong (bóng hõm) rồi mặt
    paste_mask(im, Image.new("RGBA", size, dark(rim, 0.5)), rr_mask(size, ib, max(4, R - rw)))
    ib2 = (ib[0], ib[1] + 2 * S, ib[2], ib[3])
    paste_mask(im, vgrad(size, ib2, dark(face, 0.06), face), rr_mask(size, ib2, max(4, R - rw)))
    # 4 núm đồng ở góc, mặt trời 8 tia chạm nổi (A); núm kẹo tròn (B)
    if loai != "the":
        mr = rw * 0.95
        for cx, cy in [(fb[0] + R * 0.42, fb[1] + R * 0.42), (fb[2] - R * 0.42, fb[1] + R * 0.42),
                       (fb[0] + R * 0.42, fb[3] - R * 0.42), (fb[2] - R * 0.42, fb[3] - R * 0.42)]:
            mm = Image.new("L", size, 0); ImageDraw.Draw(mm).ellipse((cx - mr, cy - mr + S, cx + mr, cy + mr + S), fill=255)
            im.alpha_composite(Image.merge("RGBA", (*[Image.new("L", size, 0)] * 3, mm.filter(ImageFilter.GaussianBlur(1.2 * S)).point(lambda v: v * 0.5))))
            base = hx("#e6b24a") if kieu == "A" else hx("#ffd36a")
            mm = Image.new("L", size, 0); ImageDraw.Draw(mm).ellipse((cx - mr, cy - mr, cx + mr, cy + mr), fill=255)
            paste_mask(im, vgrad(size, (0, cy - mr, 0, cy + mr), light(base, 0.45), dark(base, 0.2)), mm)
            if kieu == "A":
                sun(dr, cx, cy, mr * 0.62, dark(base, 0.45), rays=8)
            else:
                dr.ellipse((cx - mr * 0.45, cy - mr * 0.6, cx - mr * 0.05, cy - mr * 0.25), fill=(255, 255, 255, 200))
    out = im.resize((size[0] // SS, size[1] // SS), Image.LANCZOS)
    p = pad // S
    m = p + r + 4
    margins = dict(left=m, right=m, top=m, bottom=m + depth // S)
    cpad = p + rw // S + (4 if loai != "the" else 4)
    content = dict(left=cpad, right=cpad, top=cpad, bottom=cpad + depth // S)
    return out, margins, content

def tron(face, d, kieu, pressed=False):
    """Nút tròn (tạm dừng, đóng, quay lại) – cùng kiểu với nút dài."""
    im, m, c, p = nut(face, d, d, d // 2 - 1, 8 if kieu == "A" else 9, kieu, pressed, rim=hx("#e2ae4a") if kieu == "A" else None)
    return im, m, c

MAU = {
    "A": {"do": "#b5291d", "ngoc": "#1f9488", "la": "#4f8a2a", "vang": "#e0a42e", "kem": "#efdcb4", "toi": "#4a1a0e"},
    "B": {"do": "#ec4127", "ngoc": "#16b3a0", "la": "#5cb83a", "vang": "#ffb81f", "kem": "#fff1d6", "toi": "#6e2c1c"},
}

def main(out_root):
    man = {}
    for kieu in ("A", "B"):
        d = os.path.join(out_root, kieu)
        os.makedirs(d, exist_ok=True)
        man[kieu] = {}
        for ten, hexcol in MAU[kieu].items():
            for tt in ("thuong", "an", "tat"):
                rim = hx("#e2ae4a") if (kieu == "A" and ten not in ("vang", "kem")) else None
                im, m, c, p = nut(hx(hexcol), 150, 84, 22 if kieu == "A" else 30, 10 if kieu == "A" else 12, kieu,
                                  pressed=(tt == "an"), disabled=(tt == "tat"), rim=rim)
                f = f"nut_{ten}_{tt}.png"
                im.save(os.path.join(d, f))
                man[kieu][f] = dict(margin=m, content=c)
        for ten, hexcol in MAU[kieu].items():
            for tt in ("thuong", "an"):
                im, m, c = tron(hx(hexcol), 72, kieu, pressed=(tt == "an"))
                f = f"tron_{ten}_{tt}.png"; im.save(os.path.join(d, f)); man[kieu][f] = dict(margin=m, content=c)
        for loai in ("giay", "toi", "the"):
            im, m, c = khung(kieu, loai)
            f = f"khung_{loai}.png"; im.save(os.path.join(d, f)); man[kieu][f] = dict(margin=m, content=c)
    with open(os.path.join(out_root, "manifest.json"), "w") as fh:
        json.dump(man, fh, indent=1)
    print("xong", out_root)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "assets/giao-dien")
