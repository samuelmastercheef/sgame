# Đất Cổ Tích Studio

Repo của game **Trăm Trứng Phiêu Lưu** (Godot 4.7.2, GDScript) trong vũ trụ Đất Cổ Tích.
Một người làm cùng AI. Trả lời người dùng bằng tiếng Việt.

## Đọc trước khi làm
1. `TRANG-THAI.md`: đang làm gì, bước tiếp, ai đang sửa file nào. Đọc đầu phiên, ghi đè khi xong một việc.
2. `studio.yaml`: mọi con số cấu hình (phiên bản engine, mốc, ngưỡng, model theo việc). Không chép số sang nơi khác.
3. `game/tram-trung/README.md`: nội dung game và file nào sửa cái gì.

## Cách làm
- **Chơi được trước, tài liệu sau.** Mỗi lần ngồi làm trọn một tính năng: viết, kiểm, chụp ảnh, commit.
- **Làm rồi báo.** Bước đảo ngược được thì làm và nói đã làm gì. Bước không đảo ngược được (đẩy bản lên Steam, tiêu credit Tripo, xóa hàng loạt, đổi phạm vi v1.0, đổi luật thế giới) thì hỏi người dùng trước.
- **Chạy game rồi nhìn.** Thay đổi nào người chơi thấy được chỉ xong khi `/kiem-tra` đã chạy và có ảnh. Kiểm cú pháp không tính là chạy.
- **Ba kết quả:** ĐẠT, KHÔNG ĐẠT, CHƯA ĐÁNH GIÁ. Bước kiểm không chạy được thì ghi CHƯA ĐÁNH GIÁ kèm lý do, không bao giờ ghi ĐẠT.
- **Quyết định có nhiều hướng** thì viết phiếu quyết định (`/quyet-dinh`), xem `.claude/skills/quyet-dinh/SKILL.md`.
- **Không sao lưu tay.** Không tạo thư mục `sao-luu-*`; dùng commit và nhánh.
- Tìm ra cách xử lý một vấn đề quy trình thì cập nhật vào skill hoặc quy tắc liên quan ngay trong lần làm đó.

## Lệnh
| Lệnh | Script | Làm gì |
| --- | --- | --- |
| `/buoc-tiep` | `buoc_tiep.sh` | Dữ kiện và đúng một việc nên làm tiếp |
| `/tinh-nang` | | Làm trọn một tính năng: viết, kiểm, nhìn ảnh, commit |
| `/kiem-tra` | `kiem_tra.sh [--nhanh] [--man=1-1]` | Dữ liệu, nhập, biên dịch, bot chơi một màn, ảnh, fps |
| `/can-bang` | `can_bang.sh` | Bảng chỉ số 12 tướng và độ lệch |
| `/soat-nhat-quan` | `soat_nhat_quan.sh` | Tên riêng, vũ khí, từ ngoại lai, chữ viết cứng |
| `/quyet-dinh` | `quyet_dinh.py them\|ket-qua\|tim\|thong-ke` | Phiếu quyết định và sổ |
| `/cong` | `cong.sh cong_1 [--tuong=a,b]` | Chấm một mốc |
| `/cat-bot` | | Đề xuất cắt phạm vi |
| `/phat-hanh` | | Chuẩn bị bản phát hành tới sát bước đẩy |

Script nằm trong `.claude/scripts/`, chạy từ gốc repo bằng `bash`. Script chỉ đưa dữ kiện; phán quyết là của người hoặc vai.
Godot: đặt biến `GODOT` nếu lệnh `godot` không có sẵn. Trên Mac: `../cong-cu/Godot.app/Contents/MacOS/Godot`.

## Vai (`.claude/agents/`)
`dao-dien` (luật thế giới, phạm vi; chỉ đọc), `ky-su-godot` (code), `can-bang` (chỉ số), `kiem-thu` (chạy và nhìn; chỉ đọc),
`soat-van-hoa` (chỉ đọc), `phat-hanh`, `thu-ky` (trạng thái). Giao việc kiểm và soát cho vai model rẻ.

## Luật thế giới cần nhớ khi đụng nội dung
- Người chơi 13+.
- Vũ khí chính của Gióng là tre đằng ngà (Roi Sắt là vũ khí phụ). An Dương Vương dùng nỏ liên châu.
  Trong game, người dùng đã quyết giữ nguyên (30/11/2026): Gióng mở đầu trận bằng thẻ Roi Sắt, và thẻ nỏ tên "Nỏ Thần". Không sửa, không báo lại.
- Kiến trúc và đạo cụ phải theo nguyên bản Việt, ưu tiên Lý và Trần; không dùng kiểu Trung Hoa chung chung.
- Tên riêng giữ dấu tiếng Việt trong mọi ngôn ngữ. Tên game tiếng Anh: "Trăm Trứng: The Hundred Eggs".
- Màu, giọng, trang phục, tên: nguồn chuẩn là kho chỉ mục (skill `dat-co-tich-chi-muc-kho`, bản ở `chi-muc/` của kho này), không tự đặt.
- Luật thế giới đầy đủ: `kinh-thu/the-gioi.md` ở gốc kho này.
- Cũng đã mở (01/12/2026): bộ công cụ Studio, `khung-mau/` (game mẫu dựng bằng khối, viết riêng), script trong `game/tram-trung/cong-cu/`, khung Steam, 14 skill làm game. Code lối chơi, dữ liệu cân bằng, lời thoại, mô hình, hình, âm thanh của game giữ riêng.

## Model theo việc
Kiểm thử, chụp ảnh, ma trận màn hình: Fable trước, hết thì Haiku. Thiết kế và code khó: Opus. Xem `studio.yaml`.

## Skill tài khoản liên quan (gọi sang, không chép lại)
`dat-co-tich-danh-gia-ket-qua` (ngưỡng số cho tài sản 3D), `dat-co-tich-chi-muc-kho`, `tram-trung-steam`,
`dat-co-tich-dich-tieng-anh`, `dat-co-tich-nhan-vat-3d`, `dat-co-tich-boi-canh-dao-cu`, `di-tich-viet-*`.

Nguồn tham khảo và ghi công: `THAM-KHAO.md`.
