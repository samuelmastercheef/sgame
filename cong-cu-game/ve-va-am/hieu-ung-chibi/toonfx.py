# Thư viện vẽ hiệu ứng chibi "kẹo gốm" cho Trăm Trứng: hình khối đặc, 3 tông màu cel,
# viền sẫm cùng hệ màu (không đen tuyệt đối), lõi sáng lệch về phía nguồn sáng (trên-trái).
import math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt

D = 768          # độ phân giải vẽ (vẽ to rồi thu nhỏ cho mịn)
OUT = 384        # cỡ 1 khung xuất

def hx(s):
    s = s.lstrip('#'); return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))

# Bảng màu Ngũ Hành: o=viền, d=tối, m=giữa, l=sáng, c=lõi
PAL = {
 'hoa':  dict(o='#6B1A10', d='#D8361E', m='#FF7A1F', l='#FFC233', c='#FFF3B0'),
 'moc':  dict(o='#163D22', d='#2E8B3E', m='#5CC93F', l='#A8EB5A', c='#F0FFC4'),
 'kim':  dict(o='#5A3A08', d='#C98A16', m='#F2B92A', l='#FFE27A', c='#FFFBE3'),
 'thuy': dict(o='#12306E', d='#2466D6', m='#3FA4F5', l='#8FDCFF', c='#EEFCFF'),
 'tho':  dict(o='#4A2A12', d='#9A5E2A', m='#D08F45', l='#F0C27A', c='#FFF2D2'),
 'khoi': dict(o='#6B5A4A', d='#C9B7A2', m='#EDE2D1', l='#FFF8EC', c='#FFFFFF'),
 'nguy': dict(o='#3A0F2E', d='#A3205A', m='#E8457A', l='#FF9AB8', c='#FFE3EC'),
 'dong': dict(o='#4A2A06', d='#A86A12', m='#D9A23A', l='#F7D57A', c='#FFF6D8'),  # đồng thau Đông Sơn
 'men_xanh': dict(o='#173A52', d='#2C7FA3', m='#5BBAD6', l='#BDEBF5', c='#FFFFFF'),  # men gốm quái
}
for k in PAL: PAL[k] = {a: hx(v) for a, v in PAL[k].items()}

def P(x, y):  # toạ độ chuẩn [-1,1] -> pixel
    return ((x + 1) * 0.5 * D, (y + 1) * 0.5 * D)

class M:
    """Mặt nạ hình (vẽ nhiều hình cùng bảng màu vào 1 mặt nạ -> viền gộp kiểu toon)."""
    def __init__(self):
        self.im = Image.new('L', (D, D), 0); self.d = ImageDraw.Draw(self.im)
    def poly(self, pts, v=255): self.d.polygon([P(*p) for p in pts], fill=v); return self
    def circle(self, x, y, r, v=255):
        a, b = P(x - r, y - r); c, e = P(x + r, y + r); self.d.ellipse([a, b, c, e], fill=v); return self
    def ellipse(self, x, y, rx, ry, v=255):
        a, b = P(x - rx, y - ry); c, e = P(x + rx, y + ry); self.d.ellipse([a, b, c, e], fill=v); return self
    def line(self, pts, w, v=255):
        self.d.line([P(*p) for p in pts], fill=v, width=max(1, int(w * D / 2)), joint='curve')
        for p in (pts[0], pts[-1]): self.circle(p[0], p[1], w / 2, v)
        return self
    def cut(self, other):
        a = np.asarray(self.im) > 127; b = np.asarray(other.im) > 127
        self.im = Image.fromarray(((a & ~b) * 255).astype(np.uint8)); self.d = ImageDraw.Draw(self.im); return self
    def arr(self): return np.asarray(self.im) > 127

# ---------------------------------------------------------------- hình cơ bản
def star(cx, cy, ro, ri, n, rot=0.0):
    return [(cx + math.cos(rot + i * math.pi / n) * (ro if i % 2 == 0 else ri),
             cy + math.sin(rot + i * math.pi / n) * (ro if i % 2 == 0 else ri)) for i in range(2 * n)]

