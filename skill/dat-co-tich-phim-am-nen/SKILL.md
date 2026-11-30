---
name: "dat-co-tich-phim-am-nen"
description: "Âm thanh nền (ambience) cho phim và game Đất Cổ Tích theo nơi chốn, giờ, thời tiết: đầm đêm, làng trưa, rừng, mưa, hang yêu, dưới nước. Dùng khi dựng lớp âm môi trường cho cảnh."
---

# Âm thanh nền Đất Cổ Tích

Âm nền là lớp môi trường luôn chạy dưới cảnh: dế, ếch, gió, nước vỗ, chợ xa, mưa. Nó cho người xem biết đang ở đâu, giờ nào, mà không giành chú ý. Luật chung xem `dat-co-tich-quy-tac-chung`; khung quy trình xem `dat-co-tich-dung-phim-3d`.

## 1. Nguyên tắc
- Rất nhỏ. Đêm yên: nhỏ hơn tiếng động chính 25–30 dB. Khi có lời: hạ thêm khoảng 45% (ducking).
- Thưa, có khoảng lặng. Dế từng chuỗi ngắn rồi nghỉ, không kêu liên tục.
- Đúng với hình: cảnh có lửa thì có lách tách; có gió thì cây lay, sậy lay và tiếng gió dùng cùng một giá trị gió.
- Không có tiếng hiện đại (xe, máy, chuông điện thoại) trong các cõi cổ tích.

## 2. Bộ nền theo nơi chốn
Khớp với preset ánh sáng của `dat-co-tich-phim-boi-canh`.

| Preset | Lớp nền |
|---|---|
| dem_trang / dem_khong_trang | dế thưa, ếch xa lọc trầm, nước vỗ mạn, gió nhẹ |
| binh_minh | chim sớm thưa, gà gáy xa, sương (gần như im) |
| trua | ve, gió ruộng, gà vịt xa, tiếng làng rì rầm |
| chieu | chim về tổ, mõ xa, gió dịu |
| suong_mu | gần im, nước nhỏ giọt, chim lẻ |
| mua | mưa nền theo mật độ + mưa rơi trên mái tranh, lá, nước |
| duoi_nuoc | ù trầm, bọt khí nhỏ, âm bị lọc cao |
| hang yêu / cõi Ba Tinh | gió hú trầm, nước nhỏ giọt vang, không tiếng chim |
| chợ, hội làng | đám đông rì rầm không rõ chữ, trống hội xa |

## 3. Cách tạo
- Tổng hợp trong `tron_am2.py` (dế, ếch, gió, nước vỗ, mưa) hoặc lấy bản ghi thật CC0/CC BY từ Wikimedia Commons, Freesound; ghi nguồn vào `am/nguon.json`.
- Mỗi nền là vòng lặp dài ít nhất 60 giây, nối không thấy chỗ nối (cross-fade). Trộn 2–3 lớp lệch nhau để không lặp đều.
- Đám đông: không để nghe rõ chữ (tránh chữ lạ, tiếng nước ngoài).

## 4. Chuyển cảnh
- Đổi nơi chốn thì đổi nền bằng cross-fade 0,5–1,5 giây; có thể cho nền cảnh sau vào sớm vài khung (J-cut).
- Cùng cảnh, cùng nơi: giữ nguyên nền qua các shot.

## 5. Game
- Mỗi chương / màn có một nền vòng lặp nhỏ dưới nhạc trận; tắt dần khi vào trận trùm.

## 6. Học thêm (mỗi lần dùng)
- Khi nền nghe giả hoặc rối, tìm trên internet: kỹ thuật thiết kế ambience, bản ghi hiện trường làng quê Việt Nam (nguồn mở), cách làm vòng lặp không lộ.
- Thử trên 1 cảnh, cho người dùng nghe trước/sau. Tốt hơn thì đề xuất cập nhật skill này (propose_skills, kind=improvement), ghi link nguồn.

## Bài học
- 27/11 phim ch.22 v1: nền đêm quá to bị chê. Hạ nền, để nhạc đệm nhẹ và tiếng chèo dẫn.