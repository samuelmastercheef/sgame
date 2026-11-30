# Bộ hiệu ứng mẫu phong cách chibi "kẹo gốm Đông Sơn". Mỗi hàm fx(t, rng) -> {'ground': rgba|None, 'air': rgba|None}
import math, numpy as np
from toonfx import *

# ------------------------------------------------ hình chạm (trúng đòn) theo hệ
def hinh_cham(m, el, cx, cy, s, rot):
    if el == 'kim':   # kim: sao 4 cánh sắc
        m.poly(star(cx, cy, s, s * 0.22, 4, rot))
    elif el == 'hoa': # hỏa: sao 6 cánh lửa
        m.poly(star(cx, cy, s, s * 0.45, 6, rot))
    elif el == 'moc': # mộc: 5 lá xoè
        for i in range(5):
            a = rot + i * math.tau / 5
            m.poly(leaf(cx + math.cos(a) * s * 0.45, cy + math.sin(a) * s * 0.45, s * 0.9, s * 0.45, a))
    elif el == 'thuy':# thủy: vương miện giọt nước
        m.circle(cx, cy, s * 0.35)
        for i in range(6):
            a = rot + i * math.tau / 6
            m.poly(drop(cx + math.cos(a) * s * 0.62, cy + math.sin(a) * s * 0.62, s * 0.2, a + math.pi, 2.4))
    else:             # thổ: sao 5 cánh tù, chắc
        m.poly(star(cx, cy, s, s * 0.6, 5, rot))

def trung_don(el):
    def f(t, rng):
        g = blank()
        if t < 0.15:   # khung lóe trắng 1-2 khung
            fm = M().circle(0, 0, 0.42 * out_cubic(seg(t, 0, 0.15)))
            g = over(g, toon(fm, PAL[el], flat=True, ow=0) * 0 + toon(fm, dict(PAL[el], m=PAL[el]['c']), flat=True, ow=0, alpha=0.9))
        s = 0.62 * out_back(seg(t, 0.0, 0.3)) * (1 - in_cubic(seg(t, 0.4, 1.0)))
        if s > 0.02:
            m = M(); hinh_cham(m, el, 0, 0, s, 0.3)
            g = over(g, toon(m, PAL[el], hl=0.04, core=0.09))
        if t > 0.25:   # vụn sao nhỏ văng ra rồi thu lại
            k = seg(t, 0.25, 1.0)
            m = M()
            for i in range(5):
                a = i * math.tau / 5 + 0.6
                r = 0.35 + 0.45 * out_cubic(k)
                m.poly(star(math.cos(a) * r, math.sin(a) * r, 0.09 * (1 - k), 0.04 * (1 - k), 4, a))
            g = over(g, toon(m, PAL[el], ow=0.01, hl=0.02, core=0.06, rim=0.012))
        return {'air': g}
    return f

# ------------------------------------------------ quái gốm vỡ (không máu: mảnh men + bụi + sao choáng)
def gom_vo(t, rng0):
    rng = np.random.default_rng(7)
    g = blank()
    # bụi: các viên tròn nở ra rồi CO LẠI (không mờ dần)
    m = M(); k = seg(t, 0.0, 1.0)
    for i in range(7):
        a = i * math.tau / 7 + 0.3
        r = 0.18 + 0.3 * out_cubic(k)
        rr = 0.17 * out_back(seg(t, 0, 0.25)) * (1 - in_cubic(seg(t, 0.35, 1.0)))
        if rr > 0.01: m.circle(math.cos(a) * r, 0.15 + math.sin(a) * r * 0.55, rr * (0.8 + 0.4 * ((i * 37) % 5) / 5))
    g = over(g, toon(m, PAL['khoi'], ow=0.012, hl=0.05, core=0.12, no_core=True))
    # mảnh men xanh: bay vòng cung có trọng lực, xoay
    m = M()
    for i in range(9):
        a = rng.uniform(-math.pi, 0) ; v = rng.uniform(0.9, 1.5)
        x = math.cos(a) * v * k * 0.9
        y = math.sin(a) * v * k * 0.9 + 1.6 * k * k - 0.1
        if t < 0.9 and y < 0.85:
            m.poly(rock(x, y, 0.07 * (1 - 0.4 * k), rng, 4, rot=k * 9 + i))
    g = over(g, toon(m, PAL['men_xanh'], ow=0.011, hl=0.02, core=0.05, rim=0.015))
    if t < 0.12:
        fm = M().circle(0, 0, 0.35 * out_cubic(seg(t, 0, 0.12)))
        g = over(g, toon(fm, dict(PAL['khoi'], m=(255, 255, 255)), flat=True, ow=0, alpha=0.85))
    # 3 ngôi sao choáng nhỏ quay vòng
    if 0.2 < t < 0.95:
        m = M(); kk = seg(t, 0.2, 0.95)
        for i in range(3):
            a = kk * 6 + i * math.tau / 3
            m.poly(star(math.cos(a) * 0.3, -0.35 + math.sin(a) * 0.1, 0.075, 0.035, 5, a))
        g = over(g, toon(m, PAL['kim'], ow=0.01, hl=0.02, core=0.05, rim=0.012))
    return {'air': g}

