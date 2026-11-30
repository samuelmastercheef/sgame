# Khung mẫu Đất Cổ Tích

Một game sinh tồn nhỏ chơi được ngay, dựng hoàn toàn bằng khối, để bạn lấy làm điểm xuất phát cho game của mình trong thế giới Đất Cổ Tích hoặc bất kỳ thế giới nào. Godot 4.7, GDScript, giấy phép MIT.

![Trong trận](anh/tran.png) ![Lên cấp](anh/len-cap.png)

Tướng đội nón lá tự phóng giáo vào quái gần nhất, nhặt thóc để lên cấp, mỗi cấp chọn một trong ba thẻ. Trụ hết thời lượng của màn là thắng.

## Chạy

Mở thư mục này bằng Godot 4.7 rồi bấm chạy, hoặc:

```
godot --path . --import        # lần đầu, để Godot nạp bảng chữ
godot --path .
```

Điều khiển: WASD hoặc phím mũi tên, hoặc kéo chuột hay ngón tay ở bất kỳ đâu.

Tham số (đặt sau dấu `--`): `--man=1-2`, `--tuong=nhanh`, `--ngon-ngu=en`.

## Có gì

| Tệp | Nội dung |
| --- | --- |
| `scripts/du_lieu.gd` | Mọi con số: tướng, quái, đợt quái của từng màn, thẻ lên cấp. Sửa cân bằng ở đây |
| `scripts/main.gd` | Trận đấu: dựng sân, tướng, quái, đạn, thóc, lên cấp, tạm dừng, thắng thua. Khoảng 400 dòng |
| `scripts/bot.gd` | Bot tự chơi và chụp ảnh, để kiểm game không cần người ngồi bấm |
| `ngon_ngu/chu.csv` | Mọi chữ hiện trong game, mỗi ngôn ngữ một cột |
| `cong-cu/kiem_tra_ngon_ngu.py` | Kiểm bảng chữ: thiếu khoá, ô trống, lệch biến `%d` |
| `test/kiem_script.tscn` | Nạp thử mọi script để bắt lỗi biên dịch |

## Kiểm tự động

```
python3 cong-cu/kiem_tra_ngon_ngu.py
godot --headless --path . res://test/kiem_script.tscn
godot --path . -- --tu-choi --man=1-1 --toc=4 --moc=30 --chup-tam-dung=20 --thang-o=45 --het=80 --chup=/tmp/tran
```

Lệnh cuối cho bot chơi màn 1-1 ở tốc độ gấp bốn và lưu bốn ảnh: lúc lên cấp, lúc tạm dừng, giây 30 và bảng kết thúc. Trên máy không có màn hình, bọc bằng `xvfb-run -a`.

Bot nhận đúng các cờ mà `studio/.claude/scripts/kiem_tra.sh` gọi, nên bạn dùng được bộ công cụ Studio với khung này: đặt `thu_muc` trong `studio.yaml` trỏ tới thư mục game.

## Làm tiếp thế nào

- **Thêm quái, màn, thẻ:** thêm dòng vào `du_lieu.gd`. Thẻ mới cần hai khoá chữ trong `chu.csv`.
- **Thêm tướng:** thêm dòng vào `TUONG`. Muốn hình dáng riêng thì sửa `_dung_tuong` trong `main.gd`.
- **Thay khối bằng mô hình thật:** trong `_dung_tuong` và `_them_quai`, nạp file `.glb` của bạn thay cho các khối.
- **Thêm ngôn ngữ:** thêm cột vào `chu.csv` và thêm mã ngôn ngữ vào vòng lặp nạp bảng chữ ở đầu `main.gd`.
- **Chiêu thức, trùm, sảnh, lưu tiến độ:** khung này chưa có. Đây là phần bạn tự xây.

Luật thế giới, hồ sơ nhân vật và trang phục để tham khảo nằm ở `kinh-thu/`, `chi-muc/` và `trang-phuc/` của kho này.
