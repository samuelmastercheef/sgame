# Công cụ làm game

Các script mà dự án Trăm Trứng Phiêu Lưu dùng trong lúc làm game. Giấy phép MIT (xem `LICENSE`).
Chúng được viết cho đúng một game nên có tên thẻ, tên tướng và đường dẫn riêng; hãy coi là ví dụ chạy được để sửa theo game của bạn.

| Thư mục | Nội dung |
| --- | --- |
| `ve-va-am/` | Script Python tự vẽ hoạ tiết hiệu ứng, biểu tượng, khung, nền sân, ảnh thành tựu; tự tổng hợp tiếng động và nhạc ngũ cung (`tao_am_thanh.py`, cần ffmpeg); trích chuỗi từ code ra bảng dịch và kiểm bảng dịch; xử lý nhẹ file GLB |
| `ve-va-am/hieu-ung-chibi/` | Bộ vẽ hiệu ứng kiểu hoạt hình cho chiêu, thẻ, quái |
| `godot/kiem_bo_cuc.gd` | Soát lỗi trình bày giao diện Godot khi chụp ảnh: chữ tràn, nút chồng nhau, phần tử ra ngoài màn hình |
| `godot/chay_ma_tran.sh` | Chạy game qua nhiều cỡ màn hình để chụp ma trận ảnh |
| `steam/` | Khung tích hợp Steam cho Godot (GodotSteam): bật tắt được, thành tựu suy ra từ bản lưu, bảng xếp hạng, Rich Presence, mẫu SteamPipe. Dùng App ID thử 480 của Valve |

Cần Python 3 với Pillow và numpy cho phần vẽ.
