---
name: quyet-dinh
description: Viết phiếu quyết định có cấu trúc (mục tiêu, quy tắc, các lựa chọn, độ tin cậy, tự làm hay hỏi người, cách kiểm chứng) và ghi vào sổ. Dùng khi một việc có từ hai hướng đi khả thi và ảnh hưởng tới lối chơi, luật thế giới, phạm vi, cấu trúc dữ liệu, tiền hoặc không đảo ngược được.
---
# /quyet-dinh: phiếu quyết định

Tách "nên làm gì" khỏi "làm": quyết định được viết ra, có số, có ngưỡng, có nhật ký, rồi mới thực thi.
Không viết phiếu cho việc thường ngày (sửa lỗi rõ ràng, đổi tên biến). Một phiếu dài 10 đến 20 dòng.

## Các bước
1. **Nêu trạng thái.** Câu hỏi (một câu), mục tiêu, ngữ cảnh ngắn, các quy tắc đang áp (từ `CLAUDE.md`,
   `.claude/rules/`, kho chỉ mục), và lịch sử: `python3 .claude/scripts/quyet_dinh.py tim <từ khóa>` xem đã từng quyết chưa.
2. **Liệt kê 2 đến 4 lựa chọn khả thi.** Lựa chọn vi phạm quy tắc cứng thì loại ngay và ghi lý do.
   Mỗi lựa chọn còn lại nhận một xác suất là hướng đúng; tổng bằng 1.
3. **Chọn và ghi độ tin cậy** (0 đến 1) là xác suất của lựa chọn được chọn. Nêu điều gì sẽ làm đổi ý.
4. **Xét nhánh** theo `studio.yaml`, mục `quyet_dinh`:
   - Thuộc danh sách `luon_hoi_nguoi` (không đảo ngược được, tiêu tiền hay credit, đổi phạm vi v1.0,
     đổi luật thế giới, đẩy bản ra ngoài): **hỏi người**, bất kể độ tin cậy.
   - Độ tin cậy từ 0,80: **tự làm**.
   - Từ 0,50 đến dưới 0,80: **làm và đánh dấu**, nêu rõ trong báo cáo để người dùng dễ đảo lại.
   - Dưới 0,50: **hỏi người**, đưa các lựa chọn kèm khuyến nghị.
5. **Ghi cách kiểm chứng** bằng thứ đo được: bước nào của `/kiem-tra`, ngưỡng nào của skill
   `dat-co-tich-danh-gia-ket-qua` (ΔE màu, số tam giác, IoU bóng dáng), hay số nào trong game (tỉ lệ thắng của bot, fps).
6. **Ghi sổ:** `python3 .claude/scripts/quyet_dinh.py them <file.json>` (mẫu: `thiet-ke/quyet-dinh/MAU.json`).
7. **Thực thi** theo nhánh. Xong thì ghi kết quả:
   `python3 .claude/scripts/quyet_dinh.py ket-qua <mã> dung|sai|chua_ro "ghi chú"`.

## Trung thực về con số
Độ tin cậy là ước lượng của chính model, chưa được hiệu chỉnh. Vì vậy:
- Ngưỡng không thay cho danh sách `luon_hoi_nguoi`.
- `python3 .claude/scripts/quyet_dinh.py thong-ke` so độ tin cậy đã ghi với kết quả thật theo từng khoảng.
  Nếu khoảng "từ 0,80" đúng dưới 80% thì nâng ngưỡng `tu_lam_tu` trong `studio.yaml` (đây là đổi quy trình: hỏi người dùng).
- Phiếu chưa có kết quả thì không được tính là đúng.
