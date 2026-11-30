---
name: soat-nhat-quan
description: Soát nội dung game Trăm Trứng so với luật thế giới và kho chỉ mục Đất Cổ Tích (tên riêng, vũ khí, từ ngoại lai, chữ viết cứng, kiến trúc Lý Trần). Dùng trước khi gộp nội dung mới và trước mỗi cổng.
---
# /soat-nhat-quan

Việc soát dùng model rẻ: giao cho vai `soat-van-hoa` (chỉ đọc).

1. `bash .claude/scripts/soat_nhat_quan.sh` cho phần máy đếm được. Script in dữ kiện kèm file và dòng.
2. Phần script ghi "không tự kiểm được": tra kho chỉ mục bằng skill `dat-co-tich-chi-muc-kho` (màu, giọng, trang phục, tên), nhìn mô hình và ảnh tham chiếu (kiến trúc), nhìn ảnh bản đồ. Không tra được thì giữ CHƯA ĐÁNH GIÁ.
3. Lập danh sách phát hiện: file và dòng, điều thấy, quy tắc bị chạm kèm nguồn, mức (chặn, nên sửa, gợi ý).
4. Không tự sửa nội dung thuộc luật thế giới (tên, vũ khí, nhân vật). Đưa danh sách cho người dùng; mỗi mục cần đổi luật thì viết phiếu ở nhánh hỏi người.
5. Bản dịch soát theo skill `dat-co-tich-dich-tieng-anh`.
