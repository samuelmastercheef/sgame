# Module Steam (steam/)

Toàn bộ phần Steam của Trăm Trứng nằm trong thư mục này. Code game không gọi Steam ở đâu khác.

| File | Việc |
|---|---|
| `steam_tich_hop.gd` | Autoload **SteamTichHop**: khởi tạo, callback, thành tựu, chỉ số, Rich Presence, overlay |
| `cau_hinh_steam.gd` | Chỉ dữ liệu: App ID, 14 thành tựu, 5 chỉ số, token trạng thái, DLC |
| `rich_presence.vdf` | Chuỗi trạng thái Việt + Anh, tải lên Steamworks > Rich Presence |
| `steamcmd/app_build.vdf` | Mô tả bản build cho SteamPipe (3 depot: Windows, macOS, Linux) |
| `steamcmd/xuat_va_tai_len.sh` | Xuất 3 bản từ Godot rồi tải lên bằng steamcmd |

## Chỗ duy nhất chạm vào code game
1. `project.godot` > `[autoload]`: thêm `SteamTichHop="*res://steam/steam_tich_hop.gd"` (sau `Luu`).
2. `scripts/luu_tru.gd`: thêm `signal da_luu` và `da_luu.emit()` cuối hàm `save()`.
   (Không có dòng 2 thì module tự kiểm tra bản lưu 5 giây một lần, vẫn chạy.)

## Bật / tắt
Module chỉ bật khi đủ 3 điều kiện, thiếu một là im lặng, game chạy như cũ:
1. Bản xuất có **feature tag `steam`** (Export > preset > Features > Custom: `steam`). Chạy thử trong máy: thêm `-- --steam`.
2. Project Settings `tram_trung/steam/bat` = true (mặc định). Đặt false để tắt hẳn mọi bản.
3. Có thư viện **GodotSteam GDExtension** (bản 4.14 trở lên, mới nhất 4.21) trong `addons/godotsteam/` và Steam đang chạy.

Tắt tạm khi chạy: `-- --khong-steam`. Xóa thành tựu của tài khoản mình để thử lại: `-- --steam --steam-xoa-thanh-tuu`.

## Bản mobile / web
- Preset Android, iOS, Web: **không** thêm tag `steam`, và đặt Resources > Exclude filter: `addons/godotsteam/*`.
- Kết quả: thư viện Steam không nằm trong gói, module tự tắt.

## Lưu đám mây (Steam Auto-Cloud, không cần code)
Steamworks > Application > Steam Cloud: Byte quota 10 MB, số file 10, rồi thêm Root Paths:

| Hệ | Root | Thư mục con | Mẫu |
|---|---|---|---|
| Windows | WinAppDataRoaming | `TramTrungPhieuLuu` | `*.json`, `*.cfg` |
| macOS | MacAppSupport | `TramTrungPhieuLuu` | như trên |
| Linux | LinuxXdgDataHome | `TramTrungPhieuLuu` | như trên |

Đã bật Use Custom User Dir = `TramTrungPhieuLuu` (29/11/2026): bản lưu nằm ở `~/Library/Application Support/TramTrungPhieuLuu` (Mac),
`%APPDATA%\TramTrungPhieuLuu` (Windows), `~/.local/share/TramTrungPhieuLuu` (Linux). Bản lưu cũ trên máy dev đã chép sang; bản gốc vẫn ở `Godot/app_userdata/Trăm Trứng Phiêu Lưu`.

## Đổi sang App ID thật
- `cau_hinh_steam.gd`: `APP_ID`.
- `steamcmd/app_build.vdf`: AppID và 3 Depot ID.
- Khai đúng 14 tên thành tựu (cột `id`) và 5 chỉ số (kiểu INT) trong Steamworks > Stats & Achievements, rồi bấm Publish.

## Đã thử
Godot 4.5 headless, 3 trường hợp: không tag (tự tắt), có tag nhưng thiếu thư viện (tự tắt), Steam giả
(khởi tạo, mở 3 thành tựu từ bản lưu, gửi 5 chỉ số, Rich Presence, overlay tự dừng rồi chạy lại trận).
Chưa thử với Steam thật: cần GodotSteam + tài khoản Steamworks.

## Biểu tượng thành tựu
`thanh-tuu/<ID>.png` (đã mở) và `<ID>_khoa.png` (chưa mở), 256x256, 14 x 2 = 28 file, tải lên Steamworks > Stats & Achievements.
Vẽ lại: `python3 cong-cu/ve_thanh_tuu.py steam/thanh-tuu` (cần Pillow; thêm thành tựu thì thêm 1 dòng BANG trong script).

## Preset xuất
`export_presets.cfg` ở gốc dự án đã có 3 preset "Steam Windows", "Steam macOS", "Steam Linux" đúng tên script `steamcmd/xuat_va_tai_len.sh` dùng, tag `steam,ngang` (ngang = bố cục PC 16:9).

## Xuất bản thử (29/11/2026)
- Export templates Godot 4.7.2 đã cài ở `~/Library/Application Support/Godot/export_templates/4.7.2.stable/` (bản chính thức, đã khớp SHA-512).
- Xuất: `Godot --headless --path . --export-release "Steam macOS" "$PWD/steam/steamcmd/ban-xuat/macos/TramTrung.zip"` (tương tự "Steam Windows" → `windows/TramTrung.exe`, "Steam Linux" → `linux/TramTrung.x86_64`). Mỗi bản ~400–450 MB, dữ liệu gói luôn trong file chạy.
- Bản Mac đã mở và chơi thử được (sảnh, trận, lên cấp, tạm dừng, thắng). Windows / Linux chưa chạy trên máy thật.
- Biểu tượng: `assets/bieu-tuong/` (icon-1024.png cho Mac + project, icon.ico cho Windows, icon-184/256 cho Steam), vẽ lại bằng `python3 cong-cu/ve_bieu_tuong.py`. Godot 4.7 tự gắn icon vào .exe, không cần rcedit (đã kiểm: ảnh 256 trong exe trùng khớp).
- Còn thiếu trước khi phát cho người khác: ký số (Mac chỉ ký tạm ad-hoc nên máy khác phải chuột phải > Mở; muốn hết cảnh báo cần Apple Developer ID + notarize; Windows chưa ký nên SmartScreen cảnh báo), GodotSteam (chưa có App ID). Thư mục lưu riêng TramTrungPhieuLuu đã bật.
