#!/usr/bin/env python3
"""Kiểm tra file ngôn ngữ của Trăm Trứng (thư mục ngon_ngu/).

Chạy:  python3 cong-cu/kiem_tra_ngon_ngu.py            (từ thư mục game)
       python3 cong-cu/kiem_tra_ngon_ngu.py --ma en    (chỉ một ngôn ngữ)

Báo: chữ chưa dịch, biến %d/%s lệch, số dòng (\\n) lệch, từ cấm (Trung/Nhật hoá),
tên riêng mất dấu, chữ quá dài so với gốc, và chữ mới trong code chưa có trong file ngôn ngữ.
Thoát mã 1 nếu có lỗi nặng (biến lệch, thiếu dịch ở ngôn ngữ đang bật).
"""
import csv, os, re, sys, configparser

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THU_MUC = os.path.join(GOC, 'ngon_ngu')
BIEN = re.compile(r'%(?:%|[-+0#]*\d*(?:\.\d+)?[sdifxXc])')
TU_CAM = ['qi', 'chi energy', 'kung fu', 'ninja', 'samurai', 'dojo', 'sensei', 'yokai',
          'xianxia', 'dragon king', 'chinese new year', 'foo dog', 'chinese lion']
TEN_RIENG = ['Gióng', 'Âu Cơ', 'Thạch Sanh', 'Sơn Tinh', 'An Dương Vương', 'Cóc', 'Tấm', 'Cuội',
             'Mai An Tiêm', 'Lang Liêu', 'Anh Khoai', 'Chử Đồng Tử', 'Lạc Long Quân', 'Văn Lang',
             'Tản Viên', 'Cổ Loa', 'Ngư Tinh', 'Mộc Tinh', 'Hồ Tinh', 'Thủy Tinh', 'Mỵ Nương']
import unicodedata
def bo_dau(s):
    s = s.replace('Đ', 'D').replace('đ', 'd')
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def doc_cfg():
    txt = open(os.path.join(THU_MUC, 'ngon_ngu.cfg'), encoding='utf-8').read()
    cp = configparser.ConfigParser(comment_prefixes=(';',), inline_comment_prefixes=(';',))
    cp.read_string(txt)
    goc = cp['chung']['goc'].strip('"')
    thu_tu = re.findall(r'"([^"]+)"', cp['chung']['thu_tu'])
    bat = {m: cp[m].get('bat', 'true') == 'true' for m in thu_tu if m in cp}
    return goc, thu_tu, bat


def main():
    chi = sys.argv[sys.argv.index('--ma') + 1] if '--ma' in sys.argv else None
    goc, thu_tu, bat = doc_cfg()
    nang, nhe = [], []
    khoa_tat_ca = set()
    for f in sorted(os.listdir(THU_MUC)):
        if not f.endswith('.csv'):
            continue
        rows = list(csv.DictReader(open(os.path.join(THU_MUC, f), encoding='utf-8')))
        for i, r in enumerate(rows, 2):
            src = r.get(goc, '')
            if not src:
                continue
            khoa_tat_ca.add(src.replace('\\n', '\n'))
            for ma in thu_tu:
                if ma == goc or (chi and ma != chi):
                    continue
                dich = r.get(ma, '')
                vt = f'{f}:{i} [{ma}]'
                if not dich:
                    (nang if bat.get(ma) else nhe).append(f'{vt} chưa dịch: {src}')
                    continue
                if sorted(BIEN.findall(src)) != sorted(BIEN.findall(dich)):
                    nang.append(f'{vt} biến lệch: {src!r} -> {dich!r}')
                if src.count('\\n') != dich.count('\\n'):
                    nhe.append(f'{vt} số dòng khác: {src!r} -> {dich!r}')
                low = dich.lower()
                for w in TU_CAM:
                    if re.search(r'\b' + re.escape(w) + r'\b', low):
                        nang.append(f'{vt} từ cấm "{w}": {dich}')
                for t in TEN_RIENG:
                    if t in src and t not in dich and bo_dau(t) in dich:
                        nang.append(f'{vt} tên mất dấu "{t}": {dich}')
                if '—' in dich:
                    nhe.append(f'{vt} có gạch ngang dài: {dich}')
                if len(src) <= 24 and len(dich) > max(len(src) * 1.6, len(src) + 8):
                    nhe.append(f'{vt} dài ({len(src)}→{len(dich)} ký tự), xem lại chỗ hiển thị: {dich}')
    # chữ trong code chưa có trong file ngôn ngữ
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from trich_chuoi import trich
        for k, nguon in trich(GOC).items():
            if k not in khoa_tat_ca:
                nhe.append(f'chữ mới chưa có trong ngon_ngu/: {k!r} ({nguon[0]})')
    except ImportError:
        pass
    for x in nang:
        print('LỖI  ', x)
    for x in nhe:
        print('NHẮC ', x)
    print(f'\n{len(nang)} lỗi, {len(nhe)} nhắc.')
    sys.exit(1 if nang else 0)


if __name__ == '__main__':
    main()
