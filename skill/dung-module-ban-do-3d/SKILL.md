---
name: "dung-module-ban-do-3d"
description: "Chia một bản đồ hoặc quần thể 3D lớn (kinh thành, phim trường, thành phố) thành các module con rồi dựng từng module: ảnh tham chiếu, khối trắng, phủ màu, ráp vào tổng thể."
---

# Dựng module con cho bản đồ 3D lớn

Mục tiêu: biến một khu lớn thành các thành phần dựng riêng được và ráp khớp vào nhau. Làm theo thứ tự, không nhảy sang phủ màu khi hình khối chưa được duyệt.

Với dự án Đất Cổ Tích (màn game di tích, phim trường): đọc thêm `dat-co-tich-quy-tac-chung` (tỉ lệ, màu, Mac) và `dat-co-tich-boi-canh-dao-cu` (phong cách vinyl, ngân sách tam giác).

## 1. Mặt bằng tổng thể và mã module
- Lập mặt bằng 2D có thước tỷ lệ, la bàn và gốc tọa độ chung (một điểm mốc, đơn vị mét).
- Chia khu thành nhóm (A: tường thành, H: hoàng cung, HT: hiện trạng...) và gán mã cho từng công trình (A1, H2...).
- Mỗi module ghi: mã, tên, kích thước khung (dài × rộng × cao), vị trí tâm và góc xoay trên mặt bằng, mức chi tiết (quay gần, tầm trung, nền xa), nguồn số liệu, độ tin cậy.
- Dùng nét đứt cho công trình đã mất hoặc vị trí ước lượng. Ghi rõ chỗ nào chưa kiểm chứng.
- Dữ liệu nền dùng thương mại được: OpenStreetMap, Copernicus DEM. Google 3D Tiles chỉ để khảo sát và previs, không trích xuất.

## 2. Danh mục ảnh tham chiếu theo module
- Mỗi module tìm ảnh có giấy phép mở (Wikimedia Commons trước), ghi ngày chụp, tác giả, giấy phép.
- Cần đủ góc: chính diện, 3/4, hai mặt bên, mặt sau, trên cao, cận chi tiết (cửa, mái, lan can). Ảnh cũ dùng cho phần đã mất hoặc thay đổi.
- Liệt kê rõ góc còn thiếu để tự chụp, quay drone hoặc xin dữ liệu quét.
- Kiến trúc và đồ cổ Việt phải theo mẫu thật, ưu tiên thời Lý và Trần với dấu riêng (rồng Lý thân trơn uốn khúc, nghê đá Trần, hoa sen Lý, bia rùa). Không dùng mẫu chung chung kiểu Trung Hoa.
- Tải ảnh Wikimedia: dùng bản thu nhỏ 960 px (`/thumb/.../960px-...`), không tải bản gốc. Gọi cách nhau vài giây; gặp lỗi 429 thì chờ lâu hơn rồi thử lại, không dồn lệnh.

## 3. Khối trắng (blockout)
- Dựng khối trắng, không màu, đúng tỷ lệ theo ảnh và số liệu. Có thể làm trang three.js xoay được để duyệt nhanh.
- Xuất ảnh so sánh ảnh thật với khối trắng ở cùng góc (ít nhất 3 đến 4 góc).
- Liệt kê phần đã khớp và phần còn lệch, rồi xin người dùng duyệt. Lặp lại, bổ sung ảnh góc khác khi cần.

