#!/bin/bash
# Chạy ma trận màn hình: mỗi cấu hình chụp sảnh (9 cảnh), một trận (lên cấp, tạm dừng, thắng),
# 3 mini game, kèm file lỗi trình bày .json (scripts/kiem_bo_cuc.gd). Không ghi đè bản lưu.
# Cách dùng: cong-cu/chay_ma_tran.sh <thư mục ra> [tên cấu hình ...]
# Rồi: python3 cong-cu/kiem_bo_cuc.py <thư mục ra> --chi-tiet
cd "$(dirname "$0")/.."
GODOT="${GODOT:-../cong-cu/Godot.app/Contents/MacOS/Godot}"
RA="${1:?thư mục ra}"; shift
# tên | cửa sổ (cùng tỉ lệ với máy thật, vừa màn hình Mac) | cờ chế độ | chiều cao thật | mật độ | cảm ứng
CAU_HINH="
dt-9x16|720x1280|--doc|1920|2.625|--cham
dt-20x9|600x1333|--doc|2400|2.75|--cham
dt-nho-se|720x1280|--doc|1334|2|--cham
mtb-3x4|900x1200|--doc|2048|2|--cham
pc-720p|1280x720|--ngang|720|1|
pc-1080p|1920x1080|--ngang|1080|1|
pc-mac-1610|1440x900|--ngang|1800|2|
deck-1610|1280x800|--ngang|800|1|
pc-21x9|2560x1080|--ngang|1080|1|
pc-4x3|1024x768|--ngang|768|1|
"
CHON="$*"
# Chặn sớm: script nào lỗi biên dịch thì dừng (lỗi này làm cả trận không chạy, ảnh trận thiếu mà bảng lỗi vẫn trông "ít").
if ! timeout 120 "$GODOT" --headless --path . res://test/kiem_script.tscn 2>&1 | grep -E "kiem_script\]|SCRIPT ERROR"; then :; fi
timeout 120 "$GODOT" --headless --path . res://test/kiem_script.tscn > /dev/null 2>&1 || { echo "DỪNG: có script lỗi biên dịch"; exit 2; }
echo "$CAU_HINH" | while IFS='|' read -r TEN WIN CHE CAO MD CHAM; do
  [ -z "$TEN" ] && continue
  if [ -n "$CHON" ] && [[ " $CHON " != *" $TEN "* ]]; then continue; fi
  D="$RA/$TEN"; mkdir -p "$D"
  CHUNG="$CHE --giu-co --kiem-bo-cuc --khong-luu --cao-that=$CAO --mat-do=$MD $CHAM"
  echo "== $TEN ($WIN)"
  timeout 150 "$GODOT" --path . --resolution "$WIN" -- $CHUNG --chup-sanh="$D/sanh" > "$D/log-sanh.txt" 2>&1
  timeout 150 "$GODOT" --path . --resolution "$WIN" -- $CHUNG --tu-choi --man=2-4 --toc=4 --moc=30 \
      --chup-tam-dung=20 --thang-o=45 --het=80 --bat-tu --chup="$D/tran" > "$D/log-tran.txt" 2>&1
  for M in nhat_thoc trong_hoi ruong_dua; do
    timeout 120 "$GODOT" --path . --resolution "$WIN" -- $CHUNG --mini=$M --chup-mini="$D/mini-$M" > "$D/log-$M.txt" 2>&1
  done
  grep -h "SCRIPT ERROR" "$D"/log-*.txt | sort -u | head -5
done
