---
name: "dat-co-tich-boi-canh-dao-cu"
description: "Dựng bối cảnh và đạo cụ 3D Đất Cổ Tích theo phong cách vinyl Pop Mart, khớp với nhân vật và kịch bản. Dùng khi tạo cảnh, nhà, cây, vật dụng hay vũ khí cho game hoặc phim."
---

# Bối cảnh và đạo cụ Đất Cổ Tích

Đi cặp với skill `dat-co-tich-nhan-vat-3d`. Cảnh và vật phải trông như cùng một hộp đồ chơi blind-box với nhân vật, dùng chung cho game Trăm Trứng (Godot 4) và phim Làng Cổ Tích. Trả lời người dùng bằng tiếng Việt. Concept phải được duyệt trước khi dựng 3D. Luật chung (tỉ lệ, màu, preset render, Tripo, Mac) xem `dat-co-tich-quy-tac-chung`; dàn cảnh trong phim xem `dat-co-tich-phim-boi-canh`; trên Mac có skill dự án `lang-co-tich-canh-vat` (`ve_vat.py`, `dung_canh.py`).

## 0. Ngôn ngữ hình khối chung
- Chất: vinyl hoặc đất sét mờ (roughness 0,45–0,6, coat nhẹ 0,1–0,25; đồng vàng mờ, metallic thấp), mép bo tròn, khối mập, không có cạnh sắc hay chi tiết mảnh. Một món trông như đúc một khối.
- Tỉ lệ "đồ chơi":
  - nhà và cây thu nhỏ lại, cao khoảng 2–3 lần nhân vật chibi;
  - cửa cao khoảng 1,3 lần nhân vật;
  - đạo cụ cầm tay to và dày, cầm chắc được, đọc rõ hình khi nhìn nhỏ.
- Đơn giản hóa: gạch, ngói, lá làm thành cụm khối lớn, không tả từng viên hay từng lá. Cây là vài cụm tán tròn. Nước là mặt thạch bóng nhẹ.
- Màu:
  - cảnh nền dịu hơn và ít bão hòa hơn nhân vật (giảm khoảng 15–25%) để nhân vật nổi lên;
  - đạo cụ quan trọng được dùng màu nhấn;
  - bảng màu làng: nâu tre, vàng rơm, xanh lúa, đỏ ngói, trắng vôi, xám đá xanh;
  - phe Ba Tinh: tím, chàm, xanh rêu, lạnh và ẩm.
- Hoa văn: trống đồng Đông Sơn (xoắn chữ S, vòng tròn tiếp tuyến, răng lược, mặt trời 14 tia, chim Lạc chuẩn mỏ dài thẳng). In nét sắc hoặc nổi khối nông, không chiếu ảnh mờ.
- Bản sắc Việt cổ: nhà sàn, mái cong mũi thuyền, đình làng, cây đa, lũy tre, giếng làng, ruộng bậc thang, thuyền độc mộc, nồi đất, nón lá, cối chày, trống đồng. Tránh kiến trúc Trung Hoa, Nhật hay châu Âu.
- Kiến trúc và đồ cổ (nghê, lư hương, bia rùa, rồng, chùa, đình) phải tra mẫu thật Việt Nam, ưu tiên thời Lý và Trần với dấu riêng (rồng Lý thân trơn uốn khúc, nghê đá Trần, hoa sen Lý). Có ảnh tham chiếu Wikimedia Commons trước khi vẽ concept. Không dùng mẫu chung chung kiểu Trung Hoa.
- Cờ trong cảnh là quốc kỳ cờ đỏ sao vàng đúng chuẩn (tỉ lệ 2:3, sao 5 cánh ở giữa, bán kính ngoại tiếp sao bằng 1/5 chiều dài cờ), trừ cờ hội làng ngũ sắc khi kịch bản ghi.
- Làng: nhà đặt thưa, có ruộng, ao, lũy tre xen giữa; không xếp nhà sát nhau như phố.