def flame(cx, cy, w, h, lean=0.0, k=24):
    """Lưỡi lửa giọt nước đáy tròn, đỉnh nhọn hướng lên (y âm)."""
    pts = []
    for i in range(k + 1):
        a = i / k * math.tau
        s = math.sin(a); c = math.cos(a)
        y = -c  # -1 đỉnh, +1 đáy
        r = w * (0.5 * (1 - y)) ** 0.0 if False else w * math.sqrt(max(0, (1 + y) / 2)) * (1.15 - 0.15 * y)
        pts.append((cx + s * r * 0.5 + lean * (1 - (y + 1) / 2) * h * 0.5, cy + y * h * 0.5))
    return pts

def drop(cx, cy, r, ang=-math.pi / 2, tail=2.2, k=24):
    """Giọt nước: tròn ở đầu, nhọn đuôi; ang = hướng của đuôi."""
    pts = []
    for i in range(k):
        a = i / k * math.tau
        rr = r * (1 + (tail - 1) * max(0, math.cos(a)) ** 6)
        x = math.cos(a) * rr; y = math.sin(a) * r * (0.9 if math.cos(a) > 0 else 1)
        pts.append((cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)))
    return pts

def leaf(cx, cy, L, W, ang, k=20):
    pts = []
    for i in range(k):
        t = i / (k - 1)
        x = (t - 0.5) * L; y = math.sin(t * math.pi) * W / 2 * (1 - 0.3 * t)
        pts.append((x, y))
    for i in range(k):
        t = 1 - i / (k - 1)
        x = (t - 0.5) * L; y = -math.sin(t * math.pi) * W / 2 * (1 - 0.3 * t)
        pts.append((x, y))
    ca, sa = math.cos(ang), math.sin(ang)
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]

def crescent(cx, cy, r, w, a0, a1, k=60, taper=True):
    """Vệt chém cung tròn: dày ở giữa (hoặc đầu), mỏng hai đầu."""
    out, inn = [], []
    for i in range(k + 1):
        t = i / k; a = a0 + (a1 - a0) * t
        ww = w * (math.sin(t * math.pi) ** 0.8 if taper else 1) * (0.4 + 0.6 * t)
        out.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
        inn.append((cx + math.cos(a) * (r - ww), cy + math.sin(a) * (r - ww)))
    return out + inn[::-1]

def rock(cx, cy, r, rng, n=7, rot=0.0):
    angs = sorted(rng.uniform(0, math.tau, n))
    return [(cx + math.cos(a + rot) * r * rng.uniform(0.75, 1.1), cy + math.sin(a + rot) * r * rng.uniform(0.75, 1.1)) for a in angs]

def bolt(x0, y0, x1, y1, w, rng, seg=7, jit=0.18):
    pts = [(x0, y0)]
    for i in range(1, seg):
        t = i / seg
        pts.append((x0 + (x1 - x0) * t + rng.uniform(-jit, jit) * (1 if i % 2 else -1) * 0.6, y0 + (y1 - y0) * t))
    pts.append((x1, y1))
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        ww = w * (1 - 0.75 * i / seg)
        L.append((x - ww, y)); R.append((x + ww, y))
    return L + R[::-1]

def ring_saw(cx, cy, r0, r1, n, k_inner=True):
    """Vành răng cưa Đông Sơn: tam giác chĩa ra ngoài giữa r0..r1."""
    pts = []
    for i in range(2 * n):
        a = i * math.pi / n
        r = r1 if i % 2 == 0 else r0
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    return pts

