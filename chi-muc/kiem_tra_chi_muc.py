# -*- coding: utf-8 -*-
"""Kiểm tra chỉ mục: mọi đường dẫn mac:/cit: có tồn tại không, ghi dung lượng + ngày sửa.
Chạy trên Mac:  python3 kiem_tra_chi_muc.py  (trong thư mục kho-chi-muc)
Kết quả: chi-muc-kiem-tra.json + in danh sách đường dẫn hỏng."""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser("~")
GOC = {"mac": os.path.join(HOME, "Downloads/ClaudeCode"), "cit": os.path.join(HOME, "CitVoiceStudio")}
# trong VM Cowork thư mục nằm ở ~/mnt/<tên>
for k, ten in (("mac", "ClaudeCode"), ("cit", "CitVoiceStudio")):
    alt = os.path.join(HOME, "mnt", ten)
    if not os.path.exists(GOC[k]) and os.path.exists(alt): GOC[k] = alt
PF = "/mnt/project-files"
d = json.load(open(os.path.join(HERE, "chi-muc.json")))
hong, ok, bo_qua = [], 0, 0
for kho in d["kho"]:
    for m in kho["muc"]:
        m["kiem_tra"] = {}
        for vai, p in m.get("tep", {}).items():
            if not isinstance(p, str) or ":" not in p or p.startswith("http"): continue
            g, rel = p.split(":", 1)
            if g == "pf":
                base = PF
                if not os.path.exists(base): bo_qua += 1; continue
            elif g in GOC: base = GOC[g]
            else: continue
            full = os.path.join(base, rel)
            if os.path.exists(full):
                ok += 1
                if os.path.isdir(full):
                    n = sum(len(f) for _, _, f in os.walk(full)); m["kiem_tra"][vai] = {"so_file": n}
                else:
                    s = os.stat(full); m["kiem_tra"][vai] = {"mb": round(s.st_size / 1e6, 2), "sua": time.strftime("%Y-%m-%d", time.localtime(s.st_mtime))}
            else:
                hong.append(f"{m['id']}.{vai}: {p}"); m["kiem_tra"][vai] = "KHONG-THAY"
d["ket_qua_kiem_tra"] = {"luc": time.strftime("%Y-%m-%d %H:%M"), "ok": ok, "hong": len(hong), "bo_qua_pf": bo_qua, "ds_hong": hong}
json.dump(d, open(os.path.join(HERE, "chi-muc-kiem-tra.json"), "w"), ensure_ascii=False, indent=1)
print(f"OK {ok} | hỏng {len(hong)} | bỏ qua pf {bo_qua}")
for h in hong: print("  HỎNG", h)
