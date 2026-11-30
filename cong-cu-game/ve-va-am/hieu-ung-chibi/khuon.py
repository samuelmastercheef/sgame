# Khuôn hiệu ứng theo LOẠI CHIÊU (khớp kind trong hero_data.gd) + HÌNH CHỮ KÝ của từng tướng.
# Mỗi khuôn: f(t) -> {'ground','back','air'}; tham số: el (hệ), motif (hàm vẽ chữ ký), bac (0 thường .. 3 chiêu cuối).
import math, numpy as np
from toonfx import *
from hieu_ung import mat_troi_dong, hinh_cham

PAL['dua_do'] = {k: hx(v) for k, v in dict(o='#6E1020', d='#D23445', m='#FF5468', l='#FF9AA6', c='#FFE1E4').items()}
PAL['hat'] = {k: hx(v) for k, v in dict(o='#140C08', d='#2A1A12', m='#3A261C', l='#5A4033', c='#7A5A48').items()}
PAL['dem'] = {k: hx(v) for k, v in dict(o='#1C1A4A', d='#3A3A9A', m='#6A6AD8', l='#A8A8FF', c='#E8E8FF').items()}
PAL['hoi'] = PAL['moc']

class L:
    """Nhóm mặt nạ theo bảng màu, vẽ theo thứ tự thêm vào."""
    def __init__(self): self.d = {}
    def __getitem__(self, k):
        if k not in self.d: self.d[k] = M()
        return self.d[k]
    def render(self, base=None, **kw):
        g = blank() if base is None else base
        for k, m in self.d.items():
            if m.arr().any(): g = over(g, toon(m, PAL[k], **kw))
        return g

# ================================================================ HÌNH CHỮ KÝ
def rot_pts(pts, cx, cy, a):
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca) for x, y in pts]

def m_lua(Ly, el, cx, cy, s, rot): flame3(Ly[el], cx, cy, s * 0.7, s * 1.1, 0, int(rot * 3))
def m_tre(Ly, el, cx, cy, s, rot):   # đốt tre xanh có mắt tre
    w, h = s * 0.32, s * 1.1
    pts = rot_pts([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)], cx, cy, rot)
    Ly['moc'].poly(pts)
    for k in (-0.18, 0.18):
        q = rot_pts([(cx - w * 0.62, cy + h * k - s * 0.04), (cx + w * 0.62, cy + h * k - s * 0.04), (cx + w * 0.62, cy + h * k + s * 0.04), (cx - w * 0.62, cy + h * k + s * 0.04)], cx, cy, rot)
        Ly['moc'].poly(q)
def m_banh(Ly, el, cx, cy, s, rot):  # bánh chưng vuông lá dong + lạt
    r = s * 0.42
    pts = rot_pts([(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy + r), (cx - r, cy + r)], cx, cy, rot)
    Ly['moc'].poly(pts)
    for a in (0, math.pi / 2):
        q = rot_pts([(cx - r * 1.05, cy - s * 0.04), (cx + r * 1.05, cy - s * 0.04), (cx + r * 1.05, cy + s * 0.04), (cx - r * 1.05, cy + s * 0.04)], cx, cy, rot + a)
        Ly['tho'].poly(q)
def m_banh_day(Ly, el, cx, cy, s, rot):
    Ly['khoi'].circle(cx, cy, s * 0.45)
def m_long_hac(Ly, el, cx, cy, s, rot):  # lông hạc: lá dài + cuống
    Ly['khoi'].poly(leaf(cx, cy, s * 1.1, s * 0.36, rot))
    Ly[el].line([(cx - math.cos(rot) * s * 0.62, cy - math.sin(rot) * s * 0.62), (cx + math.cos(rot) * s * 0.3, cy + math.sin(rot) * s * 0.3)], s * 0.06)
def m_trung(Ly, el, cx, cy, s, rot):
    Ly['khoi'].ellipse(cx, cy, s * 0.36, s * 0.46)
    Ly[el].poly([(cx - s * 0.36, cy), (cx - s * 0.2, cy - s * 0.1), (cx, cy + s * 0.02), (cx + s * 0.18, cy - s * 0.1), (cx + s * 0.36, cy), (cx + s * 0.3, cy + s * 0.06), (cx - s * 0.3, cy + s * 0.06)])
def m_la_da(Ly, el, cx, cy, s, rot):   # lá đa hình tim, đuôi nhọn
    pts = []
    for i in range(40):
        a = i / 40 * math.tau
        x = 16 * math.sin(a) ** 3; y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((cx + x / 17 * s * 0.45, cy + y / 17 * s * 0.45))
    Ly['moc'].poly(rot_pts(pts, cx, cy, rot + math.pi))
def m_trang(Ly, el, cx, cy, s, rot):
    m = M().circle(cx, cy, s * 0.5); m.cut(M().circle(cx + s * 0.22, cy - s * 0.1, s * 0.44))
    Ly['kim'].im.paste(255, mask=m.im)
def m_sao4(Ly, el, cx, cy, s, rot): Ly[el].poly(star(cx, cy, s * 0.55, s * 0.13, 4, rot))
def m_riu(Ly, el, cx, cy, s, rot):    # lưỡi rìu
    pts = [(cx - s * 0.1, cy - s * 0.15), (cx + s * 0.4, cy - s * 0.45), (cx + s * 0.5, cy), (cx + s * 0.4, cy + s * 0.45), (cx - s * 0.1, cy + s * 0.15)]
    Ly[el].poly(rot_pts(pts, cx, cy, rot))
    Ly['tho'].line(rot_pts([(cx - s * 0.55, cy), (cx, cy)], cx, cy, rot), s * 0.1)