# ------------------------------------------------ Gióng đòn thường: đâm giáo lửa (Hỏa)
def gion_dam(t, rng):
    g = blank()
    # vệt đâm hình thấu kính dài, đuôi rút về mũi
    head = 0.92; tail = -0.55 + 1.55 * in_cubic(seg(t, 0.12, 0.6))
    grow = out_back(seg(t, 0, 0.12))
    if tail < head - 0.05 and grow > 0:
        L = head - tail; w = 0.24 * grow * (1 - 0.6 * seg(t, 0.3, 0.6))
        pts = []
        for i in range(31):
            u = i / 30; x = tail + L * u; y = -w * math.sin(u * math.pi) ** 0.7 * (0.3 + 0.7 * u)
            pts.append((x, y))
        for i in range(31):
            u = 1 - i / 30; x = tail + L * u; y = w * math.sin(u * math.pi) ** 0.7 * (0.3 + 0.7 * u) * 0.7
            pts.append((x, y))
        g = over(g, toon(M().poly(pts), PAL['hoa'], light=(0.2, -1), hl=0.03, core=0.06))
    # lóe lửa ở mũi giáo
    s = 0.3 * out_back(seg(t, 0.06, 0.25)) * (1 - in_cubic(seg(t, 0.35, 0.8)))
    if s > 0.02:
        g = over(g, toon(M().poly(star(0.86, 0, s, s * 0.45, 6, 0.2)), PAL['hoa'], hl=0.03, core=0.07))
    # than hồng rơi
    if t > 0.25:
        k = seg(t, 0.25, 1); m = M()
        for i in range(4):
            x = 0.6 + 0.12 * i + 0.25 * k * (i - 1.5) * 0.6
            y = -0.1 * i * k + 0.9 * k * k - 0.05
            r = 0.05 * (1 - k)
            if r > 0.005: m.poly(flame(x, y, r * 2, r * 3.2))
        g = over(g, toon(m, PAL['hoa'], ow=0.009, hl=0.015, core=0.04, rim=0.01))
    return {'air': g}

# ------------------------------------------------ Gióng chiêu cuối Phun Lửa: vành răng cưa trống đồng + lưỡi lửa
def phun_lua(t, rng):
    grow = out_back(seg(t, 0, 0.25), 1.4)
    end = 1 - in_cubic(seg(t, 0.82, 1.0))
    s = grow * end
    gr = blank(); air = blank()
    if s > 0.02:
        # nền: vành răng cưa Đông Sơn (decal sân), giữa rỗng để thấy tướng
        m = M().poly(ring_saw(0, 0, 0.78 * s, 0.93 * s, 28)); m.cut(M().circle(0, 0, 0.66 * s))
        gr = over(gr, toon(m, PAL['hoa'], flat=True, ow=0.012))
        m2 = M().circle(0, 0, 0.6 * s); m2.cut(M().circle(0, 0, 0.55 * s))
        for i in range(14):   # hạt tròn tiếp tuyến kiểu Đông Sơn
            a = i * math.tau / 14 + t * 1.5
            m2.circle(math.cos(a) * 0.5 * s, math.sin(a) * 0.5 * s, 0.03 * s)
        gr = over(gr, toon(m2, PAL['hoa'], flat=True, ow=0.008, alpha=0.9))
        # lưỡi lửa đứng (billboard) quanh vành, nhảy theo nhịp 12 khung/giây; nửa sau vẽ SAU tướng
        step = int(t * 18)
        mb, mf = M(), M()
        for i in range(12):
            a = i * math.tau / 12 + 0.13
            x = math.cos(a) * 0.82 * s; y = 0.35 + math.sin(a) * 0.82 * s * 0.55
            h = (0.3 + 0.1 * ((i * 7 + step * 3) % 4) / 3) * s
            flame3(mb if math.sin(a) < 0 else mf, x, y - h * 0.4, h * 0.6, h, lean=0.12 * math.sin(step + i), ph=step + i)
        back = toon(mb, PAL['hoa'], hl=0.025, core=0.06, rim=0.015, ow=0.011)
        air = over(air, toon(mf, PAL['hoa'], hl=0.025, core=0.06, rim=0.015, ow=0.011))
        return {'ground': gr, 'back': back, 'air': air}
    return {'ground': gr, 'air': air}

