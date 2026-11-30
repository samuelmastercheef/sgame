#!/bin/bash
# Chấm một cổng (mốc). Mỗi tiêu chí: DAT, KHONG_DAT, CHUA_DANH_GIA. Tổng: KHONG_DAT nếu có tiêu chí không đạt;
# CHUA_DANH_GIA nếu còn tiêu chí chưa đánh giá; chỉ DAT khi mọi tiêu chí đạt. Tổng không phải DAT thì không qua cổng.
# Dùng: bash .claude/scripts/cong.sh [cong_1] [--tuong=giong,au_co]   (mặc định chạy đủ 12 tướng, khoảng 1 phút mỗi tướng)
GOC="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"; cd "$GOC" || exit 2
CONG=cong_1; CHI_TUONG=""
for a in "$@"; do case "$a" in --tuong=*) CHI_TUONG="${a#--tuong=}";; cong_*) CONG="$a";; esac; done
GAME="$(awk '$1=="thu_muc:"{print $2;exit}' studio.yaml)"
doc() { awk -v c="$CONG:" -v k="$1:" '$1==c{f=1;next} f&&$1==k{gsub(/"/,"",$2);print $2;exit} f&&/^  [a-z]/{f=0}' studio.yaml; }
CAN="$(doc tuong_choi_duoc)"; MAN="$(doc man_thu)"; HET="$(doc het_sau_giay)"
HAN="$(awk -v k="$CONG:" '$1==k&&/[0-9]{4}-/{gsub(/"/,"",$2);print $2;exit}' studio.yaml)"
[ -z "$CAN" ] && { echo "Không có tiêu chí cho $CONG trong studio.yaml"; exit 2; }
GODOT="${GODOT:-$(command -v godot || echo "$GOC/$GAME/../cong-cu/Godot.app/Contents/MacOS/Godot")}"
RA="$GOC/san-xuat/cong/$CONG-$(date +%Y-%m-%d-%H%M)"; mkdir -p "$RA"; KQ="$RA/tc.tsv"; : > "$KQ"
# Giới hạn thời gian: timeout (Linux), gtimeout (Homebrew), rồi perl (có sẵn trên macOS). Không có cả ba thì chạy không giới hạn và nói rõ.
TG() { local s="$1"; shift
  if command -v timeout >/dev/null 2>&1; then timeout "$s" "$@"
  elif command -v gtimeout >/dev/null 2>&1; then gtimeout "$s" "$@"
  elif command -v perl >/dev/null 2>&1; then perl -e 'alarm shift; exec @ARGV or exit 127' "$s" "$@"
  else echo "(không có timeout, gtimeout hay perl: chạy không giới hạn thời gian)" >&2; "$@"; fi; }
ghi() { printf '%s\t%s\t%s\n' "$1" "$2" "$3" >> "$KQ"; printf '  %-22s %-14s %s\n' "$1" "$2" "$3"; }
echo "Chấm $CONG (hạn $HAN) -> ${RA#$GOC/}"

# 1. Kiểm tra chung
bash "$GOC/.claude/scripts/kiem_tra.sh" --man="$MAN" > "$RA/kiem-tra.txt" 2>&1; MA=$?
if [ $MA -eq 0 ]; then ghi kiem_tra_chung DAT "$(tail -1 "$RA/kiem-tra.txt")"
elif [ $MA -eq 1 ]; then ghi kiem_tra_chung KHONG_DAT "$(grep KHONG_DAT "$RA/kiem-tra.txt" | head -2 | tr -s ' ' | tr '\n' ';')"
else ghi kiem_tra_chung CHUA_DANH_GIA "kiem_tra.sh không chạy được bước nào"; fi