def m_not_nhac(Ly, el, cx, cy, s, rot):
    Ly[el].ellipse(cx - s * 0.12, cy + s * 0.25, s * 0.18, s * 0.13)
    Ly[el].line([(cx + s * 0.04, cy + s * 0.22), (cx + s * 0.04, cy - s * 0.4)], s * 0.07)
    Ly[el].poly([(cx + s * 0.04, cy - s * 0.42), (cx + s * 0.32, cy - s * 0.25), (cx + s * 0.3, cy - s * 0.1), (cx + s * 0.04, cy - s * 0.22)])
def m_ten(Ly, el, cx, cy, s, rot):    # tên đồng mũi tam giác
    Ly['dong'].poly(rot_pts([(cx + s * 0.55, cy), (cx + s * 0.15, cy - s * 0.2), (cx + s * 0.15, cy + s * 0.2)], cx, cy, rot))
    Ly['tho'].line(rot_pts([(cx - s * 0.5, cy), (cx + s * 0.18, cy)], cx, cy, rot), s * 0.07)
    Ly[el].poly(rot_pts([(cx - s * 0.5, cy), (cx - s * 0.62, cy - s * 0.15), (cx - s * 0.32, cy - s * 0.02), (cx - s * 0.32, cy + s * 0.02), (cx - s * 0.62, cy + s * 0.15)], cx, cy, rot))
def m_mong_rua(Ly, el, cx, cy, s, rot):
    Ly['dong'].ellipse(cx, cy + s * 0.1, s * 0.35, s * 0.25)
    for i in range(3):
        a = -math.pi / 2 + (i - 1) * 0.5
        Ly['dong'].poly(drop(cx + math.cos(a) * s * 0.3, cy + math.sin(a) * s * 0.3, s * 0.12, a, 2.4))
def m_giot(Ly, el, cx, cy, s, rot): Ly['thuy'].poly(drop(cx, cy, s * 0.32, rot - math.pi / 2, 2.2))
def m_gon(Ly, el, cx, cy, s, rot):
    m = M().circle(cx, cy, s * 0.5); m.cut(M().circle(cx, cy, s * 0.36)); m.circle(cx, cy, s * 0.14)
    Ly['thuy'].im.paste(255, mask=m.im)
def m_bong(Ly, el, cx, cy, s, rot):   # bong bóng + sao nhỏ
    Ly['thuy'].circle(cx, cy, s * 0.4)
    Ly['kim'].poly(star(cx + s * 0.38, cy - s * 0.38, s * 0.2, s * 0.06, 4, 0))
def m_chim(Ly, el, cx, cy, s, rot):   # chim vàng anh chibi: thân tròn + cánh
    Ly['kim'].ellipse(cx, cy, s * 0.36, s * 0.28)
    Ly['kim'].poly(rot_pts([(cx - s * 0.05, cy - s * 0.05), (cx - s * 0.5, cy - s * 0.5), (cx + s * 0.15, cy - s * 0.12)], cx, cy, rot * 0.2))
    Ly['hoa'].poly([(cx + s * 0.34, cy - s * 0.04), (cx + s * 0.55, cy + s * 0.02), (cx + s * 0.34, cy + s * 0.1)])
def m_qua_thi(Ly, el, cx, cy, s, rot):
    Ly['kim'].circle(cx, cy + s * 0.05, s * 0.42)
    Ly['moc'].poly(star(cx, cy - s * 0.35, s * 0.22, s * 0.08, 4, rot))
def m_non(Ly, el, cx, cy, s, rot):    # nón lá nhìn ngang
    Ly['tho'].poly([(cx, cy - s * 0.42), (cx + s * 0.6, cy + s * 0.2), (cx - s * 0.6, cy + s * 0.2)])
    Ly['tho'].ellipse(cx, cy + s * 0.2, s * 0.6, s * 0.08)
def m_da(Ly, el, cx, cy, s, rot): Ly['tho'].poly(rock(cx, cy, s * 0.45, np.random.default_rng(int(abs(rot) * 100) % 97), 6, rot))
def m_nui(Ly, el, cx, cy, s, rot):    # núi tam đỉnh có tuyết kem
    Ly['tho'].poly([(cx - s * 0.6, cy + s * 0.35), (cx - s * 0.25, cy - s * 0.2), (cx - s * 0.05, cy + s * 0.05), (cx + s * 0.15, cy - s * 0.45), (cx + s * 0.6, cy + s * 0.35)])
    Ly['khoi'].poly([(cx + s * 0.15, cy - s * 0.45), (cx + s * 0.27, cy - s * 0.25), (cx + s * 0.15, cy - s * 0.3), (cx + s * 0.04, cy - s * 0.25)])
def m_dua(Ly, el, cx, cy, s, rot):    # miếng dưa hấu: vỏ xanh, ruột đỏ, hạt đen
    rind = M().poly(crescent(cx, cy - s * 0.25, s * 0.62, s * 0.62, 0.15, math.pi - 0.15, taper=False))
    Ly['moc'].circle(cx, cy - s * 0.25, s * 0.62); Ly['moc'].cut(M().poly([(cx - s, cy - s * 1.2), (cx + s, cy - s * 1.2), (cx + s, cy - s * 0.25), (cx - s, cy - s * 0.25)]))
    Ly['dua_do'].circle(cx, cy - s * 0.25, s * 0.5); Ly['dua_do'].cut(M().poly([(cx - s, cy - s * 1.2), (cx + s, cy - s * 1.2), (cx + s, cy - s * 0.25), (cx - s, cy - s * 0.25)]))
    for i in range(3):
        Ly['hat'].ellipse(cx - s * 0.2 + i * s * 0.2, cy - s * 0.02 + (i % 2) * s * 0.08, s * 0.035, s * 0.055)
