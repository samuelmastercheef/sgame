---
name: buoc-tiep
description: Nói đúng một việc nên làm tiếp trong dự án Trăm Trứng, dựa trên trạng thái, lần kiểm gần nhất, mốc và sổ quyết định. Dùng đầu phiên hoặc khi không rõ làm gì tiếp.
---
# /buoc-tiep

Việc đọc và tóm tắt: giao cho vai `thu-ky` (model rẻ) nếu được.

1. Chạy `bash .claude/scripts/buoc_tiep.sh`. Script chỉ in dữ kiện.
2. Chọn ĐÚNG MỘT việc theo thứ tự ưu tiên:
   1. Lần kiểm gần nhất có KHÔNG ĐẠT, hoặc được chấm trên commit khác với commit hiện tại.
   2. Có thay đổi chưa commit.
   3. Có phiếu quyết định đang chờ người dùng.
   4. Cổng gần nhất còn tiêu chí KHÔNG ĐẠT, rồi tới tiêu chí CHƯA ĐÁNH GIÁ.
   5. Việc mới theo `TRANG-THAI.md`.
3. Trả lời: việc đó là gì, vì sao (hai câu), lệnh để bắt đầu. Kèm số ngày còn lại tới mốc gần nhất.
4. Dữ kiện nào ghi "không đọc được" thì nói rõ, không coi là ổn.