## 3b. Bóc tách bộ tài nguyên (kit) dùng chung
- Khi khối trắng đã duyệt, bóc tách công trình thành các phần lặp lại được và đưa vào thư viện chung cho cả bản đồ.
- **Vật liệu:** gạch thành, đá ốp, vữa, gỗ sơn son thếp vàng, ngói lưu ly (vàng, xanh), ngói âm dương, khảm sành sứ, nền lát. Mỗi vật liệu ghi màu chuẩn (mã hex lấy mẫu từ nhiều ảnh thật dưới ánh sáng khác nhau), độ nhám, độ cũ/rêu mốc, kích thước viên lặp, ảnh tham chiếu.
- **Khối họa tiết lẻ:** đoạn tường thành, lỗ châu mai, góc pháo đài, cột và chân tảng, kẻ và bẩy, bờ nóc, đầu đao, con giống trên mái, lan can, ô cửa vuông, cửa vòm, bậc cấp, bình phong. Mỗi khối ghi kích thước chuẩn, điểm đặt (pivot), cách nối với khối bên cạnh.
- Lập bảng: khối/vật liệu nào dùng ở những module nào, để dựng một lần và dùng lại khắp bản đồ.
- Ưu tiên làm trước những phần xuất hiện nhiều nhất (ngói, tường, cột), vì chúng quyết định độ giống thật của toàn cảnh.
- Đối chiếu bảng màu kit với ảnh thật cùng góc trước khi phủ cho cả công trình.
- Tìm ảnh cận cảnh và tài liệu kỹ thuật trên mạng (Wikimedia Commons, bài nghiên cứu) cho từng vật liệu và chi tiết; ghi link nguồn, số liệu có nguồn và đánh dấu số ước tính.
- Mỗi vật liệu có hai bộ màu: còn mới và phong hoá. Mặc định dùng màu phong hoá thật của di tích, không dùng màu "sạch" kiểu render.
- Lấy mẫu màu ở vùng đủ sáng, tránh vùng bóng; lấy từ nhiều công trình cùng loại (ví dụ lăng tẩm) để ra dải màu thay vì một mã.
- Bổ sung thư viện hoạ tiết thành phần (H-xx), ví dụ: rồng mây, hồi văn, chữ Vạn, mây như ý, ngũ phúc, hoa sen, ô nhất thi nhất hoạ. Dùng làm mask trong UE5 rồi phủ ảnh scan thật.

### Bảng màu tham khảo cho kiến trúc cung đình Huế
- **Son thếp vàng:** son đỏ thẫm ngả nâu, giữa #94201a, trong bóng #5a1009 (tránh màu ngả cam). Vàng thếp từ #f1d16b đến #9d662e, dựng như kim loại.
- **Tường gạch đá:** xám đen loang, vệt mưa, địa y bạc; rêu mảng từ #353e26 đến #8c9a74.
- **Sân:** ô đá vuông khoảng 0,5 m, xám xanh nhạt, rêu ở mạch.
- **Ngói lưu ly sành:** chỉ tráng men khoảng 1/5 viên. Màu sạm mặc định: vàng #8f6642, xanh ngọc xỉn #5d7f6e; màu mới để so sánh: vàng #d4ad5e, xanh #3f6a50.

## 4. Phủ màu và họa tiết
- Chỉ làm khi khối đã duyệt. Chụp khối trắng ở góc cần làm ảnh nguồn.
- Trong Draw Things hoặc ComfyUI: dùng ControlNet (Canny, Depth) hoặc img2img 50 đến 60% từ khối trắng hoặc ảnh thật. Không dùng prompt chữ đơn thuần, vì AI sẽ bịa kiến trúc.
- Ảnh AI chỉ là concept và texture; đối chiếu lại ảnh thật. Kiểm giấy phép model nếu dùng thương mại.

## 5. Ráp vào tổng thể
- Đặt module theo tâm và góc xoay đã ghi ở bước 1, cùng gốc tọa độ và đơn vị.
- Kiểm chỗ nối giữa các module (tường, đường, hào), cao độ nền và mức chi tiết theo khoảng cách camera.
- Màn game Godot: tỉ lệ theo anh hùng cao 2,1 m. Trong vùng chơi chỉ đặt vật thấp (không che nhân vật và quái); công trình cao đặt quanh viền làm nền. Chạy bot kiểm không kẹt đường và giữ 60 fps.
- Cập nhật mặt bằng tổng thể với trạng thái từng module: chưa làm, khối trắng, đã duyệt, đã phủ màu, đã ráp.

## Nguyên tắc
- Ghi nguồn cho mọi con số; đánh dấu chỗ ước lượng.
- Mỗi bước kết thúc bằng một thứ người dùng xem được (bản đồ, danh mục, trang 3D, ảnh so sánh) và chờ duyệt.