def m_sen(Ly, el, cx, cy, s, rot):    # hoa sen 5 cánh
    for i in range(5):
        a = -math.pi / 2 + (i - 2) * 0.55
        Ly['nguy' if False else 'dua_do'].poly(leaf(cx + math.cos(a) * s * 0.25, cy + math.sin(a) * s * 0.25, s * 0.6, s * 0.3, a))
    Ly['kim'].circle(cx, cy, s * 0.13)
def m_huong(Ly, el, cx, cy, s, rot):  # khói hương cuộn tròn
    for i in range(3):
        Ly['khoi'].circle(cx + math.cos(rot + i * 2.1) * s * 0.18, cy - i * s * 0.22, s * (0.22 - i * 0.04))
def m_sao_dem(Ly, el, cx, cy, s, rot): Ly['dem'].poly(star(cx, cy, s * 0.5, s * 0.22, 5, rot))

# ================================================================ khuôn chung
def flash(g, el, x, y, r, t, t1=0.12):
    if t < t1:
        fm = M().circle(x, y, r * out_cubic(seg(t, 0, t1)))
        g = over(g, toon(fm, dict(PAL[el], m=PAL[el]['c']), flat=True, ow=0, alpha=0.85))
    return g

def seal(t, el, s0=0.95, t0=0.0, t1=0.3, t2=0.82):
    s = s0 * out_back(seg(t, t0, t1), 1.3) * (1 - in_cubic(seg(t, t2, 1.0)))
    return toon(mat_troi_dong(M(), s, t * 0.8), PAL['dong'], flat=True, ow=0.01) if s > 0.02 else None

def vong(t, el, r0, r1, w=0.06, t0=0, t1=0.7, alpha=1.0):
    k = out_cubic(seg(t, t0, t1)); r = r0 + (r1 - r0) * k; ww = w * (1 - k) + 0.012
    if 0 < k < 0.995:
        m = M().circle(0, 0, r); m.cut(M().circle(0, 0, max(0, r - ww)))
        return toon(m, PAL[el], flat=True, ow=0.008, alpha=alpha)
    return None

def add(g, x):
    return g if x is None else over(g, x)

def burst_motifs(Ly, motif, el, t, n, r0, r1, s, t0=0.1, t1=1.0, cy=0.0, rot0=0.0, flat=0.55, grav=0.0):
    u = seg(t, t0, t1)
    if u <= 0 or u >= 1: return
    for i in range(n):
        a = rot0 + i * math.tau / n
        r = r0 + (r1 - r0) * out_cubic(u)
        ss = s * out_back(seg(u, 0, 0.25)) * (1 - in_cubic(seg(u, 0.55, 1)))
        if ss > 0.01: motif(Ly, el, math.cos(a) * r, cy + math.sin(a) * r * flat + grav * u * u, ss, a + u * 3)

# ---- đòn thường
def k_dam(el, motif, bac=0, **o):     # giao: đâm thẳng
    def f(t):
        g = blank(); head = 0.92; tail = -0.55 + 1.5 * in_cubic(seg(t, 0.12, 0.6)); grow = out_back(seg(t, 0, 0.12))
        if tail < head - 0.05 and grow > 0:
            Lw = head - tail; w = 0.22 * grow * (1 - 0.6 * seg(t, 0.3, 0.6)); pts = []
            for i in range(31):
                u = i / 30; pts.append((tail + Lw * u, -w * math.sin(u * math.pi) ** 0.7 * (0.3 + 0.7 * u)))
            for i in range(31):
                u = 1 - i / 30; pts.append((tail + Lw * u, w * 0.7 * math.sin(u * math.pi) ** 0.7 * (0.3 + 0.7 * u)))
            g = over(g, toon(M().poly(pts), PAL[el], light=(0.2, -1), hl=0.03, core=0.06))
        Ly = L(); s = 0.36 * out_back(seg(t, 0.06, 0.25)) * (1 - in_cubic(seg(t, 0.35, 0.85)))
        if s > 0.02: motif(Ly, el, 0.82, 0, s, 0.3)
        return {'air': Ly.render(g, ow=0.011, hl=0.03, core=0.06, rim=0.014)}
    return f

def k_chem(el, motif, bac=0, arc=3.0, r=0.8, w=0.3, **o):   # riu/quet: vệt chém cung
    def f(t):
        g = blank(); a0 = -math.pi / 2 - arc / 2 - 0.4
        sw = arc * out_cubic(seg(t, 0, 0.22)); tc = arc * in_cubic(seg(t, 0.25, 0.75))
        if sw - tc > 0.05:
            g = over(g, toon(M().poly(crescent(0, 0.05, r, w, a0 + tc, a0 + sw)), PAL[el], light=(0, -1), hl=0.035, core=0.08))
        Ly = L()
        for i in range(4 if bac else 2):
            u = seg(t, 0.1 + 0.07 * i, 0.6 + 0.07 * i)
            if 0 < u < 1:
                a = a0 + arc * (0.25 + 0.22 * i); s = (0.3 if bac else 0.18) * math.sin(u * math.pi)
                motif(Ly, el, math.cos(a) * (r + 0.05), 0.05 + math.sin(a) * (r + 0.05), s, a)
        return {'air': Ly.render(g, ow=0.01, hl=0.02, core=0.05, rim=0.012)}
    return f

def k_nen(el, motif, bac=0, **o):     # gay: nện quanh mình
    def f(t):
        gr = add(add(blank(), vong(t, el, 0.15, 0.75, 0.09)), vong(t, el, 0.1, 0.5, 0.06, 0.1, 0.8))
        Ly = L(); burst_motifs(Ly, motif, el, t, 5, 0.25, 0.6, 0.22, 0.05, 0.9, cy=0.3, flat=0.5)
        return {'ground': gr, 'air': Ly.render(flash(blank(), el, 0, 0.3, 0.3, t), ow=0.01, hl=0.02, core=0.05, rim=0.012)}
    return f