# 2. Số tướng chơi được
CHAY=("$GODOT"); DUOC=1
command -v "$GODOT" >/dev/null 2>&1 || [ -x "$GODOT" ] || DUOC=0
if [ "$(uname)" = Linux ] && [ -z "$DISPLAY" ]; then command -v xvfb-run >/dev/null 2>&1 && CHAY=(xvfb-run -a -s "-screen 0 1280x1400x24" "$GODOT") || DUOC=0; fi
if [ $DUOC -eq 0 ]; then ghi tuong_choi_duoc CHUA_DANH_GIA "không có Godot hoặc không có màn hình"
else
  DS="$(grep -A2 '^const ORDER' "$GAME/scripts/hero_data.gd" | grep -oE '"[a-z_]+"' | tr -d '"' | tr '\n' ' ')"
  [ -n "$CHI_TUONG" ] && DS="$(echo "$CHI_TUONG" | tr ',' ' ')"
  TONG=$(grep -A2 '^const ORDER' "$GAME/scripts/hero_data.gd" | grep -oE '"[a-z_]+"' | wc -l | tr -d ' ')
  OK=0; HONG=""; DA_CHAY=0
  for T in $DS; do
    DA_CHAY=$((DA_CHAY+1))
    TG 200 "${CHAY[@]}" --path "$GAME" --resolution 720x1280 -- --doc --giu-co --khong-luu --ngon-ngu=vi --tu-choi \
      --tuong="$T" --man="$MAN" --toc=4 --moc=20 --het="$HET" --bat-tu --chup="$RA/$T" > "$RA/log-$T.txt" 2>&1; MA=$?
    L=$(grep -c "^SCRIPT ERROR" "$RA/log-$T.txt"); A=$(ls "$RA/$T"-*.png 2>/dev/null | wc -l | tr -d ' ')
    if [ $MA -eq 0 ] && [ "$L" = 0 ] && [ "$A" -ge 1 ]; then OK=$((OK+1)); echo "    $T: chạy hết, $A ảnh"
    else HONG="$HONG $T(mã $MA, $L lỗi, $A ảnh)"; echo "    $T: HỎNG mã $MA, $L lỗi script, $A ảnh"; fi
  done
  if [ "$OK" -ge "$CAN" ]; then ghi tuong_choi_duoc DAT "$OK/$DA_CHAY tướng chạy hết màn $MAN (cần $CAN).${HONG:+ Hỏng:$HONG}"
  elif [ "$DA_CHAY" -lt "$TONG" ] && [ $((OK + TONG - DA_CHAY)) -ge "$CAN" ]; then ghi tuong_choi_duoc CHUA_DANH_GIA "mới chạy $DA_CHAY/$TONG tướng, $OK đạt (cần $CAN).${HONG:+ Hỏng:$HONG}"
  else ghi tuong_choi_duoc KHONG_DAT "$OK/$DA_CHAY tướng chạy hết (cần $CAN). Hỏng:$HONG"; fi
fi

# 3. Các tiêu chí máy không tự chấm được: đọc từ file xác nhận do người ghi
XN="$GOC/san-xuat/cong/$CONG-xac-nhan.txt"
for TC in "anh_da_nhin:Người hoặc vai kiem-thu đã mở ảnh từng tướng ra nhìn" "fps_tren_mac:Fps trên Mac đạt ngưỡng trong studio.yaml" "nguoi_choi_thu:Một người thật đã chơi hết màn với từng tướng"; do
  K="${TC%%:*}"; M="${TC#*:}"
  D="$(grep -E "^$K[[:space:]]*:" "$XN" 2>/dev/null | tail -1 | cut -d: -f2- | sed 's/^ *//')"
  case "$D" in dat*|DAT*) ghi "$K" DAT "theo $CONG-xac-nhan.txt: $D";; khong*|KHONG*) ghi "$K" KHONG_DAT "theo $CONG-xac-nhan.txt: $D";; *) ghi "$K" CHUA_DANH_GIA "$M (ghi vào san-xuat/cong/$CONG-xac-nhan.txt)";; esac
done

python3 - "$KQ" "$RA" "$GOC" "$CONG" "$HAN" <<'PY'
import json,sys,os,datetime,subprocess
kq,ra,goc,cong,han=sys.argv[1:6]
tc=[dict(zip(("tieu_chi","ket_qua","ghi_chu"),l.rstrip("\n").split("\t"))) for l in open(kq,encoding="utf-8")]
k=[x["ket_qua"] for x in tc]
tong="KHONG_DAT" if "KHONG_DAT" in k else ("CHUA_DANH_GIA" if "CHUA_DANH_GIA" in k else "DAT")
try: c=subprocess.check_output(["git","-C",goc,"rev-parse","--short","HEAD"]).decode().strip()
except Exception: c=""
d={"cong":cong,"han":han,"luc":datetime.datetime.now().astimezone().isoformat(timespec="minutes"),"commit":c,"tong":tong,"tieu_chi":tc,"thu_muc":os.path.relpath(ra,goc)}
for p in (os.path.join(ra,"ket-qua.json"),os.path.join(goc,"san-xuat/cong/moi-nhat.json")):
    json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("Tổng %s: %s" % (cong, {"DAT":"ĐẠT, qua cổng","KHONG_DAT":"KHÔNG ĐẠT","CHUA_DANH_GIA":"CHƯA ĐÁNH GIÁ ĐỦ, chưa qua cổng"}[tong]))
PY
rm -f "$KQ"
