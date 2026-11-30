---
name: "tram-trung-steam"
description: "Tích hợp và phát hành Trăm Trứng (Godot) lên Steam: module steam/ bật tắt được, thành tựu từ bản lưu, SteamPipe, checklist Steamworks."
---

# Trăm Trứng lên Steam

## Nguyên tắc
- Mọi code Steam nằm trong `tram-trung-godot/steam/`. Code game KHÔNG gọi `Steam.` ở chỗ khác.
- Autoload `SteamTichHop` (steam/steam_tich_hop.gd) chỉ bật khi đủ: feature tag `steam` (hoặc `-- --steam`) + ProjectSettings `tram_trung/steam/bat` + `Engine.has_singleton("Steam")`. Thiếu một là im lặng.
- Gọi GodotSteam qua `_goi(ten_ham, args)` (has_method + callv) để script vẫn parse khi không có thư viện và không sập khi API đổi tên.
- Dữ liệu (App ID, thành tựu, chỉ số, DLC, token Rich Presence) chỉ nằm trong steam/cau_hinh_steam.gd.
- Thành tựu và chỉ số SUY RA từ bản lưu `Luu.d` (loại so/dem/co/tuong_mo/sao_tong/du_the), nghe tín hiệu `Luu.da_luu`; không chèn lệnh vào code trận. Thêm thành tựu = thêm 1 dòng cấu hình + khai cùng id trên Steamworks.
- Lưu đám mây = Steam Auto-Cloud (khai root path trên web), không viết code RemoteStorage.
- Preset mobile/web: không tag `steam`, exclude `addons/godotsteam/*`.

## GodotSteam (4.21, SDK 1.65)
- `steamInitEx(app_id, embed_callbacks)` trả `{status, verbal}`, status 0 = OK. Bỏ tham số bool đầu từ 4.14.
- `requestCurrentStats` đã bỏ (4.12): stats tự đồng bộ lúc khởi động.
- `setAchievement` chỉ đổi bộ nhớ; phải `storeStats()` (bị giới hạn tần suất, gửi thưa ~60 s, gửi ngay khi có thành tựu).
- `run_callbacks()` mỗi khung hình; autoload để PROCESS_MODE_ALWAYS.

## Thử không cần Steam thật
- Đăng ký Steam giả trước autoload module: một autoload `_init()` gọi `Engine.register_singleton("Steam", Gia.new())`, lớp Gia có các hàm trên + `signal overlay_toggled` và ghi log. Chạy Godot headless trên cloud với 3 trường hợp: không tag, có tag thiếu thư viện, Steam giả.
- Cloud tải được Godot Linux từ github releases; trang godotsteam.com và raw GitHub của GodotSteam bị chặn: đọc tài liệu ở godotsteam.pages.dev qua agent web-fetch.

## Phát hành (người dùng tự bấm, không đăng ký thay)
- Chờ 30 ngày sau khi trả mới được phát hành; trang "Sắp ra mắt" công khai ≥ 2 tuần; duyệt trang/build 1–5 ngày; thuế W-8BEN xác minh 2–7 ngày.
- Content Survey: khai AI loại "tạo sẵn" (concept, Tripo, giọng AI, nhạc).
- Ảnh bắt buộc: header 920x430, small 462x174, main 1232x706, vertical 748x896, ≥5 ảnh chụp 1920x1080 chỉ cảnh chơi, library capsule 600x900, library header 920x430, library hero 3840x1240, library logo 1280 rộng/720 cao, app icon 184x184, shortcut icon 256x256. Capsule chỉ có chữ là tên game.
- Build: steam/steamcmd/xuat_va_tai_len.sh (xuất 3 preset Steam Windows/macOS/Linux rồi `steamcmd +run_app_build`). Set live nhánh beta, thử, rồi mới default.
- Bản PC cần bố cục ngang 16:9, tay cầm, cài đặt màn hình, tiếng Anh trước khi chụp ảnh cửa hàng.

## Tài liệu
- Checklist: (tài liệu nội bộ của dự án)
- Trước khi đổi số liệu Steam, kiểm tra lại partner.steamgames.com/doc (hay thay đổi).