def k_dan(el, motif, bac=0, n=1, spin=False, **o):  # ten/no/phep/banh: vật bay + vệt + trúng
    def f(t):
        Ly = L(); g = blank()
        u = seg(t, 0, 0.65)
        x = -0.75 + 1.5 * out_cubic(u) if False else -0.75 + 1.5 * u
        if u < 1:
            for j in range(3):   # vệt: bản sao nhỏ dần phía sau
                xx = x - 0.13 * (j + 1)
                if xx > -0.8: motif(Ly, el, xx, 0, 0.28 * (0.75 - 0.2 * j), (t * 12 if spin else 0))
            Ltr = Ly; Ly = L(); motif(Ly, el, x, 0, 0.34, (t * 12 if spin else 0))
            g = over(g, Ltr.render(ow=0.009, hl=0.02, no_core=True, alpha=0.6))
        else:
            v = seg(t, 0.65, 1.0); s = 0.4 * out_back(seg(v, 0, 0.4)) * (1 - in_cubic(seg(v, 0.5, 1)))
            if s > 0.02: hinh_cham(Ly[el], el if el in ('kim', 'hoa', 'moc', 'thuy', 'tho') else 'kim', 0.75, 0, s, 0.3)
        return {'air': Ly.render(g, ow=0.011, hl=0.025, core=0.06, rim=0.014)}
    return f

# ---- chiêu
def k_no_quanh(el, motif, bac=1, **o):   # nổ vòng quanh mình
    def f(t):
        gr = blank()
        if bac >= 3: gr = add(gr, seal(t, el))
        gr = add(gr, vong(t, el, 0.2, 0.95, 0.12)); gr = add(gr, vong(t, el, 0.1, 0.7, 0.07, 0.12, 0.85))
        Ly = L(); burst_motifs(Ly, motif, el, t, 8 if bac >= 2 else 6, 0.2, 0.85, 0.24, 0.05, 0.95, cy=0.25, flat=0.55)
        a = Ly.render(flash(blank(), el, 0, 0.25, 0.4 if bac >= 3 else 0.28, t), ow=0.011, hl=0.025, core=0.06, rim=0.014)
        return {'ground': gr, 'air': a}
    return f

def k_vung(el, motif, bac=1, **o):       # vùng kéo dài quanh mình (lặp)
    def f(t):
        s = out_back(seg(t, 0, 0.2), 1.3) * (1 - in_cubic(seg(t, 0.85, 1.0)))
        gr = blank(); back = blank(); air = blank()
        if bac >= 3: gr = add(gr, seal(t, el, 0.9, 0, 0.2, 0.85))
        if s > 0.02:
            m = M().circle(0, 0, 0.85 * s); m.cut(M().circle(0, 0, 0.75 * s))
            gr = over(gr, toon(m, PAL[el], flat=True, ow=0.01))
            gr = over(gr, toon(M().circle(0, 0, 0.75 * s), PAL[el], flat=True, ow=0, alpha=0.22))
            Lb, Lf = L(), L(); step = int(t * 16)
            for i in range(10):
                a = i * math.tau / 10 + t * 1.8
                x = math.cos(a) * 0.8 * s; y = 0.3 + math.sin(a) * 0.8 * s * 0.55
                ss = (0.2 + 0.04 * ((i + step) % 3)) * s
                motif(Lb if math.sin(a) < 0 else Lf, el, x, y - ss * 0.4, ss, a + step * 0.3)
            back = Lb.render(ow=0.011, hl=0.025, core=0.06, rim=0.014)
            air = Lf.render(ow=0.011, hl=0.025, core=0.06, rim=0.014)
        return {'ground': gr, 'back': back, 'air': air}
    return f

def k_loat(el, motif, bac=1, n=8, **o):  # bắn toả tròn
    def f(t):
        Ly = L(); u = seg(t, 0.05, 0.85)
        if 0 < u < 1:
            for i in range(n):
                a = i * math.tau / n
                r = 0.15 + 0.8 * u
                motif(Ly, el, math.cos(a) * r, 0.2 + math.sin(a) * r * 0.55, 0.28 * (1 - 0.4 * in_cubic(u)), a)
        gr = vong(t, el, 0.1, 0.5, 0.06, 0, 0.4)
        return {'ground': gr if gr is not None else blank(), 'air': Ly.render(flash(blank(), el, 0, 0.2, 0.25, t, 0.1), ow=0.01, hl=0.02, core=0.05, rim=0.012)}
    return f

def k_quat(el, motif, bac=1, n=9, spread=1.2, **o):  # bắn hình quạt về phía trước (phải)
    def f(t):
        Ly = L(); u = seg(t, 0.05, 0.8)
        if 0 < u < 1:
            for i in range(n):
                a = (i / (n - 1) - 0.5) * spread
                r = -0.5 + 1.35 * u + 0.5
                motif(Ly, el, -0.5 + math.cos(a) * r, math.sin(a) * r * 0.8, 0.2, a)
        return {'air': Ly.render(flash(blank(), el, -0.5, 0, 0.22, t, 0.1), ow=0.01, hl=0.02, core=0.05, rim=0.012)}
    return f

