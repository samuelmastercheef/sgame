---
name: "dat-co-tich-danh-gia-ket-qua"
description: "Tự đánh giá kết quả nhân vật và đạo cụ 3D Đất Cổ Tích (concept, Tripo, màu, bản game, Godot) theo ngưỡng số trước khi báo xong. Dùng sau mỗi bước dựng hoặc sửa."
---

# Tự đánh giá kết quả Đất Cổ Tích

Skill này chạy SAU mỗi bước của skill `dat-co-tich-nhan-vat-3d` (và `dat-co-tich-boi-canh-dao-cu`), TRƯỚC khi báo người dùng là xong. Trả lời người dùng bằng tiếng Việt.

## 0. Nguyên tắc
- Không báo "xong", "đẹp", "đạt" nếu chưa có số đo hoặc ảnh chứng minh. Mỗi mục ghi một trong ba: ĐẠT / CHƯA ĐẠT / CHƯA ĐO ĐƯỢC (nêu lý do).
- So với chuẩn, không so với bản trước. "Tốt hơn lần trước" chưa phải là đạt.
- Không nhận bản sửa nào kém hơn bản gốc ở bất kỳ chỉ số chính nào. Giữ lại mọi phiên bản và chọn bản tốt nhất theo số.
- Đo trên đúng vùng: cắt nền, sàn, bóng ra trước khi đo. Đo sai vùng đã từng cho số sai (độ đậm 31–42% thay vì 87%).
- Khi đoạn đo không tin được (lệch khung, vùng quá nhỏ như đồng tử), ghi CHƯA ĐO ĐƯỢC, không đoán.
- Nếu phát hiện số đã báo trước đó sai, đính chính ngay với người dùng.

## 1. Concept 2D
- Đúng công thức: A-pose (hoặc 3/4 nếu có lý do, ghi rõ), 2048 px, nền trắng, nhân vật cao khoảng 84% khung, không chữ, không bóng đậm.
- Nhận diện cốt lõi trong recipe còn đủ: màu chủ đạo, đạo cụ, chi tiết không được mất. Ví dụ: Gióng = tre đằng ngà VÀNG NGÀ (không xanh, không gậy sắt); An Dương Vương = nỏ liên châu nhiều mũi.
- Đạo cụ cầm chắc trong tay, không biến thành vật khác (khiên, cung).
- Nhân vật cưỡi thú: có ảnh HỢP NHẤT người cưỡi thú (3/4) + ảnh người đứng riêng. KHÔNG có ảnh thú đứng riêng, không dựng thú riêng trên Tripo.
- Chim Lạc (mọi hình chim Lạc): mỏ dài thẳng như kim, sạch, không vết thừa; mào ngắn hất sau; mắt vòng đồng tâm; cổ chữ S; thân thon cao, chân dài, đầu nhỏ (bản chibi khoảng 1/6 chiều cao); cánh lông dài nhọn xếp tầng, không tròn; đồng vàng phối men xanh viền vàng. Tự động KHÔNG ĐẠT nếu mỏ cong/ngắn, dáng vẹt, đại bàng, phượng Trung Hoa, hoặc mập tròn.
- Phong cách Pop Mart: đầu tròn to, mắt to bóng, khối mềm, mảng màu sạch, không chi tiết mảnh.
- Ghi rõ điểm chưa đạt của concept (ví dụ model vẽ tự thêm hoa văn khắc) trước khi đưa người dùng chọn.

## 2. Model 3D (Tripo) so với concept
- Độ trùng bóng mặt trước (IoU) ≥ 0,9 (`scripts/so_bong.py`), kèm ảnh chồng đỏ/xanh.
- Đối chiếu từng mục: tỉ lệ đầu/thân, mũ, mặt, tóc, áo, váy, giày, cánh, đạo cụ.
- Kiểm tra lưới: vùng bị che (lưng ngựa dưới người cưỡi, cánh khép sát thân) có thiếu lưới không; cánh xòe có bị dẹt thành tấm không. Nếu có thì nói rõ hạn chế.
- Ghi số credit trước/sau và đối chiếu hạn mức đã duyệt. Số dư tụt bất thường: tìm nguồn (việc khác cùng tài khoản) trước khi làm tiếp.

## 3. Màu sát concept (mục 8c của skill nhân vật)
Render đo: nhìn thẳng, cùng khung concept, đèn phẳng, nền trắng, căn khung theo bóng.

| Chỉ số | Ngưỡng đạt |
|---|---|
| ΔE2000 toàn thân | ≤ 10 |
| ΔE từng vùng | ≤ 5; da, màu chủ đạo, viền vàng ≤ 3 |
| Độ đậm (chroma) | ≥ 92% concept |
| Tương phản vùng kề | ≥ 90% concept |
| Độ sáng L* lệch | trong ±5 |
| Độ nét mép màu | ≥ 80%, vệt chuyển ≤ 2 px ở 1024 |

- Màu đen phải trung tính, không ánh nâu. Da không bị kéo xám.
- Đồng/vàng không thành nâu tối (kiểm tra metallic).
- Đạo cụ có màu nhận diện riêng (tre vàng ngà, lửa cam) đo riêng với màu chuẩn của nó; loại vùng đó khỏi lớp chỉnh màu khác.
- Kèm trên trang duyệt: dải ô màu concept/3D từng vùng có số ΔE, cặp ảnh xám.

