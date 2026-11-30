# Vẽ texture nền kiểu vẽ tay, lát liền mạch (seamless) 1024x1024:
#   co.png (cỏ), dat.png (sân đất), da.png (sân đá lát) + *_n.png (normal map).
# Chạy: python3 cong-cu/ve_nen.py assets/ground
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 1024
out = sys.argv[1] if len(sys.argv) > 1 else "assets/ground"
os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(7)


def noise(period, seed):
    """Value noise tuần hoàn (lát liền mạch), giá trị 0..1."""
    r = np.random.default_rng(seed)
    g = r.random((period, period))
    x = np.linspace(0, period, N, endpoint=False)
    i0 = np.floor(x).astype(int); f = x - i0; i1 = (i0 + 1) % period
    f = f * f * (3 - 2 * f)
    a = g[np.ix_(i0, i0)]; b = g[np.ix_(i0, i1)]; c = g[np.ix_(i1, i0)]; d = g[np.ix_(i1, i1)]
    fx = f[None, :]; fy = f[:, None]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def fbm(base, octaves, seed):
    v = np.zeros((N, N)); amp = 1.0; tot = 0
    for o in range(octaves):
        v += noise(base * 2 ** o, seed + o) * amp; tot += amp; amp *= 0.5
    return v / tot


def lerp(a, b, t):
    return a + (b - a) * t[..., None]


def wrap_draw(draw_fn):
    """Vẽ nét tại 9 vị trí lệch để mép ảnh liền nhau."""
    for dx in (-N, 0, N):
        for dy in (-N, 0, N):
            draw_fn(dx, dy)


