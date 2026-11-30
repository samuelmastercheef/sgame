# Đất Cổ Tích Studio: bộ công cụ làm game cùng Claude Code

Bộ cấu hình cho [Claude Code](https://claude.com/claude-code) mà dự án Đất Cổ Tích dùng để một người làm game Godot cùng AI:
vai, lệnh, quy tắc theo đường dẫn, hook và script kiểm tra. Viết bằng tiếng Việt. Giấy phép MIT (xem `LICENSE`).

Bản ở đây là bản đang dùng thật cho game Trăm Trứng Phiêu Lưu (Godot 4.7.2, GDScript), nên có tên tướng, tên màn và luật riêng của game đó.
Hãy coi nó là một ví dụ chạy được để sửa theo game của bạn, không phải một khung dùng chung đã gọt sẵn.

## Có gì

| Đường dẫn | Nội dung |
| --- | --- |
| `CLAUDE.md` | Luật làm việc của dự án: chơi được trước, làm rồi báo, chạy game rồi nhìn, ba kết quả |
| `studio.yaml` | Một nơi cấu hình duy nhất: thư mục game, phiên bản engine, mốc, ngưỡng kiểm, ngưỡng quyết định, model theo việc |
| `TRANG-THAI.mau.md` | Mẫu file trạng thái, dưới 25 dòng, luôn ghi đè |
| `.claude/agents/` | 7 vai: đạo diễn, kỹ sư Godot, cân bằng, kiểm thử, soát văn hóa, phát hành, thư ký |
| `.claude/skills/` | 9 lệnh: `/buoc-tiep`, `/tinh-nang`, `/kiem-tra`, `/can-bang`, `/soat-nhat-quan`, `/quyet-dinh`, `/cong`, `/cat-bot`, `/phat-hanh` |
| `.claude/rules/` | Quy tắc tự nạp theo đường dẫn: GDScript, cảnh Godot, dữ liệu, tài nguyên, Steam |
| `.claude/hooks/` | Nạp trạng thái đầu phiên; chặn commit hỏng (JSON lỗi, thư mục sao lưu tay, tệp quá lớn); chặn đẩy thẳng lên main và đẩy bản lên Steam; nhắc sau khi ghi tệp |
| `.claude/scripts/` | Script đưa dữ kiện: kiểm game bằng bot, bảng cân bằng, soát nhất quán, chấm cổng mốc, sổ phiếu quyết định |
| `thiet-ke/quyet-dinh/MAU.json` | Mẫu phiếu quyết định |

## Mấy ý chính

- **Ba kết quả.** Mỗi bước kiểm ra ĐẠT, KHÔNG ĐẠT hoặc CHƯA ĐÁNH GIÁ. Bước không chạy được thì không bao giờ được ghi là đạt.
- **Script đưa dữ kiện, người hoặc vai phán quyết.** Script không tự kết luận "ổn".
- **Chạy game rồi nhìn.** `/kiem-tra` nhập tài nguyên, biên dịch, cho bot chơi một màn, chụp ảnh, đo fps. Kiểm cú pháp không tính là chạy.
- **Phiếu quyết định.** Việc có nhiều hướng thì ghi các lựa chọn kèm xác suất. Độ tin cậy cao và đảo ngược được thì tự làm; thấp, hoặc đụng tiền, phạm vi, bước không rút lại được thì hỏi người.
- **Model theo việc.** Kiểm thử và soát dùng model rẻ; thiết kế và code khó dùng model mạnh.

## Dùng cho game của bạn

1. Chép `CLAUDE.md`, `studio.yaml`, `.claude/` và `thiet-ke/` vào gốc repo game. Chép `TRANG-THAI.mau.md` thành `TRANG-THAI.md`.
2. Sửa `studio.yaml`: thư mục game, phiên bản engine, mốc, màn cho bot chơi.
3. Sửa `CLAUDE.md`: thay mục luật thế giới bằng luật của game bạn.
4. `kiem_tra.sh` và `cong.sh` gọi game với các cờ của bot tự chơi (`--tu-choi`, `--man=`, `--toc=`, `--chup=`, `--het=`). Game của bạn cần một bot nhận các cờ tương tự, hoặc sửa hai script theo cách game bạn chạy tự động.
5. `can_bang.sh` và `soat_nhat_quan.sh` đọc dữ liệu tướng, thẻ và tên riêng của Trăm Trứng. Sửa theo cấu trúc dữ liệu của bạn.
6. Đặt biến `GODOT` nếu lệnh `godot` không có sẵn.

Script chạy được trên Linux và macOS (bash 3.2).

## Ghi công

Cấu trúc studio học từ Claude Code Game Studios của Donchitos (MIT). Cách làm phiếu quyết định học từ mô tả công khai về Jev của TypeSafe AI. Chi tiết trong `THAM-KHAO.md`.
