# Xuất hiệu ứng chibi cho game Godot: mỗi hiệu ứng -> 1 atlas/lớp (ground/back/air),
# 4 cột, tối đa 16 khung (~12-16 hình/giây), + bảng tra scripts/fx_chibi_data.gd.
import sys, os, math, json
from multiprocessing import Pool
from PIL import Image
import xem_truoc as X
import khuon as K, tuong as T, the_bai as TB, the_con_lai as T2, quai as Q
from toonfx import to_img
GAME = sys.argv[1]
ROOT = 'assets/fx/chibi'
MAXF, COLS = 16, 4

def jobs():
    J = []
    for hid, (el, ds) in T.TUONG.items():
        for i, (ten, kind, motif, prm) in enumerate(ds):
            J.append((f'tuong/{hid}_{i}', ('tuong', hid, i), kind, i == 3, 1.0))
    for cid, v in TB.THE.items():
        kind = v[3]; k2 = kind if kind in T.BO else 'vung'
        J.append((f'the/{cid}_goc', ('the', cid, 0), k2, False, 1.0))
        J.append((f'the/{cid}_th', ('the', cid, 1), k2, True, 1.12))
    for cid, v in T2.THE2.items():
        J.append((f'the/{cid}', ('the2', cid), v[2], False, 1.0))
    for qid, v in Q.QUAI.items():
        T.BO['_q_' + qid] = v[2]
        J.append((f'quai/{qid}', ('quai', qid), '_q_' + qid, False, 1.0))
    for k in MAU:
        c = X.CFG[k]; T.BO['_m_' + k] = (c[1], c[2], c[3], c[4], 0, c[5])
        J.append((f'mau/{k}', ('mau', k), '_m_' + k, False, 1.0))
    return J

MAU = ['trung_don_hoa', 'trung_don_kim', 'trung_don_moc', 'trung_don_thuy', 'trung_don_tho', 'tien_hoa', 'bao_nguy', 'trong_troi']

def make_fx(src):
    if src[0] == 'tuong':
        _, hid, i = src; el, ds = T.TUONG[hid]; ten, kind, motif, prm = ds[i]
        return K.KHUON[kind](el, motif, bac=i, **prm)
    if src[0] == 'the':
        _, cid, evo = src; ten, ten_th, el, kind, motif, prm, key, prm_th = TB.THE[cid]
        if not evo:
            p = dict(prm); bac = p.pop('bac', 1); return K.KHUON[kind](el, motif, bac=bac, **p)
        p2 = dict(prm); p2.update(prm_th); bac2 = p2.pop('bac', 2)
        return K.tien_hoa_wrap(K.KHUON[kind]('hoa' if cid == 'roi' else el, motif, bac=bac2, **p2), key)
    if src[0] == 'the2':
        ten, el, kind, motif, prm = T2.THE2[src[1]]; p = dict(prm); bac = p.pop('bac', 1)
        return K.KHUON[kind](el, motif, bac=bac, **p)
    if src[0] == 'mau':
        f = X.CFG[src[1]][0]; return lambda t: f(t, None)
    return Q.QUAI[src[1]][1]

def lam(job):
    name, src, kind, lon, scale = job
    if kind.startswith('_q_'): T.BO[kind] = Q.QUAI[src[1]][2]
    if kind.startswith('_m_'): c = X.CFG[src[1]]; T.BO[kind] = (c[1], c[2], c[3], c[4], 0, c[5])
    dur, gw, asz, off, gx, tgt = T.BO[kind]
    if lon: gw = int(gw * 1.1) if gw else 380
    gw = min(470, int(gw * scale)); asz = min(470, int(asz * scale))
    n = max(4, min(MAXF, int(round(dur * 12))))
    fx = make_fx(src)
    frames = [fx(j / (n - 1)) for j in range(n)]
    out = {}
    for key in ('ground', 'back', 'air'):
        if not any(f.get(key) is not None for f in frames): continue
        if key == 'ground' and not gw: continue
        px = gw if key == 'ground' else asz
        cell = 192 if px >= 330 else 160 if px >= 220 else 128
        rows = math.ceil(n / COLS)
        sh = Image.new('RGBA', (COLS * cell, rows * cell))
        for j, f in enumerate(frames):
            v = f.get(key)
            if v is None: continue
            sh.paste(to_img(v, cell), ((j % COLS) * cell, (j // COLS) * cell))
        rel = f'{ROOT}/{name}_{key}.png'
        os.makedirs(os.path.dirname(f'{GAME}/{rel}'), exist_ok=True)
        sh.save(f'{GAME}/{rel}', optimize=True)
        out[key] = 'res://' + rel
    return name, {'n': n, 'dur': dur, 'cols': COLS, 'layers': out, 'gw': gw, 'asz': asz,
                  'off': list(off), 'gx': gx, 'kind': kind if not kind.startswith('_') else kind[1], 'tgt': tgt}

if __name__ == '__main__':
    J = jobs()
    if len(sys.argv) > 2: J = [j for j in J if any(j[0].startswith(p) for p in sys.argv[2:])]
    res = json.load(open('game_manifest.json')) if os.path.exists('game_manifest.json') else {}
    with Pool(4) as p:
        for name, d in p.imap_unordered(lam, J):
            res[name] = d; print('ok', name, d['n'], list(d['layers']), flush=True)
    json.dump(res, open('game_manifest.json', 'w'), ensure_ascii=False, indent=0)
    def gd(v):
        if isinstance(v, dict): return '{' + ', '.join(f'"{k}": {gd(x)}' for k, x in v.items()) + '}'
        if isinstance(v, (list, tuple)): return '[' + ', '.join(gd(x) for x in v) + ']'
        if isinstance(v, str): return f'"{v}"'
        return repr(float(v)) if isinstance(v, float) else str(v)
    lines = ['extends RefCounted', '## Tự sinh bởi cong-cu/hieu-ung-chibi/xuat_game.py, đừng sửa tay.',
             '## Mỗi hiệu ứng: n khung, dur giây, layers (ground/back/air -> atlas 4 cột),',
             '## gw/asz = cỡ decal / lớp nổi (px khung xem trước, tướng cao 170 px), off = lệch neo lớp nổi.', '', 'const FX := {']
    for k in sorted(res): lines.append(f'\t"{k}": {gd(res[k])},')
    lines.append('}')
    open(f'{GAME}/scripts/fx_chibi_data.gd', 'w').write('\n'.join(lines) + '\n')
    print('total', len(res))
