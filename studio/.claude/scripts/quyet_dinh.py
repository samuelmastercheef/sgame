#!/usr/bin/env python3
"""Sổ quyết định của Đất Cổ Tích Studio (thiet-ke/quyet-dinh/so.jsonl, mỗi dòng một phiếu).

  quyet_dinh.py them <file.json>                 thêm phiếu, tự tính nhánh, in mã
  quyet_dinh.py ket-qua <mã> dung|sai|chua_ro "ghi chú"
  quyet_dinh.py tim <từ khóa>                    tìm phiếu cũ
  quyet_dinh.py thong-ke                         so độ tin cậy với kết quả thật

Cờ ("co") hợp lệ lấy từ studio.yaml, mục quyet_dinh.luon_hoi_nguoi.
"""
import json, os, re, sys, datetime

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SO = os.path.join(GOC, "thiet-ke", "quyet-dinh", "so.jsonl")


def cau_hinh():
    tu_lam, danh_dau, co, trong = 0.80, 0.50, [], False
    try:
        for d in open(os.path.join(GOC, "studio.yaml"), encoding="utf-8"):
            s = d.split("#")[0].rstrip()
            m = re.match(r"\s+tu_lam_tu:\s*([\d.]+)", s)
            if m: tu_lam = float(m.group(1))
            m = re.match(r"\s+lam_va_danh_dau_tu:\s*([\d.]+)", s)
            if m: danh_dau = float(m.group(1))
            if re.match(r"\s+luon_hoi_nguoi:", s): trong = True; continue
            if trong:
                m = re.match(r"\s+-\s*(\S+)", s)
                if m: co.append(m.group(1))
                elif s.strip(): trong = False
    except OSError:
        print("CHƯA ĐỌC ĐƯỢC studio.yaml: dùng ngưỡng mặc định 0.80 / 0.50", file=sys.stderr)
    return tu_lam, danh_dau, co


def doc():
    if not os.path.exists(SO): return []
    return [json.loads(d) for d in open(SO, encoding="utf-8") if d.strip()]


def ghi(ds):
    os.makedirs(os.path.dirname(SO), exist_ok=True)
    with open(SO, "w", encoding="utf-8") as f:
        for p in ds: f.write(json.dumps(p, ensure_ascii=False) + "\n")


def them(duong):
    p = json.load(open(duong, encoding="utf-8"))
    tu_lam, danh_dau, co_hop_le = cau_hinh()
    loi = []
    for k in ("cau_hoi", "muc_tieu", "lua_chon", "chon", "do_tin_cay", "kiem_chung"):
        if not p.get(k) and p.get(k) != 0: loi.append("thiếu " + k)
    lc = p.get("lua_chon") or []
    if len(lc) < 2: loi.append("cần ít nhất 2 lựa chọn")
    tong = sum(float(x.get("xac_suat", 0)) for x in lc)
    if lc and abs(tong - 1) > 0.02: loi.append("tổng xác suất = %.2f, phải bằng 1" % tong)
    ten = [x.get("ten") for x in lc]
    if p.get("chon") not in ten: loi.append("'chon' không nằm trong lua_chon")
    else:
        xs = next(float(x["xac_suat"]) for x in lc if x["ten"] == p["chon"])
        if abs(xs - float(p.get("do_tin_cay", -1))) > 0.02: loi.append("do_tin_cay phải bằng xác suất của lựa chọn được chọn (%.2f)" % xs)
    for c in p.get("co", []):
        if c not in co_hop_le: loi.append("cờ lạ: %s (hợp lệ: %s)" % (c, ", ".join(co_hop_le)))
    if loi:
        print("Phiếu chưa hợp lệ:\n- " + "\n- ".join(loi)); return 1
    tc = float(p["do_tin_cay"])
    if p.get("co"): nhanh, ly_do = "hoi_nguoi", "có cờ " + ", ".join(p["co"])
    elif tc >= tu_lam: nhanh, ly_do = "tu_lam", "độ tin cậy %.2f từ %.2f" % (tc, tu_lam)
    elif tc >= danh_dau: nhanh, ly_do = "lam_va_danh_dau", "độ tin cậy %.2f trong khoảng %.2f đến %.2f" % (tc, danh_dau, tu_lam)
    else: nhanh, ly_do = "hoi_nguoi", "độ tin cậy %.2f dưới %.2f" % (tc, danh_dau)
    ds = doc()
    hom_nay = datetime.date.today().strftime("%Y%m%d")
    p["ma"] = "QD-%s-%02d" % (hom_nay, 1 + sum(1 for x in ds if x.get("ma", "").startswith("QD-" + hom_nay)))
    p["luc"] = datetime.datetime.now().astimezone().isoformat(timespec="minutes")
    p["nhanh"], p["ly_do_nhanh"], p["ket_qua"] = nhanh, ly_do, None
    ds.append(p); ghi(ds)
    print("%s  nhánh: %s (%s)" % (p["ma"], nhanh, ly_do))
    return 0


def ket_qua(ma, kq, ghi_chu=""):
    if kq not in ("dung", "sai", "chua_ro"): print("kết quả phải là dung, sai hoặc chua_ro"); return 1
    ds = doc()
    for p in ds:
        if p.get("ma") == ma:
            p["ket_qua"], p["ghi_chu_ket_qua"] = kq, ghi_chu
            p["luc_ket_qua"] = datetime.datetime.now().astimezone().isoformat(timespec="minutes")
            ghi(ds); print(ma, "->", kq); return 0
    print("không thấy", ma); return 1


def tim(tu):
    tu = tu.lower(); n = 0
    for p in doc():
        if tu in json.dumps(p, ensure_ascii=False).lower():
            n += 1
            print("%s [%s, tin cậy %.2f, kết quả %s] %s -> %s" % (p["ma"], p["nhanh"], p["do_tin_cay"], p.get("ket_qua") or "chưa có", p["cau_hoi"], p["chon"]))
    if not n: print("Không có phiếu nào khớp.")
    return 0


def thong_ke():
    ds = doc()
    if not ds: print("Sổ còn trống."); return 0
    tu_lam, danh_dau, _ = cau_hinh()
    khoang = [("từ %.2f (tự làm)" % tu_lam, lambda t: t >= tu_lam),
              ("%.2f đến %.2f (làm và đánh dấu)" % (danh_dau, tu_lam), lambda t: danh_dau <= t < tu_lam),
              ("dưới %.2f (hỏi người)" % danh_dau, lambda t: t < danh_dau)]
    print("%d phiếu. Phiếu chưa có kết quả không được tính là đúng." % len(ds))
    for ten, f in khoang:
        nhom = [p for p in ds if f(float(p["do_tin_cay"]))]
        co_kq = [p for p in nhom if p.get("ket_qua") in ("dung", "sai")]
        dung = sum(1 for p in co_kq if p["ket_qua"] == "dung")
        ti_le = ("%d/%d đúng (%.0f%%)" % (dung, len(co_kq), 100 * dung / len(co_kq))) if co_kq else "CHƯA ĐÁNH GIÁ (chưa phiếu nào có kết quả)"
        print("  %-34s %2d phiếu, %s, %d chưa có kết quả" % (ten, len(nhom), ti_le, len(nhom) - len(co_kq)))
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "them": sys.exit(them(a[1]))
    if len(a) >= 3 and a[0] == "ket-qua": sys.exit(ket_qua(a[1], a[2], a[3] if len(a) > 3 else ""))
    if len(a) == 2 and a[0] == "tim": sys.exit(tim(a[1]))
    if a == ["thong-ke"]: sys.exit(thong_ke())
    print(__doc__); sys.exit(2)
