#!/usr/bin/env python3
"""Trích chữ hiển thị (tiếng Việt) từ code .gd của Trăm Trứng.

Dùng khi thêm nội dung mới: chạy để thấy chữ nào chưa có trong ngon_ngu/*.csv,
hoặc  python3 cong-cu/trich_chuoi.py --them  để tự thêm dòng mới (cột dịch để trống)
vào đúng file theo nhóm (tuong, the_bai, cot_truyen, mini_game, thanh_tuu, giao_dien).
"""
import csv, os, re, sys

VN = re.compile(r'[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴĐ]')
STR = re.compile(r'"((?:[^"\\\n]|\\.)*)"')
BO_QUA_FILE = {'autoplay.gd', 'steam_tich_hop.gd', 'ngon_ngu.gd', 'kiem_bo_cuc.gd', 'man_hinh.gd'}
BO_QUA_THU_MUC = ('.godot', 'sao-luu', 'cong-cu', 'test', 'addons')
NHOM = {'hero_data.gd': 'tuong', 'game_data.gd': 'the_bai', 'chuong_data.gd': 'cot_truyen',
        'cau_hinh_steam.gd': 'thanh_tuu'}


def _code(line):
    inq = esc = False
    for i, c in enumerate(line):
        if esc:
            esc = False
            continue
        if c == '\\':
            esc = True
            continue
        if c == '"':
            inq = not inq
        elif c == '#' and not inq:
            return line[:i]
    return line


def _unesc(t):
    return t.replace('\\n', '\n').replace('\\"', '"').replace('\\t', '\t').replace('\\\\', '\\')


def nhom_cua(f):
    return NHOM.get(f, 'mini_game' if f.startswith('mini_') else 'giao_dien')


def trich(goc):
    out = {}
    for root, dirs, fs in os.walk(goc):
        if any(x in root for x in BO_QUA_THU_MUC):
            continue
        for f in sorted(fs):
            if not f.endswith('.gd') or f in BO_QUA_FILE:
                continue
            p = os.path.join(root, f)
            for i, line in enumerate(open(p, encoding='utf-8'), 1):
                code = _code(line)
                if re.search(r'print|push_warning|push_error|_tat\(', code):
                    continue
                for m in STR.finditer(code):
                    t = m.group(1)
                    if t.startswith(('res://', 'user://', '#')) or not re.search(r'[A-Za-zÀ-ỹ]', t):
                        continue
                    if re.fullmatch(r'[A-Z0-9_]+', t):
                        continue
                    if VN.search(t) or (' ' in t and re.search(r'[A-Z]', t)) or re.search(r'\b[A-Z]{3,}', t):
                        out.setdefault(_unesc(t), []).append(f'{f}:{i}')
    return out


if __name__ == '__main__':
    goc = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    td = os.path.join(goc, 'ngon_ngu')
    co = {}
    for f in os.listdir(td):
        if f.endswith('.csv'):
            hdr = None
            for r in csv.reader(open(os.path.join(td, f), encoding='utf-8')):
                if hdr is None:
                    hdr = r
                    continue
                co[r[0].replace('\\n', '\n')] = f
    moi = {k: v for k, v in trich(goc).items() if k not in co}
    for k, v in moi.items():
        print(f'{v[0]}: {k!r}')
    print(f'{len(moi)} chữ mới.')
    if '--them' in sys.argv and moi:
        for k, v in moi.items():
            f = os.path.join(td, nhom_cua(v[0].split(':')[0]) + '.csv')
            hdr = next(csv.reader(open(f, encoding='utf-8')))
            row = [''] * len(hdr)
            row[0] = k.replace('\n', '\\n')
            if '_nguon' in hdr:
                row[hdr.index('_nguon')] = ', '.join(v[:3])
            with open(f, 'a', newline='', encoding='utf-8') as fh:
                csv.writer(fh, lineterminator='\n').writerow(row)
        print('Đã thêm vào ngon_ngu/. Mở file CSV và điền cột dịch.')
