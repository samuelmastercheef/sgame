---
paths:
  - "game/**/ngon_ngu/*.csv"
  - "game/**/ban-do/*.json"
---
# Quy tắc dữ liệu: ngôn ngữ và bản đồ

## `ngon_ngu/*.csv`
- Mỗi ngôn ngữ một cột. Thêm ngôn ngữ là thêm cột và khai trong `ngon_ngu.cfg`, không sửa code.
- Không đổi hay xóa khóa đã có; chữ cũ không dùng nữa thì để nguyên.
- Giữ nguyên biến `%d`, `%s` và số dòng `\n` giữa các ngôn ngữ.
- Tên riêng giữ dấu tiếng Việt ở mọi cột. Cách dịch theo skill `dat-co-tich-dich-tieng-anh`.
- Kiểm: `python3 cong-cu/kiem_tra_ngon_ngu.py` ra 0 lỗi.

## `ban-do/*.json`
- Tên file là mã màn (`1-3.json`). Giữ đúng các khóa mà `scripts/ban_do.gd` đọc.
- Di tích và công trình phải có nguồn tham chiếu thật (ưu tiên Lý, Trần); cách dựng theo skill `di-tich-viet-dung-di-tich`.
- Sửa xong chạy `bash .claude/scripts/kiem_tra.sh --man=<mã màn>` và mở ảnh ra nhìn.
