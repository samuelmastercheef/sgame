#!/bin/bash
# In các dữ kiện để chọn việc làm tiếp. Chỉ đưa dữ kiện; không phán quyết.
# Dùng: bash .claude/scripts/buoc_tiep.sh
GOC="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"; cd "$GOC" || exit 2
echo "== Git"
echo "Nhánh: $(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo 'không đọc được')"
echo "Thay đổi chưa commit: $(git status --short 2>/dev/null | wc -l | tr -d ' ') file"
echo "Commit gần nhất: $(git log -1 --format='%h %s (%cr)' 2>/dev/null)"
echo; echo "== Lần kiểm gần nhất"
if [ -f san-xuat/bang-chung/moi-nhat.json ] && command -v python3 >/dev/null 2>&1; then
python3 - <<'PY'
import json,subprocess
d=json.load(open("san-xuat/bang-chung/moi-nhat.json",encoding="utf-8"))
try: head=subprocess.check_output(["git","rev-parse","--short","HEAD"]).decode().strip()
except Exception: head="?"
cu = "" if d.get("commit")==head else "  (KIỂM TRÊN COMMIT KHÁC: %s, hiện tại %s)" % (d.get("commit") or "?", head)
print(d["luc"], "tổng:", d["tong"], cu)
for b in d["buoc"]:
    if b["ket_qua"]!="DAT": print("  %-13s %-14s %s" % (b["buoc"], b["ket_qua"], b["ghi_chu"]))
PY
else echo "không đọc được (chưa chạy /kiem-tra hoặc không có python3)"; fi
echo; echo "== Mốc"
python3 - <<'PY' 2>/dev/null || echo "không đọc được studio.yaml"
import re,datetime
t=datetime.date.today(); trong=False
for d in open("studio.yaml",encoding="utf-8"):
    if re.match(r"^moc:",d): trong=True; continue
    if trong:
        m=re.match(r'\s+(\w+):\s*"(\d{4}-\d{2}-\d{2})"',d)
        if m: print("%-10s %s  còn %d ngày" % (m.group(1), m.group(2), (datetime.date.fromisoformat(m.group(2))-t).days))
        elif d.strip() and not d.startswith(" "): break
PY
if [ -f san-xuat/cong/moi-nhat.json ]; then python3 -c 'import json;d=json.load(open("san-xuat/cong/moi-nhat.json",encoding="utf-8"));print("Cổng",d["cong"],"chấm",d["luc"],":",d["tong"]);[print("  %-22s %-14s %s"%(b["tieu_chi"],b["ket_qua"],b["ghi_chu"])) for b in d["tieu_chi"] if b["ket_qua"]!="DAT"]' 2>/dev/null; else echo "Chưa chấm cổng nào (bash .claude/scripts/cong.sh)"; fi
echo; echo "== Phiếu quyết định chưa có kết quả"
python3 - <<'PY' 2>/dev/null || echo "không đọc được sổ"
import json,os
p="thiet-ke/quyet-dinh/so.jsonl"
ds=[json.loads(x) for x in open(p,encoding="utf-8") if x.strip()] if os.path.exists(p) else []
mo=[x for x in ds if not x.get("ket_qua")]
for x in mo: print("  %s [%s] %s" % (x["ma"], x["nhanh"], x["cau_hoi"]))
print("%d/%d phiếu chưa có kết quả; %d đang chờ người dùng" % (len(mo), len(ds), sum(1 for x in mo if x["nhanh"]=="hoi_nguoi")))
PY
echo; echo "== Ai đang sửa gì (TRANG-THAI.md)"
awk '/^## Ai đang sửa gì/{f=1;next}/^## /{f=0}f&&/^\|/' TRANG-THAI.md 2>/dev/null | tail -n +3