def k_lien_thanh(el, motif, bac=3, **o):   # bắn liên tục: dòng tên
    def f(t):
        Ly = L(); g = blank()
        for j in range(14):
            st = j * 0.05; u = seg(t, st, st + 0.32)
            if 0 < u < 1:
                yy = ((j * 37) % 7 - 3) * 0.07
                motif(Ly, el, -0.55 + 1.5 * u, yy, 0.2, 0)
        gr = seal(t, el, 0.9) if bac >= 3 else None
        return {'ground': gr if gr is not None else blank(), 'air': Ly.render(g, ow=0.01, hl=0.02, core=0.05, rim=0.012)}
    return f

def k_nem(el, motif, bac=1, **o):         # ném vòng cung xuống chỗ đông quái (bên phải)
    def f(t):
        Ly = L(); u = seg(t, 0, 0.45)
        gr = blank()
        if u < 1:
            x = -0.6 + 1.2 * u; y = -0.9 * math.sin(u * math.pi) + 0.25 * u
            motif(Ly, el, x * 0.5 + 0.3, y * 0.6, 0.38, u * 6)
        else:
            v = seg(t, 0.45, 1.0)
            gr = add(gr, vong(v, el, 0.1, 0.9, 0.12, 0, 0.8))
            burst_motifs(Ly, motif, el, v, 6, 0.15, 0.7, 0.18, 0, 1, cy=0.18, flat=0.5, grav=0.3)
            Ly2 = L(); hinh_cham(Ly2[el], el if el in PAL and el in ('kim','hoa','moc','thuy','tho') else 'tho', 0, 0.15, 0.5 * out_back(seg(v, 0, 0.25)) * (1 - in_cubic(seg(v, 0.3, 0.8))) + 1e-6, 0.2)
            return {'ground': gr, 'air': Ly2.render(Ly.render(ow=0.01, hl=0.02, core=0.05, rim=0.012), ow=0.011, hl=0.03, core=0.07)}
        return {'ground': gr, 'air': Ly.render(ow=0.011, hl=0.03, core=0.06, rim=0.014)}
    return f

def k_trieu_hoi(el, motif, bac=2, **o):  # triệu hồi: dấu tròn + khói bụp + chữ ký nảy ra
    def f(t):
        gr = blank()
        s = out_back(seg(t, 0, 0.25)) * (1 - in_cubic(seg(t, 0.8, 1)))
        if s > 0.02:
            m = M().circle(0, 0, 0.8 * s); m.cut(M().circle(0, 0, 0.72 * s))
            for i in range(8):
                a = i * math.tau / 8 + t
                m.circle(math.cos(a) * 0.62 * s, math.sin(a) * 0.62 * s, 0.05 * s)
            gr = over(gr, toon(m, PAL[el], flat=True, ow=0.01))
        if bac >= 3: gr = add(gr, seal(t, el, 0.95))
        Ly = L(); air = blank()
        for j, (px, py) in enumerate(((-0.45, 0.3), (0.45, 0.3), (0, 0.45), (0, 0.05))):
            v = seg(t, 0.15 + 0.08 * j, 0.7 + 0.08 * j)
            if 0 < v < 1:
                pm = M(); rr = 0.075 * out_back(seg(v, 0, 0.3)) * (1 - in_cubic(seg(v, 0.3, 0.8)))
                for i in range(5):
                    a = i * math.tau / 5
                    if rr > 0.01: pm.circle(px + math.cos(a) * 0.09 * (1 + v), py + math.sin(a) * 0.05 * (1 + v), rr)
                air = over(air, toon(pm, dict(PAL['khoi'], m=PAL[el]['c'], d=PAL[el]['l'], o=PAL[el]['o']), ow=0.009, hl=0.03, no_core=True))
                ms = 0.22 * out_back(seg(v, 0.15, 0.4)) * (1 - in_cubic(seg(v, 0.7, 1)))
                if ms > 0.02: motif(Ly, el, px, py - 0.12 - 0.15 * v, ms, 0)
        return {'ground': gr, 'air': Ly.render(air, ow=0.01, hl=0.02, core=0.05, rim=0.012)}
    return f

def k_thanh_luy(el, motif, bac=2, spiral=False, n=10, **o):  # tường chặn: khối trồi thành vòng
    def f(t):
        Lb, Lf = L(), L(); gr = blank()
        if bac >= 3: gr = add(gr, seal(t, el))
        for i in range(n):
            a = i * math.tau / n
            r = (0.45 + 0.4 * i / n) if spiral else 0.8
            up = out_back(seg(t, 0.03 * i, 0.25 + 0.03 * i)) * (1 - in_cubic(seg(t, 0.8, 1.0)))
            if up > 0.02:
                x = math.cos(a) * r; y = 0.3 + math.sin(a) * r * 0.55
                motif(Lb if math.sin(a) < 0 else Lf, el, x, y - 0.12 * up, 0.3 * up, 0)
        gr = add(gr, vong(t, 'tho' if el != 'kim' else 'dong', 0.3, 0.9, 0.05, 0, 0.5))
        return {'ground': gr, 'back': Lb.render(ow=0.011, hl=0.03, rim=0.02, no_core=True), 'air': Lf.render(ow=0.011, hl=0.03, rim=0.02, no_core=True)}
    return f

