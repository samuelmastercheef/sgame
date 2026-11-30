---
name: "dat-co-tich-nhan-vat-3d"
description: "Thiết kế và dựng nhân vật 3D Đất Cổ Tích kiểu Pop Mart: concept 2D, Tripo, gắn xương, nhép môi, thú cưỡi, chim Lạc. Dùng khi tạo hoặc sửa nhân vật cho game hay phim."
---

# Quy trình thiết kế nhân vật Đất Cổ Tích

Một bộ nhân vật dùng chung cho game Trăm Trứng (Godot 4) và phim (Làng Cổ Tích, kênh Đất Cổ Tích). Trả lời người dùng bằng tiếng Việt. Mọi bước có cổng duyệt: người dùng chưa duyệt thì không đi tiếp.

## 0. Nguyên tắc chung
- Phong cách: đồ chơi vinyl / blind-box kiểu Pop Mart chibi.
  - Đầu tròn to (đầu:thân khoảng 1:1,2), mắt to bóng có điểm sáng, má phúng có vệt hồng.
  - Khối mềm, mảng màu sạch, chất đất sét hoặc vinyl mờ.
  - Tránh chi tiết mảnh.
- Mặt nổi khối (điêu khắc), không dán 2D. Có bộ mặt nam / nữ / trẻ em; nhân vật không phải người (ếch, chim, thú) có thân gốc riêng.
- Màu: anh hùng tông ấm, phe Ba Tinh tông lạnh, dân làng tông dịu. Các nhân vật đứng cạnh nhau phải lệch nhau ít nhất 30° màu.
- Hoa văn: trống đồng Đông Sơn (xoắn chữ S, vòng tròn tiếp tuyến, răng lược, mặt trời 14 tia). Khi dựng 3D, in hoa văn bằng nét sắc, không chiếu ảnh mờ.
- Máy làm việc: Mac M1 Pro 16 GB, thư mục `~/Downloads/ClaudeCode/xuong-nhan-vat/`. Draw Things có API ở cổng 7860, dùng model DreamShaper XL Turbo. Có Blender và Godot 4.7.2.
  - Trên Mac không tự tải, cài hay xóa gì khi người dùng chưa gõ đồng ý.
  - Chỉ được xóa trong `thu-3d/` và `xuong-nhan-vat/`.

## 1. Hồ sơ nhân vật
Ghi recipe JSON trong `cau-hinh/<ten>.json` với các khóa: `ten, vai, gioi (nam/nu/tre), dang (nguoi/ech/chim/thu...), ti_le, mat, toc, trang_phuc, phu_kien, dao_cu, hoa_van, mau, giong, thu_cuoi`. Ghi rõ nhận diện cốt lõi: màu chủ đạo, đạo cụ, chi tiết không được mất.

## 2. Concept 2D (duyệt trước khi làm 3D)
- Prompt tiếng Anh ngắn, theo công thức 5 yếu tố:
  1. `<mô tả nhân vật>, chibi proportions`
  2. `A-pose, symmetrical front view, full body`
  3. `vinyl toy, matte clay, Pop Mart blind box style, soft rounded shapes`
  4. `avoid thin details`
  5. `isolated on plain white background`
- Ảnh 2048×2048, nhân vật cao khoảng 84% khung, đạo cụ cầm chắc trong tay. Không có chữ, không có bóng đổ đậm.
- Mỗi nhân vật sinh 4 seed hoặc hơn, chọn tấm đẹp nhất và đúng nhận diện. Lần đầu nên đưa 3 phương án để người dùng chọn, sau đó tinh chỉnh phương án được chọn.
- Lưu ở `concept/dau-vao-tripo/<ten>-truoc-2048.png`. Nếu Draw Things không trả lời ở cổng 7860, nhờ người dùng bật máy chủ HTTP.

## 3. Nhân vật có thú cưỡi (ngựa, voi, rùa...)
- Luôn làm 2 ảnh đầu vào:
  - (A) ẢNH HỢP NHẤT: người cưỡi thú trong cùng một khối, góc 3/4, thú cũng chibi đầu to mắt to chân mập, có yên và cương, tay nắm cương, chân trong bàn đạp. Người hơi to so với thú.
  - (B) Người đứng riêng, A-pose nhìn thẳng.