## 1. Từ kịch bản ra danh sách cảnh và vật
- Đọc kịch bản hoặc màn game, lập bảng `canh/<tap-hoac-man>/danh-sach.json`. Mỗi cảnh có: tên, nơi chốn, giờ trong ngày, thời tiết, không khí, nhân vật có mặt, hành động chính, đạo cụ bắt buộc, góc máy.
- Đạo cụ nào được nhắc trong lời thoại hay hành động thì phải có trong cảnh, đặt đúng chỗ nhân vật dùng.
- Tái dùng tối đa: làng dùng chung một bộ khối, mỗi tập chỉ đổi bố cục, ánh sáng và vật trang trí.

## 2. Thư viện khối (modular kit)
Thư mục `~/Downloads/ClaudeCode/xuong-boi-canh/kit/`, chia nhóm:
- `kien-truc`: nhà sàn (2–3 cỡ), đình, cổng làng, cầu tre, giếng, lò rèn, chợ, bến nước.
- `thien-nhien`: cây đa, bụi tre, chuối, dừa, lúa, sen, đá, đồi, mây khối, nước.
- `do-dung`: nồi, niêu, rổ, thúng, cối giã, bánh chưng, mâm, đèn dầu, cờ hội.
- `vu-khi`: tre đằng ngà của Gióng (vũ khí chính, không phải gậy sắt), nỏ liên châu của An Dương Vương (bắn nhiều mũi, lẫy bằng móng Kim Quy), giáo, rìu. Roi sắt chỉ dùng khi truyện hoặc thẻ bài ghi rõ.
- `phe-ba-tinh`: hang đá, cây khô, sương tím, cột đá lạnh.

Quy ước cho mỗi khối:
- gốc (pivot) ở đáy giữa, hướng mặt chính là -Y, đơn vị mét, tỉ lệ theo bảng chung ở `dat-co-tich-quy-tac-chung` (game: anh hùng cao 2,1 m; phim: người lớn 1,8–2,0 m, Út khoảng 1,35 m);
- lưới nhận định vị 0,5 m;
- tên file `<nhom>-<ten>-<bien-the>.glb`, kèm `kit.json` ghi kích thước, số tam giác, màu chủ đạo, tag.

## 3. Concept 2D cho vật và cảnh
- Đạo cụ và khối đơn lẻ: dùng Draw Things (cổng 7860, DreamShaper XL Turbo), ảnh 2048×2048 nền trắng, góc 3/4 hơi cao. Prompt tiếng Anh ngắn:
  `<object>, Vietnamese ancient village style, miniature diorama toy, vinyl toy, matte clay, Pop Mart blind box style, chunky soft rounded shapes, simplified, avoid thin details, isolated on plain white background`.
- Cảnh tổng: vẽ 1–2 ảnh không khí kiểu diorama (cảnh như một hộp đồ chơi nhìn chéo từ trên) để chốt bố cục, màu và ánh sáng. Ảnh này chỉ để tham chiếu, không dùng làm nền phẳng.
- Mỗi món sinh 4 seed trở lên. Đăng trang duyệt dạng lưới để người dùng chọn trước khi dựng 3D.

## 4. Dựng 3D
- Vật có hình phức tạp (nhà, cây đa, vũ khí, đạo cụ chính): dựng bằng Tripo từ ảnh concept (Tripo Studio trên web qua Claude in Chrome trên Mac). Mỗi lần bấm Generate tốn credit nên chỉ làm khi người dùng **gõ** đồng ý trong thread; bấm thẻ chọn không đủ. GLB tải về giảm lưới bằng `gltfpack -si <tỉ lệ> -sa -kn -noq` cho đúng ngân sách tam giác bên dưới.
- Vật đơn giản (đá, đồi, mây, rào, bậc, sàn, nước): dựng thẳng bằng script Blender từ khối cơ bản bo tròn và subdivision, nhanh và sạch hơn.
- Làm sạch:
  - xóa mảnh vụn, đặt gốc và tỉ lệ theo quy ước;
  - bake texture về atlas;
  - gộp màu thành mảng phẳng nếu bị loang.
- Ngân sách tam giác cho game:
  - đạo cụ cầm tay tối đa 3k;
  - vật trang trí tối đa 5k;
  - công trình tối đa 15k;
  - cả màn tối đa 300k.
  - Bản phim được giữ chi tiết cao hơn.
- Đạo cụ cầm tay có điểm gắn `tay_cam` khớp với socket tay của khung 46 xương. Vũ khí có thêm điểm `dau` để gắn hiệu ứng.

