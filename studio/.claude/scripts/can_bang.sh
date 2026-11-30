#!/bin/bash
# Bảng chỉ số tướng và độ lệch so với trung vị (số đo, không phán quyết).
# Dùng: bash .claude/scripts/can_bang.sh
GOC="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"; cd "$GOC" || exit 2
GAME="$(awk '$1=="thu_muc:"{print $2;exit}' studio.yaml)"
GODOT="${GODOT:-$(command -v godot || echo "$GOC/$GAME/../cong-cu/Godot.app/Contents/MacOS/Godot")}"
[ -x "$GODOT" ] || command -v "$GODOT" >/dev/null 2>&1 || { echo "CHƯA ĐÁNH GIÁ: không tìm thấy Godot (đặt biến GODOT)"; exit 2; }
"$GODOT" --headless --path "$GAME" -s "$GOC/.claude/scripts/can_bang.gd" 2>&1 | grep -vE "^(Godot Engine|$)" | awk -F'\t' '/^#/{print;next}{printf "%-16s %-5s %5s %5s %11s %10s %9s %9s %12s %11s\n",$1,$2,$3,$4,$5,$6,$7,$8,$9,$10}'