def k_hoi_mau(el, motif, bac=2, **o):   # hồi máu: vòng mềm + chữ ký bay lên + dấu cộng xanh lá
    def f(t):
        gr = blank()
        if bac >= 3: gr = add(gr, seal(t, el))
        gr = add(gr, vong(t, el, 0.3, 0.85, 0.08, 0, 0.9, 0.9))
        Ly = L()
        for i in range(6):
            v = seg(t, 0.05 + 0.08 * i, 0.6 + 0.08 * i)
            if 0 < v < 1:
                a = i * math.tau / 6
                x = math.cos(a) * 0.45; y = 0.3 + math.sin(a) * 0.25 - 0.8 * out_cubic(v)
                s = 0.2 * math.sin(v * math.pi)
                if i % 2 == 0:
                    Ly['hoi'].poly([(x - s * 0.15, y - s * 0.5), (x + s * 0.15, y - s * 0.5), (x + s * 0.15, y - s * 0.15), (x + s * 0.5, y - s * 0.15), (x + s * 0.5, y + s * 0.15), (x + s * 0.15, y + s * 0.15), (x + s * 0.15, y + s * 0.5), (x - s * 0.15, y + s * 0.5), (x - s * 0.15, y + s * 0.15), (x - s * 0.5, y + s * 0.15), (x - s * 0.5, y - s * 0.15), (x - s * 0.15, y - s * 0.15)])
                else: motif(Ly, el, x, y, s * 1.2, 0)
        return {'ground': gr, 'air': Ly.render(ow=0.01, hl=0.02, core=0.05, rim=0.012)}
    return f

def k_keo(el, motif, bac=1, **o):       # hút quái về tâm + choáng
    def f(t):
        Ly = L(); u = seg(t, 0, 0.55)
        gr = vong(t, el, 0.95, 0.15, 0.08, 0, 0.55) if t < 0.55 else None
        if u < 1:
            for i in range(8):
                a = i * math.tau / 8 + u * 2
                r = 0.85 * (1 - in_cubic(u)) + 0.1
                motif(Ly, el, math.cos(a) * r, 0.25 + math.sin(a) * r * 0.55, 0.22, a + math.pi)
        else:
            v = seg(t, 0.55, 1)
            s = 0.45 * out_back(seg(v, 0, 0.3)) * (1 - in_cubic(seg(v, 0.4, 1)))
            if s > 0.02: hinh_cham(Ly[el], el, 0, 0.25, s, 0)
            for i in range(3):
                a = v * 6 + i * math.tau / 3
                if v < 0.95: Ly['kim'].poly(star(math.cos(a) * 0.3, -0.05 + math.sin(a) * 0.1, 0.08, 0.035, 5, a))
        return {'ground': gr if gr is not None else blank(), 'air': Ly.render(ow=0.01, hl=0.02, core=0.05, rim=0.012)}
    return f

def k_duong_thang(el, motif, bac=2, roll=False, **o):   # đường xuyên dài về phía trước
    def f(t):
        gr = blank(); Ly = L()
        ext = out_cubic(seg(t, 0, 0.4)); fade = 1 - in_cubic(seg(t, 0.55, 1))
        if ext * fade > 0.02:
            w = 0.13 * fade; x1 = -0.85 + 1.75 * ext; pts = []
            for i in range(25):
                u = i / 24; pts.append((-0.85 + (x1 + 0.85) * u, -w * math.sin(u * math.pi) ** 0.6))
            for i in range(25):
                u = 1 - i / 24; pts.append((-0.85 + (x1 + 0.85) * u, w * math.sin(u * math.pi) ** 0.6))
            gr = over(gr, toon(M().poly(pts), PAL[el], flat=True, ow=0.01, alpha=0.7))
        if roll:
            x = -0.8 + 1.65 * out_cubic(seg(t, 0, 0.7))
            if t < 0.85: motif(Ly, el, x, 0, 0.42, t * 14)
        else:
            n = int(8 * ext)
            for i in range(n):
                up = out_back(seg(t, i * 0.04, 0.2 + i * 0.04)) * fade
                if up > 0.02: motif(Ly, el, -0.75 + i * 0.22, -0.05, 0.3 * up, math.pi / 2 if motif in (m_tre,) else 0)
        return {'ground': gr, 'air': Ly.render(ow=0.011, hl=0.03, core=0.06, rim=0.014)}
    return f

def k_mua_set(el, motif, bac=3, **o):   # mây toon + mưa + sét vàng
    def f(t):
        gr = add(blank(), seal(t, el, 0.9)) if bac >= 3 else blank()
        s = out_back(seg(t, 0, 0.2)) * (1 - in_cubic(seg(t, 0.85, 1)))
        air = blank()
        if s > 0.02:
            cm = M()
            for i, (x, y, r) in enumerate(((-0.35, -0.65, 0.2), (-0.1, -0.75, 0.26), (0.2, -0.7, 0.22), (0.42, -0.62, 0.16), (0.0, -0.58, 0.22))):
                cm.circle(x, y, r * s)
            air = over(air, toon(cm, dict(PAL['dem'], m=(122, 132, 176), l=(176, 186, 222), d=(84, 92, 140)), ow=0.012, hl=0.05, no_core=True))
            Ly = L()
            for j in range(10):
                v = (t * 3 + j * 0.137) % 1
                Ly['thuy'].poly(drop(-0.45 + j * 0.1, -0.45 + 1.0 * v, 0.03, -math.pi / 2, 2.6))
            step = int(t * 10)
            if step % 3 == 0:
                rr = np.random.default_rng(step)
                bx = rr.uniform(-0.4, 0.4)
                Ly['kim'].poly(bolt(bx, -0.5, bx + rr.uniform(-0.1, 0.1), 0.4, 0.07, rr, 5))
            air = Ly.render(air, ow=0.01, hl=0.02, core=0.045, rim=0.012)
        return {'ground': gr, 'air': air}
    return f

def k_so_hai(el, motif, bac=3, **o):    # sóng âm làm quái sợ: vòng cung + nốt nhạc
    def f(t):
        gr = add(blank(), seal(t, el, 0.95)) if bac >= 3 else blank()
        for j in range(3):
            gr = add(gr, vong(t, el, 0.2, 1.0, 0.07, j * 0.15, 0.6 + j * 0.15))
        Ly = L(); burst_motifs(Ly, m_not_nhac, el, t, 6, 0.25, 0.8, 0.36, 0.1, 1.0, cy=0.15, flat=0.55)
        return {'ground': gr, 'air': Ly.render(ow=0.01, hl=0.02, core=0.05, rim=0.012)}
    return f

