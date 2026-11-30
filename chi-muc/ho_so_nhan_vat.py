# -*- coding: utf-8 -*-
"""Hồ sơ nhân vật thống nhất: gom từ chi-muc.json + hero_data.gd (game) + cấu hình đợt 2 + prompt concept.
Chạy trong kho-chi-muc trên Mac:  python3 ho_so_nhan_vat.py  -> ho-so-nhan-vat.json
Nguồn thắng theo thứ tự: hero_data.gd (hệ, vai, kỹ năng) > cấu hình nhân vật > chỉ mục."""
import json, os, re
GOC = os.path.abspath("..")  # ~/Downloads/ClaudeCode
cm = json.load(open("chi-muc.json", encoding="utf-8"))
kho = {k["id"]: k for k in cm["kho"]}
giong = {m["id"]: m for m in kho["gi"]["muc"]}

# --- game: hero_data.gd ---
hd = {}
p = os.path.join(GOC, "tram-trung-godot/scripts/hero_data.gd")
if os.path.exists(p):
    s = open(p, encoding="utf-8").read()
    khoi = re.split(r'\n\t"([a-z_]+)": \{\n', s.split("const HEROES", 1)[1])
    for i in range(1, len(khoi), 2):
        k, b = khoi[i], khoi[i + 1]
        g = lambda pat: (re.search(pat, b) or [None, None])[1]
        hd[k.replace("_", "-")] = dict(
            ten=g(r'"ten": "([^"]+)", "he"'), he=g(r'"he": "([^"]+)"'), vai=g(r'"vai": "([^"]+)"'),
            don_co_ban=g(r'"basic": \{"kind": "([^"]+)"'),
            noi_tai=dict(ten=g(r'"passive": \{"id": "[^"]+", "ten": "([^"]+)"'), mo_ta=g(r'"passive": \{[^}]*"mo_ta": "([^"]+)"')),
            ky_nang=re.findall(r'\{"ten": "([^"]+)", "cd"', b))

def doc(rel):
    p = os.path.join(GOC, rel)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None

out = []
for m in kho["nv"]["muc"]:
    if m["id"].startswith("nv-kit"): continue
    t = m["id"].split("-", 2)[2] if m["id"].count("-") >= 2 else m["id"]
    for pre in ("anh-hung-", "dot-2-", "dan-dat-", "dac-biet-", "than-thu-", "phu-", "quai-"):
        if m["id"].startswith("nv-" + pre): t = m["id"][len("nv-" + pre):]
    h = dict(id=m["id"], ten=m["ten"], loai=m.get("loai"), trang_thai=m["trang_thai"], he=m.get("he"))
    g = hd.get(t)
    if g:
        h.update(he=g["he"], vai=g["vai"], don_co_ban=g["don_co_ban"], noi_tai=g["noi_tai"], ky_nang=g["ky_nang"])
        h["nguon_game"] = "mac:tram-trung-godot/scripts/hero_data.gd"
    ch = doc(f"xuong-nhan-vat/cau-hinh/dot-2/{t}.json") or doc(f"xuong-nhan-vat/cau-hinh/{t}.json")
    if ch:
        c = json.loads(ch)
        ngoai = {k: c[k] for k in ("gioi", "dang", "ti_le", "mat", "toc", "trang_phuc", "phu_kien", "dao_cu", "hoa_van", "mau", "nhan_dien", "luu_y") if k in c}
        if ngoai: h["ngoai_hinh"] = ngoai
        for k in ("vai", "he"):
            if c.get(k) and not h.get(k): h[k] = c[k]
    pr = doc(f"xuong-nhan-vat/concept/dau-vao-tripo/dan/{t}.txt")
    if pr: h["prompt_concept"] = pr.strip().split("\n")[0]
    gi = giong.get(m.get("giong") or "")
    h["giong"] = dict(id=gi["id"], giong_cit=gi["giong_cit"], toc_do=gi["toc_do"], trang_thai=gi["trang_thai"]) if gi else "chưa chọn"
    tep = m.get("tep", {})
    h["chuan_hinh"] = tep.get("concept_chuan_mau")
    h["model_chuan"] = tep.get("ban_sua_mau_chon") or tep.get("ban_sua_mau") or tep.get("tripo_goc") or tep.get("game_ready") or tep.get("kit_glb")
    h["model_game_hien_tai"] = tep.get("rig_dang_chay_game") or tep.get("ban_game") or tep.get("game_ready")
    h["chan_dung"] = tep.get("chan_dung_game")
    if m.get("luat"): h["luat"] = m["luat"]
    h["con_thieu"] = list(m.get("thieu", [])) + ["Tính cách, quan hệ, câu cửa miệng: chưa có"]
    out.append(h)

json.dump(dict(ten="Hồ sơ nhân vật Đất Cổ Tích", cap_nhat=cm.get("cap_nhat"), so_nhan_vat=len(out),
               ghi_chu="Sinh tự động; muốn sửa thì sửa nguồn (hero_data.gd, cau-hinh, chi-muc) rồi chạy lại.", nhan_vat=out),
          open("ho-so-nhan-vat.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "hồ sơ;", sum(1 for h in out if h.get("ky_nang")), "có kỹ năng game;", sum(1 for h in out if h.get("ngoai_hinh")), "có ngoại hình chi tiết")