def normal_from_height(h, strength):
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * strength
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * strength
    n = np.dstack([-gx, gy, np.ones_like(h)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    return Image.fromarray(((n * 0.5 + 0.5) * 255).astype(np.uint8))


def save(img_arr, name):
    Image.fromarray(np.clip(img_arr * 255, 0, 255).astype(np.uint8)).save(os.path.join(out, name))


# ------------------------------------------------------------------ CỎ
def ve_co():
    t = fbm(4, 5, 10)
    base = lerp(np.array([0.20, 0.34, 0.14]), np.array([0.33, 0.48, 0.18]), t)
    dry = fbm(3, 3, 20)
    base = lerp(base, np.array([0.45, 0.47, 0.22]), np.clip((dry - 0.6) * 2.5, 0, 1) * 0.6)
    img = Image.fromarray((base * 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    pal = [(48, 82, 30), (70, 112, 38), (98, 140, 50), (128, 164, 62), (40, 66, 26), (150, 170, 80)]
    for _ in range(26000):
        x, y = rng.uniform(0, N, 2)
        ln = rng.uniform(8, 20); ang = rng.uniform(-0.5, 0.5) - math.pi / 2
        bend = rng.uniform(-0.3, 0.3)
        col = pal[rng.integers(len(pal))] + (int(rng.uniform(150, 235)),)
        w = int(rng.integers(1, 3))
        def f(dx, dy, x=x, y=y, ln=ln, ang=ang, bend=bend, col=col, w=w):
            mx = x + math.cos(ang) * ln * 0.5 + bend * 4; my = y + math.sin(ang) * ln * 0.5
            ex = x + math.cos(ang + bend) * ln; ey = y + math.sin(ang + bend) * ln
            d.line([(x + dx, y + dy), (mx + dx, my + dy), (ex + dx, ey + dy)], fill=col, width=w)
        if x < 30 or y < 30 or x > N - 30 or y > N - 30:
            wrap_draw(f)
        else:
            f(0, 0)
    # Hoa dại nhỏ, thưa
    for _ in range(90):
        x, y = rng.uniform(20, N - 20, 2)
        col = [(236, 224, 150), (240, 240, 230), (226, 150, 170)][rng.integers(3)]
        d.ellipse([x - 2.5, y - 2.5, x + 2.5, y + 2.5], fill=col + (230,))
    img = img.convert("RGB").filter(ImageFilter.SMOOTH)
    img.save(os.path.join(out, "co.png"))
    h = np.asarray(img.convert("L"), dtype=np.float32) / 255
    normal_from_height(h, 2.0).save(os.path.join(out, "co_n.png"))


# ------------------------------------------------------------------ ĐẤT
def ve_dat():
    t = fbm(5, 6, 30)
    base = lerp(np.array([0.36, 0.27, 0.18]), np.array([0.55, 0.43, 0.29]), t)
    h = t * 0.4
    # Vệt bánh xe / dấu chân mờ
    streak = fbm(2, 3, 33)
    base *= (0.9 + 0.15 * streak)[..., None]
    img = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    hmap = Image.fromarray((h * 255).astype(np.uint8))
    hd = ImageDraw.Draw(hmap)
    # Sỏi
    for _ in range(420):
        x, y = rng.uniform(0, N, 2); r = rng.uniform(2.5, 7) * (1 if rng.random() < 0.85 else 1.7)
        sq = rng.uniform(0.6, 1.0)
        g = int(rng.uniform(110, 150)); col = (g, int(g * 0.84), int(g * 0.66))
        def f(dx, dy, x=x, y=y, r=r, sq=sq, col=col):
            box = [x - r + dx, y - r * sq + dy, x + r + dx, y + r * sq + dy]
            k = int(rng.integers(5, 8)); poly = []
            for q in range(k):
                aa = q / k * math.tau + rng.uniform(-0.3, 0.3); rr = r * rng.uniform(0.75, 1.1)
                poly.append((x + dx + math.cos(aa) * rr, y + dy + math.sin(aa) * rr * sq))
            d.polygon([(px + 0.8, py + 1.2) for px, py in poly], fill=(60, 42, 26, 70))
            d.polygon(poly, fill=col + (235,))
            hd.ellipse(box, fill=230)
        wrap_draw(f) if (x < 20 or y < 20 or x > N - 20 or y > N - 20) else f(0, 0)
    # Vết nứt
    for _ in range(40):
        x, y = rng.uniform(40, N - 40, 2); pts = [(x, y)]
        a = rng.uniform(0, math.tau)
        for _ in range(int(rng.integers(4, 9))):
            a += rng.uniform(-0.8, 0.8); x += math.cos(a) * 9; y += math.sin(a) * 9; pts.append((x, y))
        d.line(pts, fill=(52, 36, 22, 150), width=2)
        hd.line(pts, fill=0, width=2)
    # Cỏ lơ thơ
    for _ in range(500):
        x, y = rng.uniform(10, N - 10, 2)
        for _k in range(int(rng.integers(2, 5))):
            a = -math.pi / 2 + rng.uniform(-0.6, 0.6); ln = rng.uniform(4, 9)
            d.line([(x, y), (x + math.cos(a) * ln, y + math.sin(a) * ln)], fill=(86, 112, 44, 200), width=1)
    img = img.convert("RGB")
    img.save(os.path.join(out, "dat.png"))
    hh = np.asarray(hmap.filter(ImageFilter.GaussianBlur(1.2)), dtype=np.float32) / 255
    normal_from_height(hh, 3.0).save(os.path.join(out, "dat_n.png"))


# ------------------------------------------------------------------ ĐÁ LÁT
def ve_da():
    # Voronoi tuần hoàn: mỗi viên đá một ô.
    cells = 46
    pts = rng.random((cells, 2)) * N
    # Nới đều các điểm (Lloyd) để viên đá to nhỏ vừa phải, không có viên mảnh như lưỡi dao.
    for _ in range(4):
        sm = rng.random((20000, 2)) * N
        dd = np.full(len(sm), 1e9); own = np.zeros(len(sm), int)
        for i in range(cells):
            for dx in (-N, 0, N):
                for dy in (-N, 0, N):
                    q = np.hypot(sm[:, 0] - pts[i, 0] - dx, sm[:, 1] - pts[i, 1] - dy)
                    m = q < dd; dd[m] = q[m]; own[m] = i
        for i in range(cells):
            sel = sm[own == i]
            if len(sel):
                # trung bình theo vòng tròn để giữ tuần hoàn
                ang = sel / N * math.tau
                pts[i] = (np.arctan2(np.sin(ang).mean(0), np.cos(ang).mean(0)) % math.tau) / math.tau * N
    tiled = np.concatenate([pts + np.array([dx, dy]) for dx in (-N, 0, N) for dy in (-N, 0, N)])
    ids = np.tile(np.arange(cells), 9)
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
    best = np.full((N, N), 1e9, np.float32); second = np.full((N, N), 1e9, np.float32); owner = np.zeros((N, N), int)
    for p, i in zip(tiled, ids):
        dd = np.hypot(xx - p[0], yy - p[1])
        m = dd < best
        second = np.where(m, best, np.minimum(second, dd))
        owner = np.where(m, i, owner)
        best = np.where(m, dd, best)
    edge = second - best                     # khoảng cách tới mạch vữa
    gap = 5.0
    stone = np.clip((edge - gap) / 14.0, 0, 1)  # 0 ở mạch, 1 ở giữa viên
    bevel = np.sqrt(stone)
    grain = fbm(8, 5, 50)
    tone = rng.uniform(0.0, 1.0, cells)[owner]
    warm = rng.uniform(0.0, 1.0, cells)[owner]
    c1 = np.array([0.46, 0.45, 0.41]); c2 = np.array([0.62, 0.59, 0.52]); c3 = np.array([0.56, 0.50, 0.40])
    col = lerp(lerp(c1, c2, tone), c3, warm * 0.5)
    col *= (0.88 + 0.2 * grain)[..., None]
    speck = rng.random((N, N)) < 0.02
    col[speck] *= 0.8
    col *= (0.72 + 0.28 * bevel)[..., None]
    # Rêu ở mạch vữa
    moss = fbm(4, 4, 60)
    mortar = 1 - np.clip(edge / gap, 0, 1)
    mortar_col = lerp(np.array([0.28, 0.25, 0.20]), np.array([0.26, 0.36, 0.16]), np.clip((moss - 0.45) * 3, 0, 1))
    col = lerp(col, mortar_col, mortar)
    save(np.clip(col, 0, 1), "da.png")
    h = bevel * 0.8 + grain * 0.2
    normal_from_height(h.astype(np.float32), 2.5).save(os.path.join(out, "da_n.png"))


ve_co(); print("co"); ve_dat(); print("dat"); ve_da(); print("da")
