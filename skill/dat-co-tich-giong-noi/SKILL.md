---
name: "dat-co-tich-giong-noi"
description: "Giọng nói Đất Cổ Tích cho phim, Shorts và game: bảng giọng chuẩn từng nhân vật (CIT Voice Studio), đọc lời, xử lý giọng, kiểm tra bằng Whisper. Dùng mỗi khi tạo hoặc sửa lời thoại, lời kể."
---

# Giọng nói Đất Cổ Tích

Một nhân vật chỉ có **một giọng** ở mọi nơi: phim, Shorts, game, quảng cáo. Người xem nhận ra nhân vật qua giọng trước cả qua hình. Luật chung khác xem `dat-co-tich-quy-tac-chung`.

## 1. Bảng giọng chuẩn
Nguồn sự thật duy nhất cho giọng. Ghi ở đây, không ghi rải trong kịch bản.

| Vai | Giọng CIT | Tốc độ | Trạng thái |
|---|---|---|---|
| Người kể phim | giọng nữ miền Bắc ấm, mới (chờ chọn) | ~0,85 | chờ nghe duyệt |
| Con Lạc / Út (thoại) | Trúc Ly | 1,1 | chốt |
| Âu Cơ | Ngọc Linh | 0,9 | chốt 28/11 |
| Gióng | Hải Đăng | 0,9 | chốt |
| Sơn Tinh | Quốc Tuấn | 0,95 | theo Shorts |
| Thủy Tinh | Adam bựa | 1,0 | theo Shorts |
| Vua Hùng | Thanh Bình | 0,9 | theo Shorts |
| Sứ giả | Thiện Minh | 1,0 | theo Shorts |
| An Dương Vương | Minh Đức | 0,9 | theo Shorts |
| Thạch Sanh | Xuân Vĩnh | 0,95 | theo Shorts |
| Chú Cuội, Chử Đồng Tử, Lang Liêu, Tấm, Cóc, Mai An Tiêm, Anh Khoai, Tiểu Tiên, Bụt, Ngư Tinh, Hồ Tinh, Mộc Tinh, Ếch con | cần chọn để không trùng | | chờ trang nghe thử |

Luật bảng:
- Không giọng nào dùng cho hai nhân vật có tên. Vai quần chúng (dân làng, lính) dùng giọng còn trống, khác giọng của vai chính.
- Shorts đã đăng (từ 1/12/2026) thắng khi khác nhau. Video cũ lệch bảng thì đọc lại câu đó.
- Thêm hoặc đổi giọng: làm trang nghe thử mỗi vai một câu, người dùng nghe duyệt bằng tai, rồi mới ghi vào bảng. Ghi ngày.
- Biến thể (Gióng lúc bé / lúc lớn, yêu hiện hình) dùng cùng giọng gốc, đổi tốc độ hoặc cao độ, ghi thành dòng riêng.
- Hết giọng trống: tạo giọng mới từ giọng CIT có sẵn. Cho giọng gốc đọc một câu 5–7 giây, đổi cao độ kèm âm sắc bằng ffmpeg `rubberband=pitch=<2^(cung/12)>:formant=shifted` (trẻ em +4 đến +5 cung; người già −2 đến −2,5 cung, chậm 0,9, thêm `vibrato=f=5.5:d=0.08,tremolo=f=5:d=0.12`), rồi nạp file vào tab Nhân bản giọng. Không lấy giọng của vai có tên làm gốc cho vai trẻ em hay người già cùng cảnh với vai đó.
- Nguồn giọng mới: không nhân bản giọng người thật lấy từ YouTube hay video khác (quyền nhân thân, điều khoản YouTube, cam kết của CIT). YouTube chỉ dùng để nghe phân tích cách nói từng vùng. Nguồn hợp lệ: giọng CIT, người lồng tiếng có hợp đồng cho phép nhân bản AI, bộ dữ liệu cho phép thương mại (ViSEC CC BY cần đăng nhập Hugging Face; ViMD, ViSpeech cấm thương mại).
- Nhân bản trong CIT chỉ làm được bằng giao diện (không có API) và phải tích ô cam kết quyền: cần người dùng gõ đồng ý trước khi Claude làm hộ.
- Cách nạp bằng computer use (đã chạy 28/11, 14 giọng): app `vn.cit.voicestudio` → tab Nhân bản giọng → tích ô cam kết → "Nhập file âm thanh" → "Chọn file MP3, WAV hoặc M4A". Hộp Open của macOS là tiến trình khác, công cụ chạy nền không bấm được: xin `computer_request_full_control` (người dùng đồng ý, bảo họ tạm không dùng máy ~1 phút mỗi giọng). Trong hộp Open: cmd+shift+G, gõ đường dẫn đầy đủ, Return, Return. Cuộn xuống, gõ tên giọng, **bấm vào chữ trống ngoài ô tên trước** rồi mới bấm "Lưu giọng trên máy" (bấm thẳng khi ô tên còn focus thì lần đầu không ăn), chờ ~20 giây tới khi hiện "Đã lưu vào thư viện giọng". Xong thì `computer_release_full_control` và kiểm bằng `list_voices` (giọng nhân bản hiện với nhãn "giọng nhân bản", id = tên đã gõ).
- Tên giọng nhân bản: `<Vai>-<cảm xúc>` cho biến thể (Út-sợ, Âu Cơ-dịu dàng), tên vai cho giọng mới (Anh Khoai A, Bé trai).