# ------------------------------------------------ Thủy: Bống Bống té nước (Tấm)
def bong_nuoc(t, rng):
    gr = blank(); air = blank()
    k = out_cubic(seg(t, 0, 0.8)); end = 1 - seg(t, 0.6, 1.0)
    for j, d in enumerate((0, 0.18)):
        kk = out_cubic(seg(t, d, 0.8 + d))
        r = 0.2 + 0.72 * kk; w = 0.07 * (1 - kk) + 0.012
        if kk < 0.99:
            m = M().circle(0, 0, r); m.cut(M().circle(0, 0, r - w))
            gr = over(gr, toon(m, PAL['thuy'], flat=True, ow=0.008))
    # vương miện giọt nước bắn lên rồi rơi
    m = M()
    for i in range(9):
        a = i * math.tau / 9
        u = seg(t, 0.0, 0.9)
        x = math.cos(a) * (0.25 + 0.45 * u)
        y = 0.25 + math.sin(a) * (0.25 + 0.45 * u) * 0.45 - 1.2 * u + 1.4 * u * u
        r = 0.075 * (1 - 0.6 * u)
        vy = -1.2 + 2.8 * u
        if u < 0.97: m.poly(drop(x, y, r, math.atan2(-vy, -math.cos(a) * 0.45), 2.2))
    air = over(air, toon(m, PAL['thuy'], ow=0.011, hl=0.02, core=0.05, rim=0.014))
    # bọt nước tròn (bong bóng)
    m = M()
    for i in range(4):
        u = seg(t, 0.1 + i * 0.08, 1.0)
        if 0 < u < 0.95:
            m.circle(-0.3 + 0.2 * i, 0.2 - 0.6 * u, 0.06 * math.sin(u * math.pi))
    air = over(air, toon(m, dict(PAL['thuy'], m=PAL['thuy']['l']), ow=0.009, hl=0.015, core=0.03, rim=0.01))
    # nước dâng giữa (cột nước tròn) ở đầu
    s = out_back(seg(t, 0, 0.18)) * (1 - in_cubic(seg(t, 0.2, 0.5)))
    if s > 0.02:
        m = M().poly(drop(0, 0.15, 0.2 * s, math.pi / 2, 1.0 + 1.6 * s))
        air = over(air, toon(m, PAL['thuy'], hl=0.04, core=0.09))
    return {'ground': gr, 'air': air}

# ------------------------------------------------ Mộc: Gió Núi Sóc xoáy lá
def gio_la(t, rng):
    gr = blank(); air = blank()
    s = out_back(seg(t, 0, 0.25), 1.2) * (1 - in_cubic(seg(t, 0.7, 1.0)))
    rot = t * 5.5
    if s > 0.02:
        m = M()
        for arm in range(3):
            pts_o, pts_i = [], []
            for i in range(40):
                u = i / 39
                a = rot + arm * math.tau / 3 + u * 2.6
                r = (0.15 + 0.75 * u) * s
                w = 0.1 * s * math.sin(u * math.pi) ** 0.8
                pts_o.append((math.cos(a) * r, math.sin(a) * r))
                pts_i.append((math.cos(a) * (r - w), math.sin(a) * (r - w)))
            m.poly(pts_o + pts_i[::-1])
        gr = over(gr, toon(m, PAL['moc'], flat=True, ow=0.011, alpha=0.95))
    # lá tre bay toả ra, xoay
    m = M(); u = seg(t, 0.05, 1.0)
    for i in range(10):
        a = i * math.tau / 10 + rot * 0.5
        r = 0.2 + 0.75 * out_cubic(u)
        sz = 0.17 * (1 - in_cubic(u))
        if sz > 0.01:
            m.poly(leaf(math.cos(a) * r, 0.2 + math.sin(a) * r * 0.55 - 0.25 * math.sin(u * math.pi), sz, sz * 0.38, a + u * 8))
    air = over(air, toon(m, PAL['moc'], ow=0.01, hl=0.018, core=0.05, rim=0.012))
    return {'ground': gr, 'air': air}

