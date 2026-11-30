---
name: tinh-nang
description: Làm trọn một tính năng hoặc một sửa đổi của Trăm Trứng trong một lần ngồi (ghi tên, viết, kiểm, nhìn ảnh, commit, cập nhật trạng thái). Dùng khi người dùng giao một tính năng, một lỗi hoặc một thay đổi nội dung của game.
---
# /tinh-nang

Một lần một tính năng. Xong hẳn rồi mới sang cái khác.

1. **Hiểu việc.** Nhắc lại tính năng trong một câu và nêu "xong nghĩa là gì" bằng thứ nhìn thấy được trong game. Yêu cầu đọc được theo hai cách thì chọn cách dễ xảy ra nhất và nói rõ đã chọn cách nào.
2. **Xét phạm vi.** Ngoài phạm vi v1.0 (12 tướng, 3 chương, 50 thẻ gốc, 3 mini game) thì dừng, hỏi người dùng.
3. **Quyết định.** Có từ hai cách làm đáng kể thì viết phiếu (`/quyet-dinh`). Nhánh `hoi_nguoi` thì dừng ở đây.
4. **Ghi tên.** Sẽ sửa file trên 1.000 dòng thì ghi vào bảng "Ai đang sửa gì" trong `TRANG-THAI.md`.
5. **Làm.** Code và cảnh: vai `ky-su-godot`. Con số cân bằng: vai `can-bang`. Quy tắc trong `.claude/rules/` tự nạp theo file.
6. **Kiểm.** `/kiem-tra` trên màn liên quan, rồi MỞ ẢNH RA NHÌN. Việc kiểm giao cho vai `kiem-thu` (model rẻ).
   Nội dung mới (chữ, công trình, nhân vật): thêm `/soat-nhat-quan`.
7. **Commit.** Một commit cho tính năng, câu đầu nói người chơi thấy gì khác. Không commit khi `/kiem-tra` có KHÔNG ĐẠT.
8. **Đóng.** Ghi kết quả phiếu quyết định nếu đã biết, xóa tên khỏi bảng, ghi đè `TRANG-THAI.md`.
9. **Báo cáo.** Đã làm gì; kết quả kiểm theo ba nhóm; điều gì chưa kiểm; phiếu nào ở nhánh "làm và đánh dấu".

Gặp vấn đề quy trình và tìm ra cách xử lý: cập nhật luôn vào skill hoặc quy tắc liên quan.