## 4. Bản game
- ≤ 20k tam giác (riêng người + thú ≤ 30k), 1–2 vật liệu, 1 atlas 2048.
- Đã hàn đỉnh trước khi nướng (không nứt texture). Môi không trắng, mảng môi cùng màu da thật.
- Đo lại ΔE SAU khi nướng; nếu xấu hơn trước nướng quá 1,5 thì KHÔNG ĐẠT, phải nướng lại.
- Khung: người 46 xương; chim/ngựa dùng khung riêng. Đầu và mũ gắn 100% xương đầu. Người cưỡi là con của xương `yen`.
- Đủ clip theo loại; chớp mắt + khẩu hình nhép môi (người).
- 6 tư thế khó không xuyên khối; tay giơ không đâm mũ; bàn chân không kéo vệt khi đi (kiểm tra gán xương ngón chân); vũ khí theo tay.
- Độ giống nhau giữa các nhân vật < 0,75.

## 5. Trong game (Godot)
- Godot import không lỗi, đủ xương và clip, tên clip khớp code.
- Chạy headless sảnh + ít nhất 1 trận; chụp ảnh. Kiểm tra: tướng hiện đúng, động tác chạy, vũ khí theo tay, tỉ lệ các tướng hợp lý (tướng cầm vật dài không bị thu nhỏ), màu trong game không nhạt hơn render.
- Khi game nằm trong repo `datcotich` (Đất Cổ Tích Studio): chạy `bash .claude/scripts/kiem_tra.sh --man=<mã màn>` từ gốc repo thay cho lệnh tự gõ, rồi MỞ ẢNH trong `san-xuat/bang-chung/<ngày-giờ>/` ra nhìn. Script chỉ đếm ảnh, không biết ảnh đúng hay sai. Chấm riêng một tướng: `bash .claude/scripts/cong.sh cong_1 --tuong=<id>`.
- Trên máy đám mây: tải Godot 4.7.2 bản Linux, chạy cửa sổ qua `xvfb-run -a -s "-screen 0 1280x1400x24"`, thêm `--ngon-ngu=vi` (không thì giao diện ra tiếng Anh). Máy dựng hình bằng CPU (llvmpipe) nên fps khoảng 2: ghi fps là CHƯA ĐO ĐƯỢC, chỉ chấm fps trên Mac. Mỗi trận bot mất 1 đến 3 phút.
- 165 dòng "UVs are required to generate tangents" khi nhập là cảnh báo của GLB, không phải lỗi script; lỗi thật là dòng bắt đầu bằng `SCRIPT ERROR`.
- Trong repo: commit trước khi thay file game và ghi mã commit để khôi phục; không tạo thư mục `sao-luu-*`. Ngoài repo (thư mục cũ trên Mac): sao lưu trước khi thay và ghi đường dẫn khôi phục.
- Ghi rõ chỗ nào trong game chưa dùng file mới (màn mở đầu, ảnh chân dung, bản cưỡi).

## 6. Video / phim
- Preset màu 8b; ffmpeg có tag bt709. So ΔE trên một khung hình xuất từ video với render gốc (cho phép lệch thêm ≤ 2).
- Nhân vật có bóng đổ trong cảnh, không nền phẳng.

## 7. Máy và an toàn
- Mỗi lúc một job Blender (kiểm tra `pgrep -fl blender`), một tab Tripo; swap < 20 GB; bộ canh chỉ dừng tiến trình của chính mình.
- Không tắt app của người dùng, không tiêu credit khi chưa có lời duyệt gõ tay, không xóa ngoài thư mục cho phép.

## 8. Báo cáo
Mỗi lần báo kết quả:
1. Bảng đạt/chưa: mỗi nhân vật một dòng, các chỉ số trên, bản được chọn và đường dẫn file.
2. Những gì CHƯA ĐẠT và vì sao, kèm hướng sửa; việc cần người dùng quyết (credit, dựng lại, vẽ tay) nói rõ chi phí.
   Khi có từ hai hướng sửa, viết phiếu quyết định (lệnh `/quyet-dinh` trong repo `datcotich`): mỗi hướng một xác suất, độ tin cậy của hướng được chọn, và cách kiểm chứng là chính ngưỡng số của skill này. Độ tin cậy từ 0,80 thì tự làm, từ 0,50 thì làm và nêu rõ, dưới 0,50 thì hỏi người dùng. Tiêu credit Tripo luôn hỏi người dùng, bất kể độ tin cậy.
3. Trang duyệt (Artifact) cập nhật ở đầu trang, ảnh JPG ≤1600 px, video 540p, so concept/3D.
4. Ghi bài học mới vào skill liên quan (qua propose_skills improvement).

## Lỗi đã gặp, phải bắt được
- Đo lẫn nền/sàn vào nhân vật → số sai.
- Bù đậm toàn ảnh → da cháy đỏ hoặc xám, nét giảm.
- Vẽ lại lớp vàng nhuộm cả lửa cam và da mặt → phải loại vùng.
- Concept mới đổi màu đạo cụ nhận diện (tre xanh) mà không ai báo.
- Model cánh khép không bay xòe được; ngựa thiếu lưới lưng.
- Game co tướng theo chiều cao tính cả vũ khí → tướng cầm tre bị nhỏ.
- Bộ canh swap `pkill` chung làm chết job của việc khác.