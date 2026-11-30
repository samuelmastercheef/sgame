# Chuỗi 4 bậc hiệu ứng cho 12 tướng: đòn thường -> chiêu 12s -> chiêu 20s -> chiêu cuối 40s.
import sys, os, math
from multiprocessing import Pool
from PIL import Image
import khuon as K
from toonfx import to_img, OUT
import xem_truoc as X

E = 'hoa', 'moc', 'kim', 'thuy', 'tho'
# tướng: (hệ, [(tên chiêu, kind, motif, tham số)] x4)
TUONG = {
 'giong': ('hoa', [('Đâm giáo', 'giao', K.m_lua, {}), ('Ánh Mắt', 'no_quanh', K.m_lua, {}), ('Vác Tre', 'quet', K.m_tre, {'arc': 3.6, 'r': 0.85, 'w': 0.34}), ('Phun Lửa', 'vung', K.m_lua, {})]),
 'lang_lieu': ('hoa', [('Ném bánh dày', 'banh', K.m_banh_day, {'spin': True}), ('Bánh Dày', 'duong_thang', K.m_banh_day, {'roll': True}), ('Bánh Chưng', 'hoi_mau', K.m_banh, {}), ('Lễ Tổ', 'trieu_hoi', K.m_huong, {})]),
 'au_co': ('moc', [('Lông hạc', 'phep', K.m_long_hac, {}), ('Tiếng Hạc', 'loat', K.m_long_hac, {'n': 8}), ('Lên Núi Xuống Biển', 'trieu_hoi', K.m_trung, {}), ('Lời Mẹ Tiên', 'hoi_mau', K.m_sen, {})]),
 'chu_cuoi': ('moc', [('Chém rìu', 'riu', K.m_la_da, {'arc': 2.4}), ('Rìu Bay', 'bumerang', K.m_riu, {}), ('Lá Đa', 'vung', K.m_la_da, {}), ('Bay Lên Cung Trăng', 'bat_tu', K.m_trang, {})]),
 'anh_khoai': ('moc', [('Đâm tre', 'giao', K.m_tre, {}), ('Khắc Nhập', 'keo', K.m_tre, {}), ('Cây Tre Trăm Đốt', 'duong_thang', K.m_tre, {}), ('Khắc Xuất', 'no_quanh', K.m_tre, {})]),
 'thach_sanh': ('kim', [('Chém rìu', 'riu', K.m_sao4, {'arc': 2.2}), ('Rìu Bổ Củi', 'quet', K.m_riu, {'arc': 3.4, 'w': 0.36}), ('Cung Tên Vàng', 'loat', K.m_ten, {'n': 12}), ('Tiếng Đàn Thần', 'so_hai', K.m_not_nhac, {})]),
 'an_duong_vuong': ('kim', [('Bắn nỏ', 'no', K.m_ten, {}), ('Tên Đồng', 'quat', K.m_ten, {'n': 9}), ('Xoắn Vòng Thành', 'thanh_luy', K.m_thanh, {'spiral': True, 'n': 12}), ('Nỏ Liên Châu', 'lien_thanh', K.m_ten, {})]),
 'coc': ('thuy', [('Gợn nước', 'phep', K.m_gon, {}), ('Đánh Trống', 'no_quanh', K.m_giot, {}), ('Mai Phục', 'trieu_hoi', K.m_co, {}), ('Nghiến Răng Gọi Mưa', 'mua_set', K.m_giot, {})]),
 'tam': ('thuy', [('Bong bóng', 'phep', K.m_bong, {}), ('Chim Vàng Anh', 'loat', K.m_chim, {'n': 6}), ('Bống Bống', 'hoi_mau', K.m_giot, {}), ('Quả Thị', 'bat_tu', K.m_qua_thi, {})]),
 'chu_dong_tu': ('thuy', [('Gậy gõ', 'gay', K.m_gon, {}), ('Nón Thần', 'bumerang', K.m_non, {}), ('Gậy Thần', 'no_quanh', K.m_bong, {}), ('Đêm Hóa Thành', 'no_quanh', K.m_sao_dem, {})]),
 'son_tinh': ('tho', [('Gậy nện', 'gay', K.m_da, {}), ('Bốc Đồi', 'nem', K.m_nui, {}), ('Dời Non', 'thanh_luy', K.m_nui, {}), ('Núi Cao Ngăn Lũ', 'no_quanh', K.m_nui, {})]),
 'mai_an_tiem': ('tho', [('Chém rìu', 'riu', K.m_da, {'arc': 2.4}), ('Ném Dưa', 'nem', K.m_dua, {}), ('Đảo Hoang', 'vung', K.m_cat, {}), ('Gieo Hạt Dưa', 'trieu_hoi', K.m_mam, {})]),
}
TEN = {'giong': 'Thánh Gióng', 'lang_lieu': 'Lang Liêu', 'au_co': 'Âu Cơ', 'chu_cuoi': 'Chú Cuội', 'anh_khoai': 'Anh Khoai',
       'thach_sanh': 'Thạch Sanh', 'an_duong_vuong': 'An Dương Vương', 'coc': 'Cóc', 'tam': 'Tấm', 'chu_dong_tu': 'Chử Đồng Tử',
       'son_tinh': 'Sơn Tinh', 'mai_an_tiem': 'Mai An Tiêm'}
