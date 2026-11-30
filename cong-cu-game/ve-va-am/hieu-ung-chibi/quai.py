# Hiệu ứng phía quái: vỡ gốm theo men, cơ chế quái thường, đòn trùm. Quái = góc cạnh, gai nhọn, hồng tím báo nguy.
import sys, os, math, numpy as np
from multiprocessing import Pool
from toonfx import *
import khuon as K, tuong as T, xem_truoc as X
from hieu_ung import mat_troi_dong, hinh_cham
from PIL import Image

MEN = {
 'thuy': PAL['men_xanh'],
 'moc': {k: hx(v) for k, v in dict(o='#2A2A12', d='#6E6A2A', m='#A39A45', l='#D9D08A', c='#FFFBE0').items()},
 'kim': {k: hx(v) for k, v in dict(o='#2E2A26', d='#6E6660', m='#A69C92', l='#DCD4CA', c='#FFFFFF').items()},
}
PAL['doc'] = {k: hx(v) for k, v in dict(o='#2C0F3A', d='#6A2A8A', m='#9A4FC4', l='#C99AE8', c='#F2E2FF').items()}
PAL['cao'] = {k: hx(v) for k, v in dict(o='#5A1A2A', d='#D2463A', m='#FF7A4A', l='#FFB27A', c='#FFE8C8').items()}

def gom_vo(men, to=1.0):
    def f(t):
        rng = np.random.default_rng(7); g = blank(); k = seg(t, 0, 1)
        m = M()
        for i in range(7):
            a = i * math.tau / 7 + 0.3; r = (0.18 + 0.3 * out_cubic(k)) * to
            rr = 0.15 * min(1.0, to) * out_back(seg(t, 0, 0.25)) * (1 - in_cubic(seg(t, 0.35, 1.0)))
            if rr > 0.01: m.circle(math.cos(a) * r, 0.15 + math.sin(a) * r * 0.55, rr)
        g = over(g, toon(m, PAL['khoi'], ow=0.012, hl=0.05, no_core=True))
        m = M()
        for i in range(int(9 * to)):
            a = rng.uniform(-math.pi, 0); v = rng.uniform(0.9, 1.5) * to
            x = math.cos(a) * v * k * 0.9; y = math.sin(a) * v * k * 0.9 + 1.6 * k * k - 0.1
            if t < 0.9 and y < 0.85: m.poly(rock(x, y, 0.08 * to * (1 - 0.4 * k), rng, 4, rot=k * 9 + i))
        g = over(g, toon(m, MEN[men], ow=0.011, hl=0.02, core=0.05, rim=0.015))
        g = K.flash(g, 'kim', 0, 0, 0.35 * to, t)
        if 0.2 < t < 0.95:
            m = M(); kk = seg(t, 0.2, 0.95)
            for i in range(3):
                a = kk * 6 + i * math.tau / 3
                m.poly(star(math.cos(a) * 0.3, -0.35 + math.sin(a) * 0.1, 0.075, 0.035, 5, a))
            g = over(g, toon(m, PAL['kim'], ow=0.01, hl=0.02, core=0.05, rim=0.012))
        return {'air': g}
    return f

def bui_doc(t):   # nấm độc vỡ: mây độc tím lởm chởm, sủi bọt, co lại
    s = out_back(seg(t, 0, 0.2)) * (1 - in_cubic(seg(t, 0.8, 1)))
    gr = blank(); air = blank()
    if s > 0.02:
        m = M().poly(star(0, 0, 0.8 * s, 0.62 * s, 11, t)); gr = over(gr, toon(m, PAL['doc'], flat=True, ow=0.01, alpha=0.55))
        Ly = K.L()
        for i in range(7):
            u = (t * 1.5 + i * 0.143) % 1
            Ly['doc'].circle(-0.5 + i * 0.16, 0.3 - 0.7 * u, 0.06 * math.sin(u * math.pi) * s + 0.001)
        for i in range(3):
            Ly['doc'].poly(star(-0.3 + 0.3 * i, -0.1, 0.12 * s, 0.07 * s, 6, t * 3 + i))
        air = Ly.render(ow=0.01, hl=0.02, core=0.05, rim=0.012)
    return {'ground': gr, 'air': air}