## 5. Lắp cảnh (phim)
- Lắp trong Blender từ kit theo `danh-sach.json`: nền đất có độ lượn nhẹ, có lớp gần, giữa và xa để có chiều sâu, chừa khoảng trống cho nhân vật di chuyển.
- Nhân vật phải ĐỨNG TRONG cảnh:
  - chân chạm đất, có bóng đổ và bóng tiếp xúc (contact shadow);
  - cùng một nguồn sáng với cảnh;
  - có vật tiền cảnh che một phần khi hợp lý.
  - Cấm dán ảnh nền phẳng sau lưng nhân vật.
- Ánh sáng có sẵn theo giờ, lưu trong `anh-sang.json`:
  - sáng: vàng nhạt, bóng dài;
  - trưa: trắng ấm, bóng ngắn;
  - chiều: cam;
  - đêm: xanh chàm, có đèn dầu ấm;
  - Ba Tinh: tím lạnh, có sương.
  - Nền trời là bầu trời gradient mềm có mây khối 3D.
- Máy quay: ống kính 35–50 mm, độ sâu trường nhẹ để có cảm giác diorama. Bản dọc 9:16 cắt theo người đang nói.
- Màu phải rực khi lên video, dùng chung preset với skill `dat-co-tich-nhan-vat-3d` mục 8b:
  - View Transform Standard, hoặc AgX Punchy;
  - đèn key, fill, rim có tương phản;
  - saturation +10–15% ở bước compositing;
  - ffmpeg có tag bt709, CRF 16–18.
  - Nền vẫn dịu hơn nhân vật nhưng không được xám bệt.

## 6. Lắp màn (game Godot)
- Xuất từng khối ra GLB. Khối có va chạm thì kèm collider đơn giản (hộp hoặc trụ) đặt tên `-col`.
- Màn dựng bằng cách đặt khối theo lưới 0,5 m. Nền đất chia ô để ghi đè màu theo chương.
- Chạy thử bằng bot của game:
  - nhân vật không bị kẹt;
  - quái vẫn nhìn rõ trên nền;
  - giữ được 60 fps trên máy mục tiêu.

## 7. Kiểm tra (QA)
- Đặt nhân vật chuẩn (ví dụ Tiểu Tiên hoặc Gióng) cạnh mọi khối mới, render cùng góc để kiểm tỉ lệ và chất liệu: hai thứ phải trông như cùng một bộ đồ chơi.
- Kiểm tra màu: nền dịu hơn nhân vật; nhân vật và quái nổi rõ khi chuyển ảnh sang thang xám.
- Kiểm tra bóng hình: mỗi đạo cụ nhận ra được khi thu nhỏ còn 64 px.
- Kiểm tra kịch bản: đủ mọi đạo cụ và nơi chốn được nhắc, đúng giờ trong ngày.
- Kiểm tra bản sắc: không có chi tiết lạc văn hóa; chim Lạc đúng chuẩn.

## 8. Duyệt qua trang trong chat
Mỗi đợt, đăng một trang Artifact gồm:
- ảnh concept và ảnh 3D cùng góc;
- ảnh cảnh có nhân vật đứng trong đó;
- video lướt máy 540p;
- ghi chú tốt / chưa tốt.

Ảnh JPG cạnh dài tối đa 1600px. Gửi link vào thread và cập nhật trang cũ theo từng vòng.

## Lỗi đã gặp, tránh lặp lại
- Nền phẳng dán sau lưng, không khớp cốt truyện: người dùng đã chê ở tập 1 Làng Cổ Tích. Luôn dựng cảnh 3D có bóng đổ.
- Đạo cụ dựng bằng AI ra quá thật, lệch phong cách: phải đơn giản hóa về khối vinyl.
- Chiếu ảnh màu lên lưới gây loang: dùng màu phẳng theo vùng hoặc texture Tripo.
- Concept AI (DreamShaper) hay trôi về kiểu Trung Hoa hoặc Nhật: luôn kèm ảnh tham chiếu thật và so lại chi tiết Lý–Trần trước khi gửi duyệt.
- Làng xếp nhà dày trông như phố: để thưa, xen ruộng, ao và tre.
- Chùa Một Cột bản Tripo có cột trông tách rời mái: kiểm chỗ nối cột với đài sen sau khi nhập.