# ------------------------------------------------ Kim: Thạch Sanh Rìu Bổ Củi (vệt chém vàng)
def riu_bo(t, rng):
    air = blank()
    a0 = -2.6; sweep = 3.4 * out_cubic(seg(t, 0, 0.22))
    tailcut = 3.4 * in_cubic(seg(t, 0.25, 0.75))
    if sweep - tailcut > 0.05:
        m = M().poly(crescent(0, 0.05, 0.8, 0.3, a0 + tailcut, a0 + sweep))
        air = over(air, toon(m, PAL['kim'], light=(0, -1), hl=0.035, core=0.08))
    # lấp lánh ở mép chém
    m = M()
    for i in range(4):
        u = seg(t, 0.1 + 0.07 * i, 0.55 + 0.07 * i)
        if 0 < u < 1:
            a = a0 + 0.8 + i * 0.75
            s = 0.11 * math.sin(u * math.pi)
            m.poly(star(math.cos(a) * 0.86, 0.05 + math.sin(a) * 0.86, s, s * 0.22, 4, 0))
    air = over(air, toon(m, PAL['kim'], ow=0.009, hl=0.015, core=0.04, rim=0.01))
    return {'air': air}

# ------------------------------------------------ Thổ: Sơn Tinh Bốc Đồi (đá trồi + nứt + bụi)
def doi_dap(t, rng0):
    rng = np.random.default_rng(3)
    gr = blank(); air = blank()
    # vết nứt sao trên sân
    crack = out_cubic(seg(t, 0.05, 0.25)) * (1 - seg(t, 0.75, 1.0))
    if crack > 0.02:
        m = M()
        for i in range(7):
            a = i * math.tau / 7 + 0.2
            pts = [(0, 0)]
            for j in range(1, 4):
                r = 0.85 * crack * j / 3
                pts.append((math.cos(a + 0.15 * (-1) ** j) * r, math.sin(a + 0.15 * (-1) ** j) * r))
            m.line(pts, 0.035 * (1.2 - 0.4 * crack))
        m.circle(0, 0, 0.16 * crack)
        gr = over(gr, toon(m, PAL['tho'], flat=True, ow=0.008, alpha=0.95))
        gr[..., :3][gr[..., 3] > 0] *= 0.55   # nứt tối hơn
    # khối đá trồi lên rồi lún
    m = M(); rr = np.random.default_rng(5)
    for i in range(6):
        a = i * math.tau / 6 + 0.4
        up = out_back(seg(t, 0.05 + 0.03 * i, 0.3 + 0.03 * i)) * (1 - in_cubic(seg(t, 0.6, 1.0)))
        if up > 0.02:
            x = math.cos(a) * 0.55; y = 0.3 + math.sin(a) * 0.55 * 0.5
            rk = rock(0, 0, 0.15 * up, np.random.default_rng(20 + i), 6, rot=i)
            m.poly([(x + px * 1.1, y - 0.12 * up + py * 0.9) for px, py in rk])
    air = over(air, toon(m, dict(PAL['tho'], m=(176, 118, 58), l=(222, 164, 96)), light=(-0.7, -0.7), hl=0.035, rim=0.03, no_core=True))
    # bụi vòng ngoài
    m = M(); k = seg(t, 0.08, 1.0)
    for i in range(7):
        a = i * math.tau / 7 + 0.2
        r = 0.45 + 0.45 * out_cubic(k)
        rr2 = 0.1 * out_back(seg(t, 0.08, 0.3)) * (1 - in_cubic(seg(t, 0.4, 1.0)))
        if rr2 > 0.01: m.circle(math.cos(a) * r, 0.32 + math.sin(a) * r * 0.5, rr2)
    air = over(air, toon(m, dict(PAL['tho'], m=PAL['tho']['l'], l=PAL['tho']['c']), ow=0.011, hl=0.04, no_core=True))
    return {'ground': gr, 'air': air}