def day_troi(t):  # dây leo trói chân tướng: dây gai mọc vòng quanh chân
    s = out_back(seg(t, 0, 0.25)) * (1 - in_cubic(seg(t, 0.8, 1)))
    Lb, Lf = K.L(), K.L()
    if s > 0.02:
        for i in range(6):
            a = i * math.tau / 6 + 0.3
            x = math.cos(a) * 0.32; y = 0.3 + math.sin(a) * 0.16
            h = 0.4 * s * (0.8 + 0.2 * math.sin(t * 20 + i))
            pts = [(x - 0.05, y), (x + 0.12 * math.cos(a + 1.6), y - h * 0.5), (x, y - h), (x + 0.05, y)]
            (Lb if math.sin(a) < 0 else Lf)['moc'].poly(pts)
            (Lb if math.sin(a) < 0 else Lf)['nguy'].poly(star(x, y - h * 0.55, 0.05 * s, 0.02, 4, a))
    gr = K.vong(t, 'nguy', 0.2, 0.42, 0.04, 0, 0.3)
    return {'ground': gr if gr is not None else blank(), 'back': Lb.render(ow=0.01, hl=0.02, no_core=True), 'air': Lf.render(ow=0.01, hl=0.02, no_core=True)}

def ngu_lao(t):   # Ngư Tinh lao: vạch báo nguy dài -> vệt nước lao qua
    gr = blank(); air = blank()
    fill = out_cubic(seg(t, 0, 0.5))
    if t < 0.6:
        m = M().poly([(-0.85, -0.13), (0.85, -0.13), (0.95, 0), (0.85, 0.13), (-0.85, 0.13)])
        gr = over(gr, toon(m, PAL['nguy'], flat=True, ow=0.01, alpha=0.35))
        m2 = M().poly([(-0.85, -0.13), (-0.85 + 1.7 * fill, -0.13), (-0.85 + 1.7 * fill, 0.13), (-0.85, 0.13)])
        gr = over(gr, toon(m2, PAL['nguy'], flat=True, ow=0, alpha=0.5))
        for i in range(4):   # mũi tên chevron chỉ hướng
            x = -0.6 + 0.4 * i
            gr = over(gr, toon(M().poly([(x, -0.08), (x + 0.1, 0), (x, 0.08), (x + 0.04, 0)]), PAL['nguy'], flat=True, ow=0.006))
    else:
        u = seg(t, 0.6, 1.0); Ly = K.L()
        x = -0.8 + 1.6 * out_cubic(u)
        for j in range(6):
            xx = x - 0.12 * j
            if xx > -0.85: Ly['thuy'].poly(drop(xx, 0.0, 0.1 * (1 - j / 6) * (1 - in_cubic(seg(u, 0.6, 1))) + 0.001, math.pi, 2.4))
        air = Ly.render(ow=0.011, hl=0.02, core=0.05, rim=0.012)
        gr = over(gr, toon(M().poly(star(x, 0, 0.18, 0.09, 7, u * 4)), PAL['nguy'], flat=True, ow=0.008, alpha=1 - u))
    return {'ground': gr, 'air': air}

