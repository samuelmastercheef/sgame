---
name: phat-hanh
description: Chuẩn bị một bản phát hành Trăm Trứng (kiểm, cổng, số phiên bản, ghi chú cập nhật) tới sát bước đẩy rồi dừng chờ người dùng. Dùng khi chuẩn bị bản dựng cho Steam hoặc cửa hàng ứng dụng.
---
# /phat-hanh

Giao cho vai `phat-hanh`. Chi tiết Steam (SteamPipe, thành tựu, checklist Steamworks) theo skill tài khoản `tram-trung-steam`.

1. Cây làm việc sạch, đang ở commit sẽ phát hành.
2. `/kiem-tra` đầy đủ: có KHÔNG ĐẠT thì dừng.
3. `/cong` cho mốc gần nhất: nêu rõ tiêu chí nào còn CHƯA ĐÁNH GIÁ.
4. `/soat-nhat-quan`: không còn mục mức "chặn".
5. Số phiên bản khớp giữa `export_presets.cfg` và `steam/steamcmd/app_build.vdf`.
6. Ghi chú cập nhật cho người chơi, tiếng Việt, từ `git log` kể từ tag trước.
7. **Dừng.** In lệnh đẩy và hỏi người dùng. Không chạy `steamcmd`, không tạo tag phát hành, không tải lên cửa hàng khi chưa có lời đồng ý của người dùng cho đúng bản đó.
8. Sau khi người dùng đẩy: ghi phiên bản và ngày vào `TRANG-THAI.md`.
