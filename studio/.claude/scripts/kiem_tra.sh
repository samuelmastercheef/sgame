#!/bin/bash
# Kiểm tra game: nhập tài nguyên, biên dịch script, dữ liệu, bot chơi một màn có chụp ảnh.
# Dùng:  bash .claude/scripts/kiem_tra.sh [--nhanh] [--man=1-1]
# Ra:    san-xuat/bang-chung/<ngày-giờ>/ket-qua.json  và  san-xuat/bang-chung/moi-nhat.json
# Mỗi bước có một trong ba kết quả: DAT, KHONG_DAT, CHUA_DANH_GIA (kèm lý do).
# Bước không chạy được KHÔNG BAO GIỜ được ghi là DAT.
# Thoát: 0 = không có KHONG_DAT; 1 = có KHONG_DAT; 2 = không có gì chạy được.
GOC="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$GOC" || exit 2
cfg() { awk -v k="$1" '$1==k":"{gsub(/^[^:]*:[ ]*/,"");gsub(/[ ]*#.*$/,"");gsub(/"/,"");print;exit}' studio.yaml; }
GAME="$(cfg thu_muc)"; MAN="$(cfg man_bot)"; TOC="$(cfg toc_bot)"; HET="$(cfg het_sau_giay)"
ANH_MIN="$(cfg anh_toi_thieu)"; FPS_MIN="$(cfg fps_toi_thieu)"
NHANH=0
for a in "$@"; do case "$a" in --nhanh) NHANH=1;; --man=*) MAN="${a#--man=}";; -h|--help) sed -n 2,7p "$0"; exit 0;; esac; done

# Tìm Godot: biến GODOT, lệnh godot, rồi bản kèm trên Mac.
if [ -z "$GODOT" ]; then
  if command -v godot >/dev/null 2>&1; then GODOT=godot
  elif [ -x "$GOC/../cong-cu/Godot.app/Contents/MacOS/Godot" ]; then GODOT="$GOC/../cong-cu/Godot.app/Contents/MacOS/Godot"
  elif [ -x "$GOC/$GAME/../cong-cu/Godot.app/Contents/MacOS/Godot" ]; then GODOT="$GOC/$GAME/../cong-cu/Godot.app/Contents/MacOS/Godot"
  fi
fi
# Giới hạn thời gian: timeout (Linux), gtimeout (Homebrew), rồi perl (có sẵn trên macOS). Không có cả ba thì chạy không giới hạn và nói rõ.
TG() { local s="$1"; shift
  if command -v timeout >/dev/null 2>&1; then timeout "$s" "$@"
  elif command -v gtimeout >/dev/null 2>&1; then gtimeout "$s" "$@"
  elif command -v perl >/dev/null 2>&1; then perl -e 'alarm shift; exec @ARGV or exit 127' "$s" "$@"
  else echo "(không có timeout, gtimeout hay perl: chạy không giới hạn thời gian)" >&2; "$@"; fi; }

RA="$GOC/san-xuat/bang-chung/$(date +%Y-%m-%d-%H%M)"; mkdir -p "$RA"
KQ="$RA/buoc.tsv"; : > "$KQ"
ghi() { printf '%s\t%s\t%s\n' "$1" "$2" "$3" >> "$KQ"; printf '  %-14s %-14s %s\n' "$1" "$2" "$3"; }
echo "Kiểm tra $GAME (màn $MAN) -> ${RA#$GOC/}"

# 1. Dữ liệu: JSON hợp lệ, file ngôn ngữ
if command -v python3 >/dev/null 2>&1; then
  HONG=$(find "$GAME/ban-do" "$GAME/assets" -name '*.json' 2>/dev/null | while read -r f; do python3 -c 'import json,sys;json.load(open(sys.argv[1],encoding="utf-8"))' "$f" 2>/dev/null || echo "$f"; done)
  if [ -z "$HONG" ]; then ghi du_lieu_json DAT "mọi file JSON đọc được"; else ghi du_lieu_json KHONG_DAT "hỏng: $(echo $HONG | tr '\n' ' ')"; fi
  if [ -f "$GAME/cong-cu/kiem_tra_ngon_ngu.py" ]; then
    (cd "$GAME" && python3 cong-cu/kiem_tra_ngon_ngu.py > "$RA/log-ngon-ngu.txt" 2>&1); MA=$?
    TOM="$(tail -1 "$RA/log-ngon-ngu.txt")"
    if [ $MA -eq 0 ]; then ghi ngon_ngu DAT "$TOM"; else ghi ngon_ngu KHONG_DAT "$TOM"; fi
  else ghi ngon_ngu CHUA_DANH_GIA "không thấy cong-cu/kiem_tra_ngon_ngu.py"; fi
else
  ghi du_lieu_json CHUA_DANH_GIA "máy không có python3"; ghi ngon_ngu CHUA_DANH_GIA "máy không có python3"
fi

if [ -z "$GODOT" ]; then
  for b in nhap bien_dich bot_choi anh fps; do ghi $b CHUA_DANH_GIA "không tìm thấy Godot (đặt biến GODOT)"; done