# ------------------------------------------------ Trống Trời: sét vàng đồng + mặt trời trống đồng in sân
def mat_troi_dong(m, s, rot=0.0):
    m.poly(star(0, 0, 0.3 * s, 0.11 * s, 14, rot))
    r1 = M().circle(0, 0, 0.5 * s); r1.cut(M().circle(0, 0, 0.42 * s))
    r2 = M().poly(ring_saw(0, 0, 0.6 * s, 0.7 * s, 36)); r2.cut(M().circle(0, 0, 0.56 * s))
    r3 = M().circle(0, 0, 0.92 * s); r3.cut(M().circle(0, 0, 0.84 * s))
    for r in (r1, r2, r3): m.im.paste(255, mask=r.im)
    for i in range(10):  # chim Lạc cách điệu: hình chữ V bay vòng
        a = i * math.tau / 10 + rot
        x, y = math.cos(a) * 0.77 * s, math.sin(a) * 0.77 * s
        ta = a + math.pi / 2
        p = [(x + math.cos(ta) * 0.07 * s, y + math.sin(ta) * 0.07 * s),
             (x - math.cos(a) * 0.035 * s, y - math.sin(a) * 0.035 * s),
             (x - math.cos(ta) * 0.07 * s, y - math.sin(ta) * 0.07 * s),
             (x + math.cos(a) * 0.035 * s, y + math.sin(a) * 0.035 * s)]
        m.poly(p)
    return m

def trong_troi(t, rng0):
    rng = np.random.default_rng(11)
    gr = blank(); air = blank()
    s = out_back(seg(t, 0.08, 0.3), 1.3) * (1 - in_cubic(seg(t, 0.75, 1.0)))
    if s > 0.02:
        gr = over(gr, toon(mat_troi_dong(M(), s, t * 0.8), PAL['dong'], flat=True, ow=0.01))
    if 0.0 <= t < 0.3:   # tia sét 2-3 khung, đổi dáng mỗi khung
        rr = np.random.default_rng(int(t * 30))
        w = 0.11 * (1 - seg(t, 0.15, 0.3))
        m = M().poly(bolt(0.05, -1.0, 0, 0.35, w, rr))
        air = over(air, toon(m, PAL['kim'], light=(-1, 0), hl=0.02, core=0.045, rim=0.018))
    if t < 0.12:
        fm = M().circle(0, 0.3, 0.3 * out_cubic(seg(t, 0, 0.12)))
        air = over(air, toon(fm, dict(PAL['kim'], m=PAL['kim']['c']), flat=True, ow=0, alpha=0.9))
    # tia lửa sao văng
    if t > 0.1:
        k = seg(t, 0.1, 0.8); m = M()
        for i in range(6):
            a = -math.pi + i * math.pi / 5
            x = math.cos(a) * 0.7 * out_cubic(k); y = 0.3 + math.sin(a) * 0.6 * out_cubic(k) + 0.8 * k * k
            sz = 0.07 * (1 - k)
            if sz > 0.005: m.poly(star(x, y, sz, sz * 0.4, 4, a))
        air = over(air, toon(m, PAL['kim'], ow=0.009, hl=0.015, core=0.04, rim=0.01))
    return {'ground': gr, 'air': air}