def k_bat_tu(el, motif, bac=3, **o):    # bất tử: vòm bong bóng + chữ ký quay quanh + đòn đánh xuống
    def f(t):
        gr = add(blank(), seal(t, el, 0.9, 0, 0.2, 0.85))
        s = out_back(seg(t, 0, 0.2)) * (1 - in_cubic(seg(t, 0.85, 1)))
        air = blank(); back = blank()
        if s > 0.02:
            dome = M().ellipse(0, 0.05, 0.42 * s, 0.5 * s); dome.cut(M().ellipse(0, 0.05, 0.395 * s, 0.475 * s))
            air = over(air, toon(dome, dict(PAL[el], m=PAL[el]['l']), flat=True, ow=0.004, alpha=0.5))
            back = over(back, toon(M().ellipse(0, 0.05, 0.4 * s, 0.48 * s), PAL[el], flat=True, ow=0, alpha=0.18))
            Lb, Lf = L(), L()
            for i in range(5):
                a = i * math.tau / 5 + t * 5
                motif(Lb if math.sin(a) < 0 else Lf, el, math.cos(a) * 0.62 * s, 0.25 + math.sin(a) * 0.25 * s, 0.2 * s, a)
            back = Lb.render(back, ow=0.01, hl=0.02, core=0.05, rim=0.012); air = Lf.render(air, ow=0.01, hl=0.02, core=0.05, rim=0.012)
        return {'ground': gr, 'back': back, 'air': air}
    return f

def k_bumerang(el, motif, bac=1, n=2, **o):   # ném đi rồi quay về theo hình elip
    def f(t):
        Ly = L(); Ltr = L(); u = seg(t, 0, 0.9)
        if u < 1:
            for k in range(n):
                ph = u * math.tau + k * math.pi
                x = 0.45 + 0.42 * math.cos(ph + math.pi); y = 0.0 + 0.35 * math.sin(ph + math.pi) * (1 if k == 0 else -1)
                for j in range(1, 3):
                    p2 = ph - j * 0.25
                    motif(Ltr, el, 0.45 + 0.42 * math.cos(p2 + math.pi), 0.35 * math.sin(p2 + math.pi) * (1 if k == 0 else -1), 0.24 - 0.05 * j, t * 20)
                motif(Ly, el, x, y, 0.3, t * 20)
        g = Ltr.render(ow=0.009, hl=0.02, no_core=True, alpha=0.55)
        return {'air': Ly.render(g, ow=0.011, hl=0.025, core=0.06, rim=0.014)}
    return f

KHUON = {'giao': k_dam, 'riu': k_chem, 'gay': k_nen, 'ten': k_dan, 'no': k_dan, 'phep': k_dan, 'banh': k_dan,
         'no_quanh': k_no_quanh, 'quet': k_chem, 'vung': k_vung, 'loat': k_loat, 'quat': k_quat, 'nem': k_nem,
         'trieu_hoi': k_trieu_hoi, 'thanh_luy': k_thanh_luy, 'hoi_mau': k_hoi_mau, 'keo': k_keo,
         'duong_thang': k_duong_thang, 'mua_set': k_mua_set, 'so_hai': k_so_hai, 'lien_thanh': k_lien_thanh,
         'bat_tu': k_bat_tu, 'bumerang': k_bumerang}

def m_thanh(Ly, el, cx, cy, s, rot):  # đoạn thành đất có răng cưa
    w, h = s * 0.5, s * 0.55
    Ly['tho'].poly([(cx - w, cy + h * 0.5), (cx - w, cy - h * 0.5), (cx - w * 0.6, cy - h * 0.5), (cx - w * 0.6, cy - h * 0.75), (cx - w * 0.2, cy - h * 0.75), (cx - w * 0.2, cy - h * 0.5), (cx + w * 0.2, cy - h * 0.5), (cx + w * 0.2, cy - h * 0.75), (cx + w * 0.6, cy - h * 0.75), (cx + w * 0.6, cy - h * 0.5), (cx + w, cy - h * 0.5), (cx + w, cy + h * 0.5)])
def m_co(Ly, el, cx, cy, s, rot):     # bụi cỏ
    for a in (-0.5, 0, 0.5):
        Ly['moc'].poly(leaf(cx + a * s * 0.3, cy - s * 0.15, s * 0.7, s * 0.2, -math.pi / 2 + a))
def m_cat(Ly, el, cx, cy, s, rot):    # cụm cát
    for i in range(3):
        Ly['tho'].circle(cx + math.cos(rot + i * 2.1) * s * 0.2, cy + math.sin(rot + i * 2.1) * s * 0.12, s * 0.2)
def m_mam(Ly, el, cx, cy, s, rot):    # mầm dưa
    Ly['moc'].line([(cx, cy + s * 0.4), (cx, cy - s * 0.1)], s * 0.08)
    Ly['moc'].poly(leaf(cx - s * 0.22, cy - s * 0.18, s * 0.5, s * 0.26, -0.4 + math.pi))
    Ly['moc'].poly(leaf(cx + s * 0.22, cy - s * 0.18, s * 0.5, s * 0.26, 0.4))

def m_chong(Ly, el, cx, cy, s, rot):  # cụm chông tre
    for dx in (-0.25, 0, 0.25):
        Ly['moc'].poly([(cx + dx * s - s * 0.08, cy + s * 0.3), (cx + dx * s, cy - s * (0.45 if dx == 0 else 0.3)), (cx + dx * s + s * 0.08, cy + s * 0.3)])
