import math, os, sys, numpy as np
from PIL import Image, ImageEnhance, ImageDraw
from toonfx import to_img, OUT
import hieu_ung as H

A = '/mnt/project-files/tram-trung-godot/game/assets/'
OUTD = sys.argv[1] if len(sys.argv) > 1 else 'out'
os.makedirs(OUTD, exist_ok=True)
W = 480
FPS = 20

def nen():
    t = Image.open(A + 'ground/dat.png').convert('RGB').resize((512, 512))
    g = Image.new('RGB', (W, W))
    for y in range(0, W, 512):
        for x in range(0, W, 512): g.paste(t, (x, y))
    g = ImageEnhance.Color(g).enhance(0.75); g = ImageEnhance.Brightness(g).enhance(0.9)
    return g.convert('RGBA')

HERO = Image.open(A + 'heroes/chan-dung/giong.webp').convert('RGBA')
HERO = HERO.resize((int(HERO.width * 170 / HERO.height), 170), Image.LANCZOS)
QUAI = Image.open(A + 'enemies/thuy.webp').convert('RGBA')
QUAI = QUAI.resize((int(QUAI.width * 110 / QUAI.height), 110), Image.LANCZOS)
BG = nen()

def bong(img, cx, cy, rx):
    l = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    d.ellipse([cx - rx, cy - rx * 0.4, cx + rx, cy + rx * 0.4], fill=(20, 12, 6, 80)); img.alpha_composite(l)

# fx, thời lượng, cỡ decal sân (px), cỡ lớp nổi (px), lệch neo lớp nổi so với chân, mục tiêu ('hero'|'quai')
CFG = {
 'trung_don_hoa':  (H.trung_don('hoa'), 0.35, 0, 200, (0, -50), 'quai'),
 'trung_don_kim':  (H.trung_don('kim'), 0.35, 0, 200, (0, -50), 'quai'),
 'trung_don_moc':  (H.trung_don('moc'), 0.35, 0, 200, (0, -50), 'quai'),
 'trung_don_thuy': (H.trung_don('thuy'), 0.35, 0, 200, (0, -50), 'quai'),
 'trung_don_tho':  (H.trung_don('tho'), 0.35, 0, 200, (0, -50), 'quai'),
 'gom_vo':         (H.gom_vo, 0.7, 0, 230, (0, -45), 'quai_vo'),
 'giong_dam':      (H.gion_dam, 0.45, 0, 330, (150, -70), 'hero'),
 'phun_lua':       (H.phun_lua, 1.8, 400, 400, (0, -70), 'hero'),
 'bong_nuoc':      (H.bong_nuoc, 0.9, 380, 300, (0, -60), 'hero'),
 'gio_la':         (H.gio_la, 1.0, 400, 380, (0, -40), 'hero'),
 'riu_bo':         (H.riu_bo, 0.5, 0, 340, (0, -60), 'hero'),
 'doi_dap':        (H.doi_dap, 0.9, 340, 330, (0, -90), 'diem'),
 'trong_troi':     (H.trong_troi, 0.8, 300, 360, (0, -110), 'quai'),
 'tien_hoa':       (H.tien_hoa, 1.4, 340, 380, (0, -110), 'hero'),
 'bao_nguy':       (H.bao_nguy, 1.0, 300, 0, (0, 0), 'diem'),
 'roi_cap1':       (H.roi(1), 1.0, 360, 0, (0, 0), 'hero'),
 'roi_cap5':       (H.roi(5), 1.0, 360, 0, (0, 0), 'hero'),
 'roi_tien_hoa':   (H.roi('th'), 1.0, 380, 0, (0, 0), 'hero'),
}

def render(name, frames=True):
    fx, dur, gw, asz, off, tgt = CFG[name]
    n = max(2, int(round(dur * FPS)))
    fx_frames, sheet = [], []
    for i in range(n):
        t = i / (n - 1)
        r = fx(t, None)
        fx_frames.append({k: (to_img(v, OUT) if v is not None else None) for k, v in r.items()})
    fx_frames.append({})  # khung trống cuối
    out = []
    feet = (W // 2, 330)
    for f in fx_frames + [{}] * int(0.45 * FPS):
        img = BG.copy()
        if f.get('ground') is not None and gw:
            gimg = f['ground'].resize((gw, int(gw * 0.55)), Image.LANCZOS)
            img.alpha_composite(gimg, (feet[0] - gw // 2, feet[1] - int(gw * 0.55) // 2))
        if f.get('back') is not None and asz:
            bimg = f['back'].resize((asz, asz), Image.LANCZOS)
            img.alpha_composite(bimg, (feet[0] + off[0] - asz // 2, feet[1] + off[1] - asz // 2))
        if tgt in ('hero',) or name.startswith('roi'):
            bong(img, feet[0], feet[1], 40); img.alpha_composite(HERO, (feet[0] - HERO.width // 2, feet[1] - HERO.height + 8))
        if tgt == 'quai' or (tgt == 'quai_vo' and not f.get('air')):
            bong(img, feet[0], feet[1], 30); img.alpha_composite(QUAI, (feet[0] - QUAI.width // 2, feet[1] - QUAI.height + 6))
        if tgt == 'quai_vo' and f.get('air') is not None and f is fx_frames[0]:
            img.alpha_composite(QUAI, (feet[0] - QUAI.width // 2, feet[1] - QUAI.height + 6))
        if f.get('air') is not None and asz:
            aimg = f['air'].resize((asz, asz), Image.LANCZOS)
            img.alpha_composite(aimg, (feet[0] + off[0] - asz // 2, feet[1] + off[1] - asz // 2))
        out.append(img.convert('RGB'))
    out[0].save(f'{OUTD}/{name}.webp', save_all=True, append_images=out[1:], duration=int(1000 / FPS), loop=0, quality=82)
    # tấm khung tĩnh đẹp nhất (giữa) cho bảng tổng hợp
    best = out[min(len(fx_frames) - 2, max(1, int(len(fx_frames) * 0.3)))]
    best.save(f'{OUTD}/{name}.jpg', quality=88)
    # sprite sheet trong suốt (lớp nổi) để đưa vào game
    if frames:
        for key in ('air', 'ground', 'back'):
            fr = [f[key] for f in fx_frames[:-1] if f.get(key) is not None]
            if not fr: continue
            cols = 4; rows = math.ceil(len(fr) / cols); c = 192
            sh = Image.new('RGBA', (cols * c, rows * c))
            for j, im in enumerate(fr): sh.paste(im.resize((c, c), Image.LANCZOS), ((j % cols) * c, (j // cols) * c))
            sh.save(f'{OUTD}/sheet_{name}_{key}.png')
    return out

if __name__ == '__main__':
    names = sys.argv[2:] or list(CFG)
    for nm in names:
        render(nm); print('ok', nm, flush=True)