## 2. Đọc lời bằng CIT Voice Studio
- Gọi `health` trước. App tắt (cổng 8001 không trả lời) thì nhờ người dùng mở app.
- Gọi `text_to_speech` **từng câu một**, chờ xong mới gọi câu sau. Gọi song song làm app treo.
- `format: wav`, `play: false`. File CIT không ghi tên giọng: ghi ngay vào `giong/danh-sach.json` (file, vai, giọng, tốc độ, câu) để sau này tra được.
- Viết sẵn cách đọc: số thành chữ, tên riêng khó đọc theo `tu-dien.md`, từ viết tắt tách chữ.
- Thẻ cảm xúc dùng tiết kiệm: `[cười]`, `[thở dài]`, `[nghỉ 1s]`.

## 2b. Cảm xúc theo ngữ cảnh câu chuyện
Với VieNeu (CIT), cảm xúc đến chủ yếu từ **đoạn giọng mẫu** và **cách viết câu**; thẻ cảm xúc chỉ có 3 cái. Làm theo thứ tự:

1. **Phiếu cảm xúc từng câu** (trước khi đọc). Đưa cả cảnh cho Claude, mỗi câu ghi vào kịch bản JSON: `vai`, `cam_xuc` (binhthuong, vui, buon, gian, so, ngacnhien, thuongcam, tinhnghich, nghiemtrang, mettai), `cuong_do` 1–3, `chi_dan` một dòng (tông, cao độ, nhịp, cách nối với câu trước), dựa trên cảm xúc câu trước để chuyển mượt. Câu mang hai cảm xúc thì tách thành hai câu con, đọc riêng rồi ghép.
2. **Biến thể cảm xúc cho từng vai, cùng giọng gốc.** Cho giọng gốc của vai đọc 6–10 câu đậm cảm xúc đó (viết câu có thán từ và dấu câu hợp cảm xúc), `temperature` 0,9–1,1, mỗi câu 2 seed. Chọn bản tốt nhất bằng máy: Whisper đạt ≥ 0,85, âm sắc còn khớp giọng gốc (`so_giong.py`), độ biến thiên cao độ hợp cảm xúc (vui, giận, sợ: biến thiên lớn; buồn, nghiêm: thấp, chậm). Nhân bản bản đó thành giọng `<Vai>-<cảm xúc>`, ghi vào bảng mục 1. Cường độ chỉnh bằng cách chọn đoạn mẫu mạnh hay nhẹ, không bằng tham số.
3. **Chọn biến thể theo câu.** Mỗi câu lấy giọng `<Vai>-<cam_xuc>` theo phiếu; cường độ 1 dùng giọng gốc, 2–3 dùng biến thể. Lời kể giữ một giọng, chỉ đổi nhịp và chỗ nghỉ.
4. **Viết câu để máy đọc có cảm xúc.** Giận, sợ: câu ngắn, dấu chấm than, thán từ (hừ, trời ơi, ối). Buồn, thương: câu dài hơn, dấu ba chấm, `[nghỉ 0.5s]` trước ý chính, `[thở dài]` tối đa một lần mỗi đoạn. Vui, tinh nghịch: `[cười]` đầu câu, câu hỏi tu từ. Ngạc nhiên: thán từ rồi câu hỏi.
5. **Tham số theo cảm xúc** (điểm xuất phát, chỉnh khi nghe): lời kể `temperature` 0,6–0,7 để đều giọng; thoại thường 0,8; thoại đậm cảm xúc 0,9–1,1. Tốc độ: buồn 0,9; nghiêm 0,92; bình thường 1,0; vui 1,05; giận 1,05; sợ 1,1. Nghỉ giữa hai lượt thoại: 0,3 giây cãi nhau, 0,6 giây bình thường, 1,0 giây sau câu buồn hay câu chốt.
6. **Đọc 3 bản, máy chọn 1.** Mỗi câu quan trọng đọc 3 seed; chọn bản đạt Whisper, âm sắc gần giọng vai nhất và biến thiên cao độ đúng hướng cảm xúc. Ghi seed vào `giong/danh-sach.json` để đọc lại y hệt.

## 3. Xử lý giọng sau khi đọc
- Lời kể phim: ffmpeg chậm thêm 5% (`atempo=0.95`), hạ cao độ khoảng 3%, EQ nâng nhẹ 280 Hz, giảm chói 7,5 kHz, thêm vài phản xạ thưa.
- Yêu (Ngư Tinh, Hồ Tinh…): có thể thêm hiệu ứng nhẹ (vang hang, hạ cao độ) nhưng phải giữ hiểu được lời; ghi tham số vào bảng giọng.
- Cắt lặng đầu và cuối câu, giữ 80–150 ms đệm.
- Chuẩn hoá cả bản trộn −14 LUFS, đỉnh thật −1 dBTP (làm ở bước trộn, xem `dat-co-tich-phim-am-nhac`).

