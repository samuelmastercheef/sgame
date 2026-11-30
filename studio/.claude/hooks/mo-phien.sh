#!/bin/bash
# Hook SessionStart: nạp trạng thái dự án vào đầu phiên. Phải xong trong vài giây, không đọc stdin.
GOC="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}"
cd "$GOC" 2>/dev/null || exit 0
echo "=== Đất Cổ Tích Studio ==="
B=$(git rev-parse --abbrev-ref HEAD 2>/dev/null); [ -n "$B" ] && echo "Nhánh: $B"
git log --oneline -5 2>/dev/null | sed 's/^/  /'
if [ -f TRANG-THAI.md ]; then echo "--- TRANG-THAI.md ---"; head -40 TRANG-THAI.md
  N=$(wc -l < TRANG-THAI.md); [ "$N" -gt 40 ] && echo "(TRANG-THAI.md dài $N dòng: rút xuống dưới 25 dòng)"
else echo "Chưa có TRANG-THAI.md"; fi
if [ -f san-xuat/bang-chung/moi-nhat.json ] && command -v python3 >/dev/null 2>&1; then
  python3 -c 'import json;d=json.load(open("san-xuat/bang-chung/moi-nhat.json",encoding="utf-8"));print("Lần kiểm gần nhất:",d["luc"],d["tong"],"commit",d.get("commit") or "?")' 2>/dev/null
fi
exit 0