# bố cục xem trước theo kind: (thời lượng, cỡ decal, cỡ lớp nổi, lệch neo nổi, lệch x decal, mục tiêu)
BO = {
 'giao': (0.45, 0, 330, (150, -70), 0, 'hero'), 'riu': (0.5, 0, 340, (0, -60), 0, 'hero'), 'quet': (0.55, 0, 400, (0, -60), 0, 'hero'),
 'gay': (0.55, 320, 320, (0, -48), 0, 'hero'), 'ten': (0.6, 0, 360, (115, -70), 0, 'hero'), 'no': (0.6, 0, 360, (115, -70), 0, 'hero'),
 'phep': (0.6, 0, 360, (115, -70), 0, 'hero'), 'banh': (0.6, 0, 360, (115, -60), 0, 'hero'),
 'no_quanh': (0.9, 400, 400, (0, -50), 0, 'hero'), 'vung': (1.6, 400, 400, (0, -60), 0, 'hero'), 'loat': (0.8, 300, 420, (0, -42), 0, 'hero'),
 'quat': (0.7, 0, 420, (105, -70), 0, 'hero'), 'lien_thanh': (1.2, 380, 420, (115, -70), 0, 'hero'), 'nem': (1.0, 320, 380, (0, -28), 0, 'diem'),
 'trieu_hoi': (1.1, 380, 380, (0, -60), 0, 'hero'), 'thanh_luy': (1.2, 420, 420, (0, -63), 0, 'hero'), 'hoi_mau': (1.1, 360, 360, (0, -54), 0, 'hero'),
 'keo': (1.0, 400, 400, (0, -50), 0, 'hero'), 'duong_thang': (0.9, 420, 420, (150, -40), 150, 'hero'), 'mua_set': (1.8, 360, 420, (0, -60), 0, 'hero'),
 'so_hai': (1.2, 420, 420, (0, -30), 0, 'hero'), 'bat_tu': (1.6, 380, 380, (0, -60), 0, 'hero'), 'bumerang': (1.0, 0, 400, (90, -70), 0, 'hero'),
}
OUTD = 'out_tuong'

def lam(job):
    hid, i = job
    el, ds = TUONG[hid]; ten, kind, motif, prm = ds[i]
    fx = K.KHUON[kind](el, motif, bac=i, **prm)
    return xuat(f'{hid}_{i}', fx, kind, i == 3)

def xuat(nm, fx, kind, lon=False, scale=1.0, outd=None):
    outd = outd or OUTD
    dur, gw, asz, off, gx, tgt = BO[kind]
    if lon: gw = int(gw * 1.1) if gw else 380
    gw = min(470, int(gw * scale)); asz = min(470, int(asz * scale))
    n = max(2, int(round(dur * X.FPS)))
    frs = []
    for j in range(n):
        r = fx(j / (n - 1))
        frs.append({k: to_img(v, OUT) for k, v in r.items() if v is not None})
    feet = (X.W // 2, 330)
    if gx: feet_g = (feet[0] + gx, feet[1])
    else: feet_g = feet
    out = []
    from PIL import Image as I
    for f in frs + [{}] * int(0.45 * X.FPS):
        img = X.BG.copy()
        if f.get('ground') is not None and gw:
            g = f['ground'].resize((gw, int(gw * 0.55)), I.LANCZOS); img.alpha_composite(g, (feet_g[0] - gw // 2, feet_g[1] - int(gw * 0.55) // 2))
        if f.get('back') is not None:
            b = f['back'].resize((asz, asz), I.LANCZOS); img.alpha_composite(b, (feet[0] + off[0] - asz // 2, feet[1] + off[1] - asz // 2))
        if tgt == 'hero':
            X.bong(img, feet[0], feet[1], 40); img.alpha_composite(X.HERO, (feet[0] - X.HERO.width // 2, feet[1] - X.HERO.height + 8))
        if f.get('air') is not None:
            a = f['air'].resize((asz, asz), I.LANCZOS); img.alpha_composite(a, (feet[0] + off[0] - asz // 2, feet[1] + off[1] - asz // 2))
        out.append(img.convert('RGB'))
    out[0].save(f'{outd}/{nm}.webp', save_all=True, append_images=out[1:], duration=int(1000 / X.FPS), loop=0, quality=80)
    out[max(1, int(len(frs) * 0.35))].save(f'{outd}/{nm}.jpg', quality=86)
    for key in ('air', 'ground', 'back'):
        fr = [f[key] for f in frs if f.get(key) is not None]
        if fr:
            cols = 4; rows = math.ceil(len(fr) / cols); c = 192
            sh = I.new('RGBA', (cols * c, rows * c))
            for j, im in enumerate(fr): sh.paste(im.resize((c, c), I.LANCZOS), ((j % cols) * c, (j // cols) * c))
            sh.save(f'{outd}/sheet_{nm}_{key}.png')
    return nm

if __name__ == '__main__':
    os.makedirs(OUTD, exist_ok=True)
    ids = sys.argv[1:] or list(TUONG)
    jobs = [(h, i) for h in ids for i in range(4)]
    with Pool(4) as p:
        for nm in p.imap_unordered(lam, jobs): print('ok', nm, flush=True)
