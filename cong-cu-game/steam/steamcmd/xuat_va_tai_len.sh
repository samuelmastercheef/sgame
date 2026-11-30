#!/bin/bash
# Xuất 3 bản Steam từ Godot rồi tải lên Steam bằng steamcmd.
# Cách dùng (trên Mac, trong thư mục tram-trung-godot/steam/steamcmd):
#   STEAM_USER=ten_dang_nhap ./xuat_va_tai_len.sh
# Lần đầu steamcmd hỏi mật khẩu + mã Steam Guard ngay trong Terminal (không ghi mật khẩu vào file).
set -e
cd "$(dirname "$0")"
GODOT="${GODOT:-../../../cong-cu/Godot.app/Contents/MacOS/Godot}"
DU_AN="../.."
mkdir -p ban-xuat/windows ban-xuat/macos ban-xuat/linux nhat-ky
touch ban-xuat/.gdignore nhat-ky/.gdignore   # để Godot không nạp các file này
"$GODOT" --headless --path "$DU_AN" --export-release "Steam Windows" "$PWD/ban-xuat/windows/TramTrung.exe"
"$GODOT" --headless --path "$DU_AN" --export-release "Steam macOS"   "$PWD/ban-xuat/macos/TramTrung.zip"
"$GODOT" --headless --path "$DU_AN" --export-release "Steam Linux"   "$PWD/ban-xuat/linux/TramTrung.x86_64"
(cd ban-xuat/macos && unzip -oq TramTrung.zip && rm -f TramTrung.zip) || true
: "${STEAM_USER:?Đặt STEAM_USER=ten_dang_nhap_steamworks}"
steamcmd +login "$STEAM_USER" +run_app_build "$PWD/app_build.vdf" +quit
echo "Xong. Vào Steamworks > SteamPipe > Builds để Set live nhánh beta, thử, rồi mới đưa lên default."