else
  # 2. Nhập tài nguyên
  TG 600 "$GODOT" --headless --path "$GAME" --import > "$RA/log-nhap.txt" 2>&1; MA=$?
  LOI=$(grep -c "^SCRIPT ERROR" "$RA/log-nhap.txt")
  if [ $MA -eq 0 ] && [ "$LOI" = 0 ]; then ghi nhap DAT "nhập xong"; else ghi nhap KHONG_DAT "mã thoát $MA, $LOI lỗi script"; fi
  # 3. Biên dịch mọi script bằng cách nạp thật (không dùng --check-only: nó báo sai khi có autoload)
  if [ -f "$GAME/test/kiem_script.tscn" ]; then
    TG 180 "$GODOT" --headless --path "$GAME" res://test/kiem_script.tscn > "$RA/log-bien-dich.txt" 2>&1; MA=$?
    TOM="$(grep -E '\[kiem_script\] [0-9]+ file' "$RA/log-bien-dich.txt" | tail -1)"
    if [ -z "$TOM" ]; then ghi bien_dich CHUA_DANH_GIA "cảnh kiểm không in kết quả (mã thoát $MA)"
    elif [ $MA -eq 0 ]; then ghi bien_dich DAT "$TOM"; else ghi bien_dich KHONG_DAT "$TOM"; fi
  else ghi bien_dich CHUA_DANH_GIA "không thấy test/kiem_script.tscn"; fi
  # 4. Bot chơi một màn, chụp ảnh
  if [ $NHANH -eq 1 ]; then
    for b in bot_choi anh fps; do ghi $b CHUA_DANH_GIA "chạy với --nhanh"; done
  else
    CHAY=("$GODOT"); MAN_HINH=1
    if [ "$(uname)" = Linux ] && [ -z "$DISPLAY" ]; then
      if command -v xvfb-run >/dev/null 2>&1; then CHAY=(xvfb-run -a -s "-screen 0 1280x1400x24" "$GODOT"); else MAN_HINH=0; fi
    fi
    if [ $MAN_HINH -eq 0 ]; then
      for b in bot_choi anh fps; do ghi $b CHUA_DANH_GIA "không có màn hình và không có xvfb-run"; done
    else
      TG 240 "${CHAY[@]}" --path "$GAME" --resolution 720x1280 -- --doc --giu-co --khong-luu --ngon-ngu=vi \
        --tu-choi --man="$MAN" --toc="$TOC" --moc=30 --chup-tam-dung=20 --thang-o=45 --het="$HET" --bat-tu \
        --chup="$RA/tran" > "$RA/log-tran.txt" 2>&1; MA=$?
      LOI=$(grep -c "^SCRIPT ERROR" "$RA/log-tran.txt")
      if [ $MA -eq 0 ] && [ "$LOI" = 0 ]; then ghi bot_choi DAT "màn $MAN chạy hết, 0 lỗi script"
      else ghi bot_choi KHONG_DAT "mã thoát $MA, $LOI lỗi script: $(grep -m1 -A1 '^SCRIPT ERROR' "$RA/log-tran.txt" | tr '\n' ' ' | cut -c1-160)"; fi
      SO_ANH=$(ls "$RA"/tran-*.png 2>/dev/null | wc -l | tr -d ' ')
      if [ "$SO_ANH" -ge "$ANH_MIN" ]; then ghi anh DAT "$SO_ANH ảnh (cần $ANH_MIN). Ảnh có đúng không thì phải MỞ RA NHÌN"
      else ghi anh KHONG_DAT "$SO_ANH ảnh, cần $ANH_MIN"; fi
      FPS=$(grep -oE '^\[tai\] .*fps=[0-9]+' "$RA/log-tran.txt" | tail -1 | grep -oE 'fps=[0-9]+' | cut -d= -f2)
      if grep -qi "llvmpipe\|softpipe\|swiftshader" "$RA/log-tran.txt"; then ghi fps CHUA_DANH_GIA "máy dựng hình bằng CPU (fps=${FPS:-?} không có nghĩa); chấm trên máy có GPU"
      elif [ -z "$FPS" ]; then ghi fps CHUA_DANH_GIA "nhật ký không có dòng [tai]"
      elif [ "$FPS" -ge "$FPS_MIN" ]; then ghi fps DAT "fps=$FPS (cần $FPS_MIN)"; else ghi fps KHONG_DAT "fps=$FPS, cần $FPS_MIN"; fi
    fi
  fi
fi

# Tổng hợp
python3 - "$KQ" "$RA" "$GOC" "$MAN" <<'PY' 2>/dev/null || cp "$KQ" "$GOC/san-xuat/bang-chung/moi-nhat.tsv"
import json,sys,subprocess,datetime,os
kq,ra,goc,man=sys.argv[1:5]
buoc=[dict(zip(("buoc","ket_qua","ghi_chu"),l.rstrip("\n").split("\t"))) for l in open(kq,encoding="utf-8")]
def git(*a):
    try: return subprocess.check_output(["git","-C",goc,*a],stderr=subprocess.DEVNULL).decode().strip()
    except Exception: return ""
kqs=[b["ket_qua"] for b in buoc]
tong="KHONG_DAT" if "KHONG_DAT" in kqs else ("CHUA_DANH_GIA" if "CHUA_DANH_GIA" in kqs else "DAT")
d={"luc":datetime.datetime.now().astimezone().isoformat(timespec="minutes"),"commit":git("rev-parse","--short","HEAD"),
   "nhanh":git("rev-parse","--abbrev-ref","HEAD"),"man":man,"tong":tong,"buoc":buoc,"thu_muc":os.path.relpath(ra,goc)}
for p in (os.path.join(ra,"ket-qua.json"),os.path.join(goc,"san-xuat/bang-chung/moi-nhat.json")):
    json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
PY
SO_KD=$(grep -c "	KHONG_DAT	" "$KQ"); SO_CDG=$(grep -c "	CHUA_DANH_GIA	" "$KQ"); SO_DAT=$(grep -c "	DAT	" "$KQ")
rm -f "$KQ"
echo "Tổng: $SO_DAT đạt, $SO_KD không đạt, $SO_CDG chưa đánh giá."
[ "$SO_KD" -gt 0 ] && exit 1
[ "$SO_DAT" -eq 0 ] && exit 2
exit 0
