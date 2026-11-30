---
name: cat-bot
description: Đề xuất cắt hoặc hoãn phạm vi để Trăm Trứng v1.0 kịp Trung thu 15/9/2027. Dùng khi một mốc có nguy cơ trễ, khi phạm vi phình ra, hoặc khi người dùng hỏi nên bỏ gì.
---
# /cat-bot

Thiết kế phạm vi dùng model mạnh (vai `dao-dien`). Lệnh này chỉ đề xuất; cắt hay không là người dùng quyết.

1. Lấy dữ kiện: `bash .claude/scripts/buoc_tiep.sh` (số ngày tới mốc, kết quả cổng), `TRANG-THAI.md`, bảng "Có gì trong bản này" của `game/tram-trung/README.md`.
2. Liệt kê mọi hạng mục còn dở của v1.0. Mỗi hạng mục: còn bao nhiêu việc (ước lượng theo tuần, nói rõ là ước lượng), người chơi mất gì nếu thiếu, có chặn hạng mục khác không.
3. Xếp ba nhóm: **giữ** (thiếu thì không phải là game này), **hoãn sang 1.x** (có thì tốt), **cắt**.
   Điểm tựa đã chốt: 12 tướng, 3 chương, 50 thẻ gốc; battle pass, bảng xếp hạng đã hoãn sang 1.x.
4. Viết một phiếu quyết định cho cả gói đề xuất, cờ `doi_pham_vi_v1`, nên luôn ở nhánh hỏi người.
5. Kèm danh sách đánh bóng ngắn (tối đa 10 mục) cho phần được giữ.
