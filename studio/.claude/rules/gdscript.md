---
paths:
  - "game/**/*.gd"
---
# Quy tắc GDScript

- Khai kiểu tĩnh cho biến, tham số và giá trị trả về ở code mới (`var mau: int = 0`, `func f(x: float) -> void`).
- Chỉ số cân bằng (máu, sát thương, hồi chiêu, giá, thời gian màn) nằm trong các file dữ liệu
  (`game_data.gd`, `hero_data.gd`, `chuong_data.gd`), không viết số trần trong logic.
- Chữ người chơi đọc được không viết cứng. Đi qua autoload `NgonNgu` và các file `ngon_ngu/*.csv`.
  Sau khi thêm chữ: `python3 cong-cu/kiem_tra_ngon_ngu.py` phải ra 0 lỗi.
- Mọi phép tính theo thời gian nhân với `delta`.
- Lời gọi Steam chỉ nằm trong `steam/` và sau thẻ tính năng `steam`; bản mobile không được phụ thuộc.
- Thêm cờ dòng lệnh mới cho bot hay chụp ảnh thì ghi vào `game/tram-trung/README.md`.
- File trên 1.000 dòng (`main.gd`, `sanh.gd`, `ban_do.gd`): ghi tên mình vào bảng "Ai đang sửa gì" trong
  `TRANG-THAI.md` trước khi sửa, để hai luồng không đè nhau.
- Sửa xong: `bash .claude/scripts/kiem_tra.sh`. Chỉ sửa dữ liệu thì dùng `--nhanh`.
