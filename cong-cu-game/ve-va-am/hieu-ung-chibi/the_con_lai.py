# 19 thẻ còn lại (không nằm trong công thức Tiến Hóa).
import sys, os
from multiprocessing import Pool
import khuon as K, tuong as T

THE2 = {
 'linh_no': ('Lính Nỏ Loa Thành', 'kim', 'trieu_hoi', K.m_ten, {}),
 'o_trung': ('Ổ Trứng Tiên', 'moc', 'trieu_hoi', K.m_trung, {}),
 'boc_dieu': ('Bọc Điều', 'hoa', 'no_quanh', K.m_vai, {}),
 'doi_dat': ('Đồi Đất', 'tho', 'nem', K.m_nui, {}),
 'voi': ('Voi Chín Ngà', 'tho', 'no_quanh', K.m_da, {'bac': 2}),
 'nui_tv': ('Núi Tản Viên', 'tho', 'thanh_luy', K.m_nui, {'n': 8}),
 'cop_vo': ('Cọp Vồ', 'thuy', 'trieu_hoi', K.m_co, {}),
 'chum_nuoc': ('Chum Nước Bống', 'thuy', 'vung', K.m_bong, {}),
 'la_da': ('Lá Đa Cải Tử', 'moc', 'vung', K.m_la_da, {}),
 'khac_nhap': ('Khắc Nhập', 'moc', 'keo', K.m_tre, {}),
 'banh_chung': ('Bánh Chưng', 'hoa', 'hoi_mau', K.m_banh, {}),
 'banh_giay': ('Bánh Giầy', 'hoa', 'duong_thang', K.m_banh_day, {'roll': True}),
 'ruong_dua': ('Ruộng Dưa', 'tho', 'trieu_hoi', K.m_mam, {}),
 'non_than': ('Nón Lá Thần', 'thuy', 'bumerang', K.m_non, {'n': 1}),
 'gay_than': ('Gậy Thần', 'thuy', 'no_quanh', K.m_gon, {}),
 'dam_nhat': ('Đầm Nhất Dạ', 'thuy', 'no_quanh', K.m_sao_dem, {'bac': 2}),
 'dq_nam_muoi': ('Năm Mươi Con Theo Cha', 'thuy', 'quat', K.m_ten, {'n': 5, 'spread': 0.8}),
 'ct_noi': ('Nồi Cơm Làng', 'tho', 'hoi_mau', K.m_noi, {}),
 'ct_cay_neu': ('Cây Nêu Trừ Tà', 'kim', 'no_quanh', K.m_neu, {}),
}

def lam(cid):
    ten, el, kind, motif, prm = THE2[cid]
    p = dict(prm); bac = p.pop('bac', 1)
    return T.xuat(cid, K.KHUON[kind](el, motif, bac=bac, **p), kind, outd='out_the2')

if __name__ == '__main__':
    os.makedirs('out_the2', exist_ok=True)
    with Pool(4) as pool:
        for nm in pool.imap_unordered(lam, sys.argv[1:] or list(THE2)): print('ok', nm, flush=True)
