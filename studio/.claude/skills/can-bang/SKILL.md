---
name: can-bang
description: Soát và chỉnh cân bằng Trăm Trứng (chỉ số tướng, thẻ, quái, đợt quái) bắt đầu từ số đo. Dùng khi thêm hoặc chỉnh tướng, thẻ, quái, hoặc khi nghi một thứ quá mạnh hay quá yếu.
---
# /can-bang

Thiết kế cân bằng dùng model mạnh (vai `can-bang`); chạy bot để đo dùng model rẻ (vai `kiem-thu`).

1. `bash .claude/scripts/can_bang.sh` in bảng 12 tướng: máu, tốc, sát thương mỗi giây của đòn thường và của chiêu, độ lệch so với trung vị.
2. Đọc bảng như danh sách chỗ đáng xem, không phải bản án. Số trong bảng tính trên một mục tiêu, bỏ qua nội tại, tầm đánh, số mục tiêu, triệu hồi, hồi máu, khống chế. Tướng lệch quá 50% thì mở `hero_data.gd` xem vì sao trước khi kết luận.
3. Mỗi đề xuất ghi: số cũ, số mới, lý do, kết quả mong đợi đo được. Mỗi lần không đổi quá 15% một chỉ số.
4. Đổi nhiều tướng hoặc nhiều thẻ cùng lúc: viết phiếu (`/quyet-dinh`).
5. Sau khi đổi: `bash .claude/scripts/kiem_tra.sh --man=<mã>` và so số quái hạ, cấp đạt được trong ảnh kết thúc với lần trước.
6. Bot chạy với `--bat-tu` nên không đo được độ khó thật. "Màn này có quá khó không" luôn là CHƯA ĐÁNH GIÁ cho tới khi có người chơi thử.