# ------------------------------------------------ Lên cấp / Tiến Hóa: dấu trống đồng + cột sáng sọc
def tien_hoa(t, rng0):
    gr = blank(); air = blank()
    s = out_back(seg(t, 0, 0.3), 1.4) * (1 - in_cubic(seg(t, 0.85, 1.0)))
    if s > 0.02:
        gr = over(gr, toon(mat_troi_dong(M(), s, -t * 1.2), PAL['dong'], flat=True, ow=0.011))
    # cột sáng: 3 dải tròn-đầu (toon, không mờ), co lại theo chiều ngang
    h = out_cubic(seg(t, 0.05, 0.3)); w = 1 - in_cubic(seg(t, 0.45, 0.9))
    if h * w > 0.02:
        m = M()
        for i, (x, ww) in enumerate(((-0.28, 0.07), (0, 0.13), (0.28, 0.07))):
            m.line([(x, 0.35), (x, 0.35 - 1.25 * h + 0.1 * i % 2)], ww * w * 2)
        air = over(air, toon(m, PAL['kim'], light=(-1, 0), hl=0.025, core=0.06, rim=0.015, alpha=0.92))
    # pháo sao ngũ sắc nhỏ (5 hệ) văng lên
    if t > 0.15:
        k = seg(t, 0.15, 1.0)
        for i, el in enumerate(('kim', 'moc', 'thuy', 'hoa', 'tho')):
            m = M()
            for j in range(2):
                a = -math.pi / 2 + (i * 2 + j - 4.5) * 0.28
                x = math.cos(a) * 0.95 * out_cubic(k); y = 0.1 + math.sin(a) * 0.95 * out_cubic(k) + 0.9 * k * k
                sz = 0.075 * (1 - in_cubic(k))
                if sz > 0.005: m.poly(star(x, y, sz, sz * 0.45, 5, k * 6 + j))
            air = over(air, toon(m, PAL[el], ow=0.009, hl=0.015, core=0.04, rim=0.01))
    return {'ground': gr, 'air': air}

# ------------------------------------------------ Báo nguy (đòn quái sắp đánh): vòng hồng tím đầy dần
def bao_nguy(t, rng):
    gr = blank()
    fill = out_cubic(seg(t, 0, 0.75))
    pulse = 1 + 0.04 * math.sin(t * 40)
    m = M().circle(0, 0, 0.9); m.cut(M().circle(0, 0, 0.83))
    gr = over(gr, toon(m, PAL['nguy'], flat=True, ow=0.01))
    m2 = M().circle(0, 0, 0.83 * fill * pulse)
    gr = over(gr, toon(m2, dict(PAL['nguy'], m=PAL['nguy']['m']), flat=True, ow=0, alpha=0.38))
    if t > 0.75:   # nổ: gai ngắn sắc, không phải tròn mềm (quái = góc cạnh)
        k = seg(t, 0.75, 1.0)
        m3 = M().poly(star(0, 0, 0.9 * (0.7 + 0.3 * k), 0.6, 16, 0.1)); m3.cut(M().circle(0, 0, 0.55 + 0.3 * k))
        gr = over(gr, toon(m3, PAL['nguy'], flat=True, ow=0.01, alpha=1 - k))
    return {'ground': gr}

# ------------------------------------------------ Chuỗi cấp: Roi Sắt cấp 1 -> cấp 5 -> Tiến Hóa Roi Lửa Phi Mã
def roi(cap):
    def f(t, rng):
        gr = blank(); air = blank()
        n = {1: 1, 5: 3, 'th': 6}[cap]
        el = 'kim' if cap != 'th' else 'hoa'
        r = {1: 0.6, 5: 0.72, 'th': 0.86}[cap]
        rot = t * math.tau
        m = M()
        for i in range(n):
            a = rot + i * math.tau / n
            m.poly(crescent(0, 0, r, 0.26 if cap == 1 else 0.3, a - 1.0, a))
        pal = PAL[el]
        if cap == 'th':   # Tiến Hóa: viền vàng đồng kép + lõi lửa
            ring = toon(m, PAL['dong'], flat=True, ow=0.03)
            gr = over(gr, ring)
        gr = over(gr, toon(m, pal, flat=False, ow=0.012, hl=0.03, core=0.06, rim=0.015))
        if cap == 5 or cap == 'th':   # cấp 5: thêm vệt đuôi mảnh
            m2 = M()
            for i in range(n):
                a = rot + i * math.tau / n
                m2.poly(crescent(0, 0, r - 0.17, 0.05, a - 1.5, a - 0.6))
            gr = over(gr, toon(m2, pal, flat=True, ow=0.008, alpha=0.8))
        if cap == 'th':   # dấu Tiến Hóa: sao 14 cánh nhỏ ở đầu mỗi roi
            m3 = M()
            for i in range(n):
                a = rot + i * math.tau / n
                m3.poly(star(math.cos(a) * (r - 0.08), math.sin(a) * (r - 0.08), 0.09, 0.045, 7, rot * 2))
            gr = over(gr, toon(m3, PAL['kim'], ow=0.009, hl=0.015, core=0.04, rim=0.01))
        return {'ground': gr}
    return f