- KHÔNG vẽ thú đứng riêng.
- Sau khi dựng 3D, tách người khỏi thú trong Blender và dùng chung một khung:
  - gốc của người là con của xương `yen` của thú;
  - chân IK vào bàn đạp, tay IK vào cương;
  - xuất một armature duy nhất.
- Xuất file `<ten>_cuoi.glb` (người cưỡi thú) và `<ten>.glb` (người đi bộ).
- Động tác cưỡi: idle_cuoi, di_buoc, phi_nuoc_kieu, phi_nuoc_dai, xung_phong, dung_vo, dung_lai, vay_tay, noi_tren_ngua. Người nảy theo nhịp thú, mặt không méo.
- Ví dụ: Gióng + ngựa sắt (xám sắt, bờm và móng lửa), Sơn Tinh + voi chín ngà, An Dương Vương + Kim Quy.

## 4. Chim Lạc: biểu tượng thiêng, bám chuẩn trống đồng
- Mỏ rất dài, thẳng như kim. Đầu nhỏ có mào ngắn hất ra sau, mắt vòng đồng tâm.
- Cổ chữ S, thân thon như sếu. Cánh xòe nhiều tầng lông bản dẹt, đuôi 3–5 dải xòe như quạt. Khi bay thì chân co gọn.
- Cấm mỏ cong hoặc ngắn, cấm dáng vẹt, đại bàng hay phượng hoàng Trung Hoa.
- Mẫu đã chốt là PA1 Thần Điểu Đồng: đồng vàng khắc chìm, quầng mặt trời 14 tia.
- Mỗi thiết kế có 2 bản: bản thần thú lộng lẫy cho phim, bản chibi cho game. Mọi hình chim Lạc trên mũ, áo hay thuyền đều theo mẫu này.
- Bản chibi chim Lạc:
  - thân THON, CAO, chân dài, đầu nhỏ (khoảng 1/6 chiều cao), cổ cong chữ S; không vẽ tròn mập;
  - mỏ là một khối thẳng sạch; kiểm tra kỹ đầu mỏ, không để vết hay nét thừa;
  - cánh là lông dài, nhọn, xếp tầng bản dẹt, không tròn;
  - phối đồng vàng với mảng men xanh ngọc viền vàng; không để toàn một màu vàng.

## 5. Dựng 3D bằng Tripo (cách chính)
- Cách web: người dùng tải ảnh `-truoc-2048.png` (hoặc ảnh hợp nhất A) lên tripo3d.ai, chọn Image to 3D có texture chất lượng cao, tải file GLB về rồi bỏ vào thư mục đầu vào.
- Cách API: dùng script `scripts/tripo_tao_3d.py`.
  - API v3 ở `https://openapi.tripo3d.ai/v3`.
  - Key đặt trong `~/.config/tripo/key`, người dùng tự lưu. Không bao giờ in key hay đưa key vào chat.
  - In số dư trước và sau khi chạy. Từ lần dựng thứ hai trở đi phải hỏi trước, vì mỗi lần khoảng 20–30 credit.
- Chỉ dùng chế độ nhiều ảnh (multi-view) khi các ảnh thật sự đồng bộ. Nếu không, dùng một ảnh nhìn thẳng.
- Không dùng Hunyuan3D-2mini làm model cuối: nó chỉ dựng hình, không tô màu, nên màu loang. Có thể dùng làm mẫu tỉ lệ.
- Không lắp các phần chung của bộ gốc theo mô tả chữ. Cách đó đã bị chê là lệch concept.

## 6. So với concept (bắt buộc trước khi duyệt)
- Render cùng góc với concept: nhìn trước, 3/4, sau; đèn studio mềm.
- Đo độ trùng bóng mặt trước (IoU) bằng `scripts/so_bong.py`: cả hình đạt ít nhất 0,9. In thêm ảnh chồng đỏ/xanh.
- Đối chiếu từng mục: tỉ lệ đầu/thân, mũ, mặt (mắt, mày, miệng), tóc, áo, váy, giày, cánh, đạo cụ. Nói thẳng chỗ chưa đạt.

