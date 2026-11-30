#!/usr/bin/env python3
"""Tổng hợp lỗi trình bày từ các file <ảnh>.json do scripts/kiem_bo_cuc.gd ghi.

Cách dùng:  python3 cong-cu/kiem_bo_cuc.py <thư mục chụp> [--chi-tiet]
In bảng: mỗi cấu hình màn hình (thư mục con) x mỗi màn x số lỗi theo loại.
Thoát mã 1 nếu còn lỗi (để dùng như một bài kiểm tra).
"""
import json, os, sys, collections

goc = sys.argv[1]
chi_tiet = "--chi-tiet" in sys.argv
tong = 0
bang = collections.OrderedDict()
for dp, _, fs in sorted(os.walk(goc)):
    for f in sorted(fs):
        if not f.endswith(".json"):
            continue
        d = json.load(open(os.path.join(dp, f)))
        cau_hinh = os.path.relpath(dp, goc)
        loi = d["loi"]
        tong += len(loi)
        dem = collections.Counter(x["loai"] for x in loi)
        bang.setdefault(cau_hinh, []).append((f[:-5], d["khung"], dem, loi))
for ch, ds in bang.items():
    print(f"\n== {ch}")
    for ten, khung, dem, loi in ds:
        s = ", ".join(f"{k} {v}" for k, v in sorted(dem.items())) or "sạch"
        print(f"  {ten:28s} khung {int(khung[0])}x{int(khung[1])}  {s}")
        if chi_tiet:
            for x in loi:
                print(f"      - {x['loai']:11s} {x['nut']}  [{x['chi_tiet']}]  vùng {x['vung']}  {x['duong'][-70:]}")
print(f"\nTỔNG: {tong} lỗi")
sys.exit(1 if tong else 0)
