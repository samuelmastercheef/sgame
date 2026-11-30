#!/bin/bash
# Soát phần máy đếm được về nhất quán nội dung. In dữ kiện kèm file:dòng; người hoặc vai soat-van-hoa phán quyết.
# Dùng: bash .claude/scripts/soat_nhat_quan.sh
GOC="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"; cd "$GOC" || exit 2
G="$(awk '$1=="thu_muc:"{print $2;exit}' studio.yaml)"
muc() { echo; echo "== $1"; }
dem() { N=$(printf '%s' "$1" | grep -c .); echo "$1" | head -${2:-15}; echo "-> $N dòng"; }

muc "1. Từ ngoại lai trong chữ người chơi đọc (ngon_ngu/, dữ liệu)"
dem "$(grep -rniwE "ninja|samurai|kung ?fu|dojo|sensei|yokai|xianxia|foo dog|chinese (lion|new year)|dragon king" "$G/ngon_ngu" "$G/scripts" --include=*.csv --include=*.gd 2>/dev/null)"

muc "2. Tên riêng mất dấu trong cột tiếng nước ngoài (ngon_ngu/*.csv)"
dem "$(grep -rnwE "Giong|Au Co|Thach Sanh|Son Tinh|An Duong Vuong|Lang Lieu|Mai An Tiem|Chu Dong Tu|Van Lang|Co Loa|Lac Long Quan" "$G/ngon_ngu" --include=*.csv 2>/dev/null)"

muc "3. Vũ khí của Gióng và An Dương Vương (luật: tre đằng ngà là chính, Roi Sắt là phụ; nỏ liên châu)"
grep -nE '"(giong|an_duong_vuong)": *\{' -A 3 "$G/scripts/hero_data.gd" | grep -E '"start"|"(giong|an_duong_vuong)"' 
grep -rniE "nỏ thần|no_than" "$G/scripts/game_data.gd" "$G/ngon_ngu" 2>/dev/null | head -5
echo "(ĐÃ QUYẾT 30/11/2026, giữ nguyên, không báo lại: Gióng mở đầu bằng thẻ Roi Sắt; thẻ tên \"Nỏ Thần\". Chỉ báo nếu giá trị khác đi.)"

muc "4. Chữ tiếng Việt viết cứng trong code, chưa có trong ngon_ngu/"
if command -v python3 >/dev/null 2>&1; then (cd "$G" && python3 cong-cu/kiem_tra_ngon_ngu.py 2>&1 | grep -c "chữ mới chưa có" | sed 's/$/ chữ (chi tiết: python3 cong-cu\/kiem_tra_ngon_ngu.py)/'); else echo "CHƯA ĐÁNH GIÁ: không có python3"; fi

muc "5. Bản đồ: màn có file dữ liệu"
ls "$G/ban-do"/*.json 2>/dev/null | sed 's|.*/||' | tr '\n' ' '; echo
echo "(30 màn theo thiết kế; các màn không có file dùng sân chung)"

muc "6. Không tự kiểm được ở đây (CHƯA ĐÁNH GIÁ, cần vai soat-van-hoa hoặc người)"
echo "- Màu, giọng, trang phục so với kho chỉ mục (kho nằm ngoài repo)"
echo "- Kiến trúc có đúng nét Lý, Trần không (phải nhìn mô hình và ảnh tham chiếu)"
echo "- Bản đồ Việt Nam đủ Hoàng Sa, Trường Sa, Phú Quốc (phải nhìn ảnh)"