## 7. Làm sạch, gắn xương, nhép môi
- Bản game: tối đa 20k tam giác, 1–2 vật liệu, atlas 2048. Bake texture từ bản Tripo.
- Khung 46 xương có hàm, mắt và mí. Đầu và mũ gắn 100% vào xương đầu để mặt không méo. Trọng số mềm chỉ dùng trong dải hẹp quanh khớp.
- Miệng: tách vùng miệng hoặc thay bằng miệng khối thật, có 10 khẩu hình (viseme) và chớp mắt. Lip sync theo nguyên âm tiếng Việt bằng Whisper. Giọng lấy từ CIT Voice Studio.
- Thư viện động tác: idle, đi, chạy, rẽ, cúi chào, nhảy cao, nhảy xa, xoay, vẫy, cười, nói, tấn công theo kiểu của từng anh hùng.
- QA:
  - 6 tư thế khó không xuyên khối;
  - tay giơ không đâm vào mũ hay đầu;
  - Godot import được;
  - độ giống nhau giữa các nhân vật dưới 0,75.

## 8. Duyệt qua trang trong chat
- Người dùng xem ảnh và video ngay trong chat dự án, không xem trong app trên Mac.
- Mỗi lần có kết quả, đăng một trang Artifact gồm ảnh JPG (cạnh dài tối đa 1600px), video 540p, ảnh so sánh concept và 3D, ghi chú tốt / chưa tốt. Sau đó gửi link vào thread.
- Cập nhật trang cũ thành mục "Vòng N" ở đầu trang, không tạo trang mới mỗi lần.

## 8b. Màu render và video phải rực
Người dùng thấy màu nhân vật đẹp nhưng lên video bị mờ. Luôn dùng preset render chung:
- Blender: View Transform là Standard, hoặc AgX với Look Punchy/High Contrast. Không dùng Filmic mặc định vì làm bạc màu.
- Texture: ảnh màu đặt sRGB; normal và roughness đặt Non-Color.
- Đèn:
  - key ấm mạnh;
  - fill nhẹ khoảng 1/4;
  - rim lạnh để tách viền;
  - ambient thấp, giữ bóng đổ mềm.
- Nền sáng sạch hoặc gradient có màu bổ trợ. Tránh nền xám phẳng.
- Compositing: nâng nhẹ saturation khoảng +10–15%, giữ đúng màu da.
- ffmpeg: `libx264 -crf 16-18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv`. Nếu cần thì thêm `eq=saturation=1.08:contrast=1.04`.
- Mỗi lần đổi preset, so ảnh trước và sau trên trang duyệt.

## 9. Bối cảnh cho phim
Cảnh dựng 3D cùng chất vinyl, khớp với kịch bản, có bóng đổ để nhân vật đứng thật trong cảnh. Không dùng ảnh nền phẳng dán sau lưng.

## Lỗi đã gặp, tránh lặp lại
- Chiếu ảnh màu lên mô hình Hunyuan: màu loang, mặt có vệt.
- Ghép khối chung theo chữ: mũ thành mũ phi hành gia, mắt tròn đen to quá, áo thành áo phao, váy thành ống thẳng.
- Đầu Pop Mart to làm tay đâm vào vành mũ: giới hạn góc giơ vai (khoảng 66°).
- Vẽ thú đứng riêng cho nhân vật cưỡi: sai, phải vẽ ảnh hợp nhất.
- Model Tripo nặng khoảng 4,8 triệu tam giác, 145 MB, mở trong Blender GUI cùng Chrome và Draw Things làm Mac 16 GB hết bộ nhớ.
  - Chạy `blender -b`, giảm lưới ngay khi nhập, nướng màu từ bản trung gian khoảng 300k tam giác.
  - Dựng Tripo từng nhân vật một, mỗi lúc một tab.
- Tripo Studio (web) không dùng chung credit với API. Tự động hóa bằng Claude in Chrome trên Mac: người dùng tự đăng nhập, mỗi lần Best/HD tốn khoảng 60 credit và 10 phút, xuất GLB 4K.
- Màu render bị bạc trên video vì Filmic, nền xám, đèn phẳng và ffmpeg thiếu tag: dùng preset ở mục 8b.