def re_dam(t):    # Mộc Tinh: đất nứt báo nguy 1 giây -> rễ gai đâm lên
    gr = blank(); Lb, Lf = K.L(), K.L()
    if t < 0.55:
        fill = out_cubic(seg(t, 0, 0.5))
        m = M().circle(0, 0, 0.7); m.cut(M().circle(0, 0, 0.64)); gr = over(gr, toon(m, PAL['nguy'], flat=True, ow=0.008))
        gr = over(gr, toon(M().circle(0, 0, 0.64 * fill), PAL['nguy'], flat=True, ow=0, alpha=0.35))
        cm = M()
        for i in range(6):
            a = i * math.tau / 6
            cm.line([(0, 0), (math.cos(a) * 0.55 * fill, math.sin(a) * 0.55 * fill)], 0.025)
        gr = over(gr, toon(cm, PAL['tho'], flat=True, ow=0, alpha=0.8))
    else:
        u = seg(t, 0.55, 1.0); s = out_back(seg(u, 0, 0.3), 2.2) * (1 - in_cubic(seg(u, 0.6, 1)))
        if s > 0.02:
            for i in range(5):
                a = i * math.tau / 5 + 0.4
                x = math.cos(a) * 0.3; y = 0.3 + math.sin(a) * 0.15; h = (0.55 + 0.1 * (i % 2)) * s
                (Lb if math.sin(a) < 0 else Lf)['moc'].poly([(x - 0.08, y), (x - 0.02, y - h * 0.6), (x + 0.04, y - h), (x + 0.06, y - h * 0.5), (x + 0.09, y)])
            gr = over(gr, toon(M().poly(star(0, 0, 0.7 * s, 0.45 * s, 9, 0.2)), PAL['tho'], flat=True, ow=0.01, alpha=0.8))
    return {'ground': gr, 'back': Lb.render(ow=0.012, hl=0.03, rim=0.02, no_core=True), 'air': Lf.render(ow=0.012, hl=0.03, rim=0.02, no_core=True)}

def hoa_doc(t):   # Mộc Tinh nở hoa độc (pha 2): hoa gai tím nở, 8 mây độc toả ra
    gr = blank(); Ly = K.L()
    s = out_back(seg(t, 0, 0.3)) * (1 - in_cubic(seg(t, 0.8, 1)))
    if s > 0.02:
        for i in range(6):
            a = i * math.tau / 6 + t
            Ly['doc'].poly(leaf(math.cos(a) * 0.22 * s, 0.1 + math.sin(a) * 0.22 * s, 0.4 * s, 0.2 * s, a))
        Ly['nguy'].poly(star(0, 0.1, 0.14 * s, 0.07 * s, 8, t * 2))
    u = seg(t, 0.2, 1)
    if 0 < u < 1:
        for i in range(8):
            a = i * math.tau / 8
            r = 0.3 + 0.55 * out_cubic(u)
            Ly['doc'].poly(star(math.cos(a) * r, 0.2 + math.sin(a) * r * 0.55, 0.09 * (1 - in_cubic(u)) + 0.001, 0.06 * (1 - in_cubic(u)), 7, a))
    gr = K.add(gr, K.vong(t, 'nguy', 0.2, 0.95, 0.08, 0, 0.8))
    return {'ground': gr, 'air': Ly.render(ow=0.011, hl=0.025, core=0.06, rim=0.014)}

def ho_dich(t):   # Hồ Tinh dịch chuyển: lửa cáo cam đỏ xoáy, biến mất rồi hiện ra
    Ly = K.L(); gr = blank()
    s = math.sin(seg(t, 0, 1) * math.pi)
    for i in range(6):
        a = i * math.tau / 6 + t * 7
        r = 0.45 * (1 - 0.6 * s)
        if s > 0.03: Ly['cao'].poly(flame(math.cos(a) * r, 0.1 + math.sin(a) * r * 0.5 - 0.1 * s, 0.16 * s, 0.3 * s, 0.4 * math.cos(a)))
    if 0.35 < t < 0.65:
        Ly['nguy'].poly(star(0, 0.05, 0.3 * math.sin(seg(t, 0.35, 0.65) * math.pi), 0.12, 9, t * 5))
    gr = K.add(gr, K.vong(t, 'nguy', 0.15, 0.6, 0.05, 0.2, 0.8))
    return {'ground': gr, 'air': Ly.render(ow=0.011, hl=0.025, core=0.06, rim=0.014)}

