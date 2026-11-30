---
name: "dat-co-tich-phim-am-nhac"
description: "Âm nhạc và trộn âm cuối cho phim, Shorts, game Đất Cổ Tích: nhạc ngũ cung Việt tự tạo (đàn tranh, sáo, trống đồng), chủ đề nhân vật, nhạc theo cảm xúc cảnh, ducking, chuẩn −14 LUFS."
---

# Âm nhạc Đất Cổ Tích

Nhạc dùng âm hưởng Việt cổ, tự tạo hoặc có giấy phép rõ. Không dùng nhạc có bản quyền. Luật chung xem `dat-co-tich-quy-tac-chung`; khung quy trình xem `dat-co-tich-dung-phim-3d`.

## 1. Chất liệu
- Nhạc cụ: đàn tranh, đàn bầu, sáo trúc, trống đồng, mõ, cồng chiêng, đàn nguyệt; nền trầm mềm.
- Thang âm: ngũ cung theo vùng. Bắc: Rê Fa Sol La Đô. Nam, Trung: dùng điệu thức tương ứng khi cảnh ở vùng đó.
- Tổng hợp: đàn tranh bằng Karplus–Strong (`tron_am2.py`), trống đồng và cồng bằng nhiều mode không hài; game dùng `cong-cu/tao_am_thanh.py`.

## 2. Chủ đề (leitmotif)
Mỗi vai lớn có một câu nhạc ngắn 2–4 ô nhịp, dùng lại ở mọi phim, Shorts, game. Ghi nốt vào `am/chu-de.json`.
- Con Lạc / Út: sáo cao, nhảy quãng vui.
- Làng Cổ Tích: đàn tranh + mõ, nhịp đi bộ.
- Âu Cơ: đàn bầu chậm, ấm.
- Ngũ Yêu: quãng nghịch, trống trầm, không giai điệu vui.
- Trống Đồng Mẹ: tiếng trống đồng + cồng, trang nghiêm.
Chủ đề mới phải được người dùng nghe duyệt trước khi dùng rộng.

## 3. Nhạc theo cảnh
- Cảnh yên, đêm: rất thưa, vài nốt đàn tranh, sáo lẻ. Nốt rơi giữa các nhịp tiếng động để không đè.
- Hài ở Làng Cổ Tích: nhịp nhanh, mõ, gảy đàn tranh ngắt.
- Lễ, đền: trống đồng, cồng, chậm; không đùa.
- Đánh nhau: trống dồn, nhưng không dồn liên tục, có chỗ thở.
- Cảm xúc buồn (nỗi thiếu của yêu): đàn bầu.
- Shorts: hook nhạc trong 2 giây đầu, kết bằng chủ đề kênh.

## 4. Trộn âm cuối (áp cho cả phim)
Thứ tự to đến nhỏ: giọng → tiếng động chính → nhạc → âm nền.
- Ducking: hạ nhạc và nền khoảng 45% khi có giọng, lên xuống mềm (200–400 ms).
- Chuẩn hoá −14 LUFS, đỉnh thật −1 dBTP (loudnorm 2 lượt); chạy `video-thu-dat-co-tich/ma-nguon/normalize.py` cho mọi bản dựng mới.
- Ghép video: AAC 192k; hình theo preset bt709 ở quy-tac-chung.
- Nghe cả bài trên tai nghe và loa điện thoại trước khi giao.

## 5. Game
- Nhạc chuyển trận → trùm → thắng/thua bằng cross-fade (`am_thanh.gd`), HardLimiter ở Master.
- Vòng lặp nối liền, dài ít nhất 60–90 giây để không nhàm.

## 6. Học thêm (mỗi lần dùng)
- Khi nhạc nghe đơn điệu hoặc chưa ra chất Việt, tìm trên internet: lý thuyết ngũ cung và điệu thức Việt, cách tổng hợp nhạc cụ dân tộc, kỹ thuật viết nhạc phim hoạt hình, công cụ tạo nhạc mới (kiểm giấy phép dùng thương mại).
- Thử trên 1 đoạn, cho người dùng nghe trước/sau. Tốt hơn thì đề xuất cập nhật skill này (propose_skills, kind=improvement), ghi link nguồn.

## Bài học
- 27/11 phim ch.22: thay nền đêm to bằng đàn tranh + sáo thưa, nốt đặt giữa nhịp chèo: người dùng thấy dễ chịu hơn.