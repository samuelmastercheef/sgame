#!/usr/bin/env python3
"""Kiểm bảng chữ ngon_ngu/chu.csv: mọi khoá dùng trong code phải có trong bảng, mọi ô phải có chữ,
và biến định dạng (%d, %s) phải giống nhau giữa các ngôn ngữ. Thoát mã 1 nếu có lỗi.
Chạy từ thư mục game: python3 cong-cu/kiem_tra_ngon_ngu.py"""
import csv, glob, re, sys

hang = list(csv.DictReader(open("ngon_ngu/chu.csv", encoding="utf-8")))
cot = [c for c in hang[0].keys() if c != "keys" and not c.startswith("_")]
bang = {h["keys"]: h for h in hang}
loi = []
for k, h in bang.items():
    bien = None
    for c in cot:
        o = (h.get(c) or "").strip()
        if not o:
            loi.append(f"{k}: thiếu chữ cột {c}")
        b = sorted(re.findall(r"%[0-9.]*[dsf]", o))
        if bien is None:
            bien = b
        elif b != bien:
            loi.append(f"{k}: biến định dạng cột {c} khác cột {cot[0]}")
dung = set()
for f in glob.glob("scripts/**/*.gd", recursive=True):
    s = open(f, encoding="utf-8").read()
    dung |= set(re.findall(r'tr\("([A-Z0-9_]+)"\)', s))
    dung |= set(re.findall(r'"(THE_[A-Z0-9_]+)"', s))
for k in sorted(dung - set(bang)):
    loi.append(f"{k}: code dùng nhưng bảng không có")
for dong in loi:
    print("LỖI", dong)
print(f"{len(bang)} khoá, {len(cot)} ngôn ngữ ({', '.join(cot)}), {len(loi)} lỗi")
sys.exit(1 if loi else 0)