def m_trong(Ly, el, cx, cy, s, rot):  # trống đồng nhìn nghiêng
    Ly['dong'].poly([(cx - s * 0.5, cy - s * 0.2), (cx + s * 0.5, cy - s * 0.2), (cx + s * 0.38, cy + s * 0.35), (cx - s * 0.38, cy + s * 0.35)])
    Ly['dong'].ellipse(cx, cy - s * 0.2, s * 0.5, s * 0.14)
    Ly['kim'].poly(star(cx, cy - s * 0.2, s * 0.16, s * 0.06, 7, 0))
def m_bua(Ly, el, cx, cy, s, rot):    # búa rèn
    Ly['tho'].line(rot_pts([(cx, cy + s * 0.5), (cx, cy - s * 0.15)], cx, cy, rot), s * 0.1)
    Ly['kim' if el != 'hoa' else 'hoa'].poly(rot_pts([(cx - s * 0.35, cy - s * 0.42), (cx + s * 0.35, cy - s * 0.42), (cx + s * 0.35, cy - s * 0.12), (cx - s * 0.35, cy - s * 0.12)], cx, cy, rot))
def m_trau(Ly, el, cx, cy, s, rot):   # đầu trâu chibi có sừng cong
    Ly['tho'].ellipse(cx, cy + s * 0.05, s * 0.32, s * 0.28)
    Ly['khoi'].ellipse(cx, cy + s * 0.2, s * 0.18, s * 0.1)
    Ly['khoi'].poly(crescent(cx - s * 0.3, cy - s * 0.15, s * 0.22, s * 0.1, math.pi * 0.6, math.pi * 1.4))
    Ly['khoi'].poly(crescent(cx + s * 0.3, cy - s * 0.15, s * 0.22, s * 0.1, -math.pi * 0.4, math.pi * 0.4))

import hieu_ung as _H
def k_roi(el, motif, bac=1, n=3, **o):   # roi bay vòng quanh mình (dùng mẫu đã duyệt)
    cap = 5 if bac < 9 else 'th'
    return lambda t: _H.roi(cap)(t, None)
def k_set(el, motif, bac=1, **o): return lambda t: _H.trong_troi(t, None)
def k_gio(el, motif, bac=1, **o): return lambda t: _H.gio_la(t, None)
KHUON.update({'roi': k_roi, 'set': k_set, 'gio': k_gio})

def tien_hoa_wrap(f, key_el):
    """Tiến Hóa: giữ dáng gốc + viền đồng vàng kép + tia hệ chìa khóa + sao 14 cánh."""
    from scipy.ndimage import distance_transform_edt as _edt
    def g(t):
        r = f(t); out = {}
        for k, v in r.items():
            if v is None: continue
            m = v[..., 3] > 0.4
            if not m.any(): out[k] = v; continue
            halo = (_edt(~m) <= 0.03 * D / 2) & ~m
            ring = np.zeros_like(v); ring[halo, :3] = PAL['dong']['l']; ring[halo, 3] = 0.95
            outer = (_edt(~(m | halo)) <= 0.012 * D / 2) & ~(m | halo)
            ring[outer, :3] = PAL['dong']['o']; ring[outer, 3] = 1.0
            out[k] = over(ring, v)
        Ly = L()
        for i in range(4):
            a = t * 4 + i * math.pi / 2
            s = 0.1 * (0.6 + 0.4 * math.sin(t * 20 + i))
            hinh_cham(Ly[key_el if key_el in ('kim','hoa','moc','thuy','tho') else 'kim'], key_el if key_el in ('kim','hoa','moc','thuy','tho') else 'kim', math.cos(a) * 0.7, 0.1 + math.sin(a) * 0.4, s, a)
        Ly['dong'].poly(star(0.0, -0.75, 0.13 * (0.8 + 0.2 * math.sin(t * 15)), 0.06, 7, t * 3))
        out['air'] = Ly.render(out.get('air', blank()), ow=0.009, hl=0.015, core=0.04, rim=0.01)
        return out
    return g

def m_vai(Ly, el, cx, cy, s, rot):    # vải điều đỏ bay
    pts = []
    for i in range(13):
        u = i / 12; pts.append((cx - s * 0.5 + s * u, cy - s * 0.18 + math.sin(u * 6 + rot) * s * 0.12))
    for i in range(13):
        u = 1 - i / 12; pts.append((cx - s * 0.5 + s * u, cy + s * 0.18 + math.sin(u * 6 + rot + 0.6) * s * 0.12))
    Ly['dua_do'].poly(rot_pts(pts, cx, cy, rot * 0.3))
def m_noi(Ly, el, cx, cy, s, rot):    # nồi cơm đất + hơi
    Ly['tho'].ellipse(cx, cy + s * 0.1, s * 0.42, s * 0.3)
    Ly['tho'].ellipse(cx, cy - s * 0.15, s * 0.3, s * 0.08)
    Ly['khoi'].circle(cx - s * 0.1, cy - s * 0.4, s * 0.12); Ly['khoi'].circle(cx + s * 0.1, cy - s * 0.55, s * 0.09)
def m_neu(Ly, el, cx, cy, s, rot):    # cây nêu: cột tre + chùm lá + khánh
    Ly['moc'].line([(cx, cy + s * 0.5), (cx, cy - s * 0.35)], s * 0.08)
    for a in (-0.7, 0, 0.7):
        Ly['moc'].poly(leaf(cx + math.sin(a) * s * 0.15, cy - s * 0.45, s * 0.4, s * 0.16, -math.pi / 2 + a))
    Ly['dong'].poly(star(cx, cy - s * 0.05, s * 0.12, s * 0.06, 5, 0))
