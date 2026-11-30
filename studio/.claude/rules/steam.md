---
paths:
  - "game/**/steam/**"
  - "game/**/export_presets.cfg"
---
# Quy tắc Steam và bản xuất

- Mọi lời gọi Steam nằm trong `steam/` và chỉ chạy khi có thẻ tính năng `steam` (`OS.has_feature("steam")`). Bản mobile phải chạy được khi không có thư mục này.
- Không commit bản dựng (`steam/steamcmd/ban-xuat/` đã bị `.gitignore` chặn), tên đăng nhập, mật khẩu, mã Steam Guard hay khóa ký.
- Không chạy `steamcmd +run_app_build` hay bất kỳ lệnh tải lên nào khi người dùng chưa đồng ý cho đúng bản đó.
- Thành tựu đọc từ bản lưu; thêm thành tựu thì thêm cả ở `steam/thanh-tuu/` và file ngôn ngữ.
- Chi tiết quy trình: skill tài khoản `tram-trung-steam`.
