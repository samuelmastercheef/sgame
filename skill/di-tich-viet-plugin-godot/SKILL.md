---
name: "di-tich-viet-plugin-godot"
description: "Phát triển plugin Godot Di Tích Việt: bản đồ mặt trống đồng, kiểu công trình mới trong ban_do_di_tich.gd, tích hợp vào Trăm Trứng và chạy thử Godot 4.7.2 trên cloud. Dùng khi sửa plugin hoặc đưa nó vào game."
---

# Plugin Godot Di Tích Việt

Mã: `di-tich-viet/addons/di_tich_viet/`. Game: Mac `~/Downloads/ClaudeCode/tram-trung-godot/` (Godot 4.7.2, renderer Compatibility). Game do phiên Claude Code khác làm: KHÔNG sửa thẳng thư mục game; làm trên bản sao, giao bản vá + `TICH-HOP-TRAM-TRUNG.md`.

## Kiến trúc
| Tệp | Việc |
|---|---|
| di_tich_viet.gd | autoload DiTichViet: nạp gói (res://di-tich/, user://di-tich/, *.zip/*.pck), móc sảnh và trận qua SceneTree.node_added (giống ChoiThem), vao_man(id), áp `tran`, tiến độ Luu.d["di_tich"] |
| nut_sanh_di_tich.gd | nút DI TÍCH ▸: dọc (16, 226) trái; ngang (28, 212) dưới nút Chơi Thêm |
| ban_do_trong_dong.gd | Control trong CanvasLayer: phải tự đặt size = viewport (anchors không có tác dụng). Nền trong_mat.webp, vành theo thoi-ky.json, góc = 70% thứ hạng vĩ độ + 30% vĩ độ thật trên cung 290° từ đỉnh, bảng thông tin dưới (dọc) hoặc phải (ngang) |
| ban_do_di_tich.gd | extends res://scripts/ban_do.gd; `_dt_kieu` khớp kieu mới, kieu lạ chuyển cho `_kieu` cũ |

Hai chỗ chạm vào game: autoload `DiTichViet` sau ChoiThem; `main.gd` đọc `Luu.run["ban_do_tep"]` và dùng ban_do_di_tich.gd khi JSON có `di_tich` (`tich-hop/main.gd.patch`). Trận chạy mode `di_tich` (không cộng sao chương).

## Thêm một kieu công trình
1. Thêm nhánh trong `_dt_kieu` (kích thước từ `kich` [X, Z, cao], vị trí `tam`, xoay). Công trình nền nhân `_kc` (ti_le_cong_trinh).
2. Dựng bằng `_box`, `_cyl`, `_ball`, `_mai` (mái cong đầu đao), vật liệu từ `M[...]`; vật liệu kit Huế ở `_mau_di_tich` (thanh, da_op, da_chan, san_da, son, vang_thep, ngoi_vang, ngoi_xanh, hao). Màu theo kit phong hoá, cho phép đè bằng `mau` trong JSON.
3. Gom nhiều mảnh vào một Node3D bằng `_holder` rồi trả `_holder = null`; luôn gọi `_ob_b`/`_ob_c` cho phần chặn đường.
4. Mặt nước, sân phải nằm trên y ≈ 0.02–0.06 (nền cỏ ở y ≈ 0), không đặt âm.
5. Ghi kieu mới vào `schema/ban-do.schema.json` và đầu tệp.

## Chạy thử trên cloud
1. Tải Godot: `https://github.com/godotengine/godot/releases/download/4.7.2-stable/Godot_v4.7.2-stable_linux.x86_64.zip` vào scratchpad.
2. Lấy bản sao game nhẹ: trên Mac `tar czf` thư mục game, bỏ `sao-luu*`, `*.zip`, `assets/heroes`, `assets/trang-phuc`, `.godot` (~60 MB), đặt ở `ClaudeCode/_tam-di-tich/`, stage về cloud. Thiếu model tướng gây lỗi `player.gd:70` – bỏ qua, không phải lỗi plugin.
3. `bash cong-cu/cai_vao_game.sh <bản sao>`, áp `tich-hop/main.gd.patch`, thêm autoload, rồi `Godot --headless --path . --import`.
4. Chụp (cần xvfb): `xvfb-run -a -s '-screen 0 1280x1400x24' Godot --path . --rendering-driver opengl3 --resolution 720x1280 -- --chup-di-tich=<tiền tố>` (dọc) và `--resolution 1440x1080` (ngang); màn: `res://addons/di_tich_viet/test/chup_di_tich.tscn -- --di-tich=<id> --ra=<thư mục>`; luồng thật: `-- --di-tich=<id> --tu-choi --khong-mo-canh` với `--quit-after 900`, tìm `[di_tich] ... dung xong` và `[DiTichViet] vào màn` trong log, không có SCRIPT ERROR từ addons.
5. Xem ảnh trước khi báo xong.

## Giao cho phiên game
Chép kho sang Mac, rồi đưa người dùng `TICH-HOP-TRAM-TRUNG.md` để dán cho phiên game: chạy `cai_vao_game.sh`, áp patch, thêm autoload, thêm chuỗi dịch vào `ngon_ngu`. Nếu main.gd đổi tên biến chapter, boss_kind, diff, boss_time, time_goal thì sửa `_vao_tran`.