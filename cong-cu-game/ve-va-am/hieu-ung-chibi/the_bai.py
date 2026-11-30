# 19 cặp thẻ gốc (cấp 5) -> Tiến Hóa.
import sys, os
from multiprocessing import Pool
import khuon as K, tuong as T

# id: (tên gốc, tên Tiến Hóa, hệ, kind, motif, tham số gốc, hệ chìa khóa, tham số Tiến Hóa)
THE = {
 'roi': ('Roi Sắt', 'Roi Lửa Phi Mã', 'kim', 'roi', None, {}, 'hoa', {'bac': 9}),
 'tre': ('Tre Đằng Ngà', 'Tre Đằng Ngà Bão Lửa', 'moc', 'vung', K.m_tre, {}, 'hoa', {}),
 'trongtroi': ('Trống Trời', 'Trống Trời Gọi Sấm', 'kim', 'set', None, {}, 'dong', {}),
 'cungvang': ('Cung Tên Vàng', 'Cung Thần Bách Phát', 'kim', 'quat', K.m_ten, {'n': 3, 'spread': 0.5}, 'kim', {'n': 7, 'spread': 1.0}),
 'gio': ('Gió Núi Sóc', 'Bão Núi Sóc', 'moc', 'gio', None, {}, 'kim', {}),
 'no_than': ('Nỏ Thần', 'Nỏ Thần Móng Rùa', 'kim', 'quat', K.m_ten, {'n': 3, 'spread': 0.4}, 'hoa', {'n': 9, 'spread': 0.9}),
 'riu_tieu': ('Rìu Tiều Phu', 'Rìu Vàng Rìu Bạc', 'kim', 'bumerang', K.m_riu, {'n': 1}, 'kim', {'n': 3}),
 'qua_dua': ('Quả Dưa Đỏ', 'Dưa Hấu Đảo Hoang', 'tho', 'nem', K.m_dua, {}, 'moc', {}),
 'lenh_mua': ('Lệnh Mưa', 'Mưa Nguồn Tản Viên', 'thuy', 'mua_set', K.m_giot, {'bac': 2}, 'tho', {}),
 'bep_lua': ('Bếp Lửa Hồng', 'Bếp Lửa Không Tắt', 'hoa', 'vung', K.m_lua, {}, 'moc', {}),
 'chim_se': ('Đàn Chim Sẻ', 'Đàn Chim Lạc', 'moc', 'loat', K.m_chim, {'n': 4}, 'kim', {'n': 10}),
 'dan_than': ('Đàn Thần', 'Khúc Đàn Gốc Đa', 'kim', 'so_hai', K.m_not_nhac, {'bac': 1}, 'moc', {}),
 'dot_tre': ('Đốt Tre', 'Cây Tre Trăm Đốt', 'moc', 'duong_thang', K.m_tre, {}, 'moc', {}),
 'vong_loa': ('Vòng Loa Thành', 'Thành Ốc Cổ Loa', 'tho', 'thanh_luy', K.m_thanh, {'n': 8}, 'kim', {'n': 12, 'spiral': True}),
 'ct_chong': ('Bẫy Chông Tre', 'Trận Cọc Bạch Đằng', 'moc', 'thanh_luy', K.m_chong, {'n': 8}, 'thuy', {'n': 14}),
 'ct_trong': ('Trống Đồng Đình Làng', 'Trống Đồng Hội Làng', 'kim', 'no_quanh', K.m_trong, {}, 'thuy', {}),
 'dq_tho_san': ('Thợ Săn Nỏ', 'Đội Nỏ Cao Lỗ', 'kim', 'quat', K.m_ten, {'n': 2, 'spread': 0.3}, 'thuy', {'n': 6, 'spread': 0.7}),
 'dq_pho_ren': ('Phó Rèn Làng Gióng', 'Phường Rèn Làng Gióng', 'hoa', 'gay', K.m_bua, {}, 'hoa', {}),
 'dq_trau': ('Trâu Mộng Húc', 'Trâu Vàng Hồ Tây', 'tho', 'duong_thang', K.m_trau, {'roll': True}, 'kim', {'roll': True}),
}

def lam(job):
    cid, evo = job
    ten, ten_th, el, kind, motif, prm, key, prm_th = THE[cid]
    p = dict(prm); bac = p.pop('bac', 1)
    if not evo:
        fx = K.KHUON[kind](el, motif, bac=bac, **p)
        return T.xuat(f'{cid}_goc', fx, kind if kind in T.BO else 'vung', outd='out_the')
    p2 = dict(prm); p2.update(prm_th); bac2 = p2.pop('bac', 2)
    el2 = 'hoa' if cid == 'roi' else el
    fx = K.tien_hoa_wrap(K.KHUON[kind](el2, motif, bac=bac2, **p2), key)
    return T.xuat(f'{cid}_th', fx, kind if kind in T.BO else 'vung', lon=True, scale=1.12, outd='out_the')

T.BO.update({'roi': (1.0, 380, 380, (0, -60), 0, 'hero'), 'set': (0.8, 300, 360, (0, -110), 0, 'diem'), 'gio': (1.0, 400, 380, (0, -40), 0, 'hero')})
if __name__ == '__main__':
    os.makedirs('out_the', exist_ok=True)
    ids = sys.argv[1:] or list(THE)
    jobs = [(c, e) for c in ids for e in (0, 1)]
    with Pool(4) as p:
        for nm in p.imap_unordered(lam, jobs): print('ok', nm, flush=True)