def tuong_dau(t):  # tướng trúng đòn quái: sao gai hồng ngắn (không máu)
    s = 0.5 * out_back(seg(t, 0, 0.25)) * (1 - in_cubic(seg(t, 0.35, 1)))
    g = blank()
    if s > 0.02: g = over(g, toon(M().poly(star(0, 0, s, s * 0.4, 7, 0.2)), PAL['nguy'], hl=0.03, core=0.07))
    return {'air': g}

def ha_trum(t):   # hạ trùm: dấu trống đồng lớn + mảnh men + pháo sao 5 hệ (phần thưởng)
    gr = K.add(blank(), K.seal(t, 'kim', 0.98, 0, 0.3, 0.85))
    gr = K.add(gr, K.vong(t, 'kim', 0.3, 1.0, 0.07, 0.05, 0.6))
    g = gom_vo('thuy', 1.6)(min(1, t * 1.3))['air']
    k = seg(t, 0.15, 1.0)
    for i, el in enumerate(('kim', 'moc', 'thuy', 'hoa', 'tho')):
        m = M()
        for j in range(3):
            a = -math.pi / 2 + (i * 3 + j - 7) * 0.2
            x = math.cos(a) * 0.95 * out_cubic(k); y = math.sin(a) * 0.95 * out_cubic(k) + 0.9 * k * k
            sz = 0.07 * (1 - in_cubic(k))
            if sz > 0.005: m.poly(star(x, y, sz, sz * 0.45, 5, k * 6 + j))
        g = over(g, toon(m, PAL[el], ow=0.009, hl=0.015, core=0.04, rim=0.01))
    return {'ground': gr, 'air': g}

# tên, hàm, (thời lượng, decal, nổi, lệch nổi, lệch x decal, mục tiêu)
QUAI = {
 'vo_thuy': ('Cá Yêu vỡ (men xanh)', lambda t: gom_vo('thuy')(t), (0.7, 0, 230, (0, -45), 0, 'quai_vo')),
 'vo_moc': ('Yêu Rễ Cây vỡ (men nâu lục)', lambda t: gom_vo('moc')(t), (0.7, 0, 230, (0, -45), 0, 'quai_vo')),
 'vo_kim': ('Bọ Đá vỡ (men xám đồng)', lambda t: gom_vo('kim')(t), (0.7, 0, 230, (0, -45), 0, 'quai_vo')),
 'tuong_dau': ('Tướng trúng đòn quái', tuong_dau, (0.35, 0, 160, (0, -90), 0, 'hero')),
 'bui_doc': ('Nấm Độc vỡ: bụi độc', bui_doc, (1.4, 300, 300, (0, -45), 0, 'diem')),
 'day_troi': ('Dây Leo trói chân', day_troi, (1.2, 260, 300, (0, -45), 0, 'hero')),
 'ngu_lao': ('Ngư Tinh lao tới', ngu_lao, (1.1, 440, 440, (0, -40), 0, 'diem')),
 're_dam': ('Mộc Tinh: rễ đâm lên', re_dam, (1.6, 300, 330, (0, -50), 0, 'hero')),
 'hoa_doc': ('Mộc Tinh nở hoa độc', hoa_doc, (1.4, 420, 420, (0, -63), 0, 'diem')),
 'ho_dich': ('Hồ Tinh dịch chuyển', ho_dich, (1.0, 300, 330, (0, -50), 0, 'diem')),
 'ha_trum': ('Hạ trùm', ha_trum, (1.6, 440, 440, (0, -80), 0, 'diem')),
}

def lam(qid):
    ten, fx, bo = QUAI[qid]
    T.BO['_q_' + qid] = bo
    if bo[5] == 'quai_vo':   # cần quái hiện trước khi vỡ: dùng khung đầu là quái nguyên
        T.BO['_q_' + qid] = bo[:5] + ('diem',)
    return T.xuat(qid, fx, '_q_' + qid, outd='out_quai')

if __name__ == '__main__':
    os.makedirs('out_quai', exist_ok=True)
    with Pool(4) as p:
        for nm in p.imap_unordered(lam, sys.argv[1:] or list(QUAI)): print('ok', nm, flush=True)