## 4. Kiểm tra
- faster-whisper `small` so từng câu với kịch bản; điểm < 0,75 thì chạy `large-v3` (gộp tr/ch, gi/d, r/d, số thành chữ), đạt ≥ 0,85. Câu dưới 2 giây tin `small` hơn (large-v3 hay bịa "đăng ký kênh").
- Không để CIT tự kiểm tra chính nó.
- Kiểm đúng giọng: so âm sắc (phổ log-mel trung bình + cao độ trung vị) với mẫu chuẩn của vai; lệch xa thì đọc lại. Script mẫu: `video-gioi-thieu-12-tuong/ma-nguon/so_giong.py` trên Mac.
- Người dùng nghe 1 mẫu bằng tai mỗi đợt; phần còn lại kiểm tự động.
- Kiểm cảm xúc: đếm điểm đổi chiều cao độ mỗi giây và độ lệch chuẩn cao độ từng câu, so với mức của cảm xúc trong phiếu; câu "giận" mà phẳng như "bình thường" thì đọc lại. Kiểm giữ giọng: cứ 10 giây đo độ giống âm sắc với mẫu của vai.

## 5. Game
- Giọng nhân vật trong game lấy cùng bảng ở mục 1. Câu ngắn (hô chiêu, trúng đòn, thắng) đọc thành bộ 3 biến thể để không lặp.
- Lưu `.ogg` mono 44,1 kHz trong `assets/giong/<vai>/`.

## 6. Học thêm (mỗi lần dùng)
- Khi giọng nghe chưa tự nhiên hoặc có công cụ mới, tìm trên internet: kỹ thuật xử lý giọng thoại hoạt hình, TTS tiếng Việt mới, cách chỉnh ngữ điệu, chuẩn loudness cho YouTube.
- Nguồn nên đọc trước: tài liệu chính thức của công cụ, bài kỹ thuật của kỹ sư âm thanh, giấy phép của mô hình.
- Thử cách mới trên 1 câu, cho người dùng nghe trước/sau. Nếu tốt hơn, đề xuất cập nhật skill này bằng `propose_skills` (kind=improvement), ghi link nguồn.
- Nguồn của mục 2b (28/11): ExpPro, chọn đoạn mẫu cảm xúc theo cao độ, chất lượng và thử trên chính mô hình (https://arxiv.org/abs/2409.18512); Dopamine Audiobook, tách câu theo cảm xúc và chọn mẫu theo câu (https://arxiv.org/abs/2504.11002); MultiActor-Audiobook, chỉ dẫn đọc từng câu theo ngữ cảnh, giữ một giọng mỗi vai (https://arxiv.org/abs/2505.13082). Các skill TTS công khai (Kokoro, edge-tts) chỉ là bộ gọi máy đọc, không có gì về cảm xúc đáng lấy.

## Bài học
- 25/11: gọi CIT song song chỉ ra 1/18 file, phải khởi động lại app.
- 27/11: giọng kể nhanh bị chê: chuyển sang tốc độ 0,85 + chậm thêm 5% bằng ffmpeg.
- 28/11: rà thấy 6 giọng bị dùng cho 2 vai khác nhau giữa Shorts và Làng Cổ Tích tập 1, vì không có bảng chung. Từ nay mọi kịch bản lấy giọng từ mục 1.
- 28/11: CIT chỉ có 25 giọng sẵn (Bắc 15, Trung 2, Nam 8), dùng gần hết cho vai có tên; Anh Khoai, trẻ em, người già hết giọng. Cách xử lý: tạo giọng mới bằng đổi cao độ và âm sắc (mục 1). API dữ liệu Hugging Face của ViSEC trả 401 vì bộ dữ liệu cần đăng nhập.
- 28/11: người dùng chê giọng "như đọc". Bản thử tách câu con + tốc độ 0,8–1,2 + nâng hạ 0,3–1,5 cung (rubberband `formant=preserved`) + nghỉ 0,15–1,0 giây được duyệt "đúng hướng". Công cụ MCP `text_to_speech` không có tham số temperature (chỉ speed, seed), nên cảm xúc dựa vào câu chữ, giọng biến thể và xử lý sau.
- 28/11: chọn bản cảm xúc tự động khi trên cloud chưa có Whisper: đo cao độ bằng tự tương quan numpy (khung 40 ms, 75–500 Hz), lấy trung vị và độ lệch chuẩn theo cung; vui/sợ/giận/lo chọn bản lên xuống nhiều hơn, buồn/dịu dàng/nghiêm chọn bản trầm và đều hơn. Giọng Út-sợ đo được lên xuống hơn 17%, Âu Cơ-dịu dàng êm hơn 38% so với giọng gốc.