# ---------------------------------------------------------------- tô màu toon
def toon(mask, pal, ow=0.014, rim=0.022, light=(-0.6, -0.8), hl=0.05, core=0.11, alpha=1.0, flat=False, no_core=False):
    """Mặt nạ -> RGBA(D) 3 tông + viền. ow/rim/hl/core tính theo đơn vị chuẩn (1 = nửa khung)."""
    m = mask.arr() if isinstance(mask, M) else mask
    rgba = np.zeros((D, D, 4), np.float32)
    if not m.any(): return rgba
    px = D / 2
    o = ow * px
    dout = edt(~m); din = edt(m)
    outl = (dout <= o) & ~m
    lx, ly = light
    def roll(a, dist):
        return np.roll(a, (int(round(-ly * dist * px)), int(round(-lx * dist * px))), axis=(0, 1))
    col = np.zeros((D, D, 3), np.float32)
    col[outl] = pal['o']
    col[m] = pal['m']
    if not flat:
        # cạnh khuất sáng (dưới-phải) tối
        shadow = m & ~np.roll(m, (int(round(ly * rim * px)), int(round(lx * rim * px))), axis=(0, 1))
        shadow |= m & (din < 0.35 * rim * px)
        col[shadow] = pal['d']
        e1 = din >= hl * px
        light_m = np.roll(e1, (int(round(ly * hl * 0.8 * px)), int(round(lx * hl * 0.8 * px))), axis=(0, 1)) & m & ~shadow
        col[light_m] = pal['l']
        if not no_core:
            e2 = din >= core * px
            core_m = np.roll(e2, (int(round(ly * core * 0.9 * px)), int(round(lx * core * 0.9 * px))), axis=(0, 1)) & light_m
            col[core_m] = pal['c']
    a = (m | outl).astype(np.float32) * alpha
    rgba[..., :3] = col; rgba[..., 3] = a
    return rgba

def soft(mask_fn, color, alpha=0.3, blur=0.05):
    """Quầng mềm phụ trợ (chỉ làm lớp nền, không làm thân hiệu ứng)."""
    from PIL import ImageFilter
    m = mask_fn.im.filter(ImageFilter.GaussianBlur(blur * D / 2))
    a = np.asarray(m, np.float32) / 255 * alpha
    rgba = np.zeros((D, D, 4), np.float32); rgba[..., :3] = color; rgba[..., 3] = a
    return rgba

def over(dst, src):
    a = src[..., 3:4]
    out = dst.copy()
    out[..., :3] = src[..., :3] * a + dst[..., :3] * (1 - a) * (dst[..., 3:4] > 0) + src[..., :3] * 0 
    # alpha-over chuẩn (không nhân trước)
    da = dst[..., 3:4]
    oa = a + da * (1 - a)
    rgb = (src[..., :3] * a + dst[..., :3] * da * (1 - a)) / np.maximum(oa, 1e-6)
    out[..., :3] = rgb; out[..., 3:4] = oa
    return out

def blank(): return np.zeros((D, D, 4), np.float32)

def to_img(rgba, size=OUT):
    im = Image.fromarray(np.clip(rgba, 0, 255 if False else 255).astype(np.uint8) if False else None) if False else None
    arr = rgba.copy(); arr[..., 3] *= 255
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGBA')
    return im.resize((size, size), Image.LANCZOS)

# easing
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a))
def out_back(x, s=1.9): x -= 1; return 1 + x * x * ((s + 1) * x + s)
def out_cubic(x): return 1 - (1 - x) ** 3
def in_cubic(x): return x ** 3

def flame3(m, cx, cy, w, h, lean=0.0, ph=0):
    """Ngọn lửa 3 lưỡi gộp (dáng lửa hoạt hình)."""
    m.poly(flame(cx, cy, w, h, lean))
    k1 = 0.55 + 0.1 * (ph % 3) / 2; k2 = 0.6 + 0.1 * ((ph + 1) % 3) / 2
    m.poly(flame(cx - w * 0.32, cy + h * (1 - k1) * 0.5, w * 0.62, h * k1, lean - 0.45))
    m.poly(flame(cx + w * 0.32, cy + h * (1 - k2) * 0.5, w * 0.62, h * k2, lean + 0.45))
    return m
