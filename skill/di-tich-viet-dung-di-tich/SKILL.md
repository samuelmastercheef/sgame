---
name: "di-tich-viet-dung-di-tich"
description: "Dựng một di tích, công trình lịch sử Việt Nam thành gói Di Tích Việt (hồ sơ, sổ module, màn chơi game) theo quy trình khối trắng → kit → phủ màu → ráp. Dùng khi thêm di tích mới vào bản đồ trống đồng."
---

# Dựng một gói di tích (Di Tích Việt)

Kết quả: thư mục `di-tich/<tinh>-<ten>/` trong kho Di Tích Việt (Mac `~/Downloads/ClaudeCode/di-tich-viet/`, bản sao thư mục chung dự án `di-tich-viet/`), chạy được trong game qua plugin. Mẫu chuẩn: `di-tich/hue-ngo-mon/`.
Chi tiết từng bước dựng (ảnh tham chiếu, kit, màu cung đình Huế, Draw Things) xem skill `dung-module-ban-do-3d`; skill này nói thứ tự, định dạng và chỗ đặt.

## 0. Chọn và khai báo
- id = `<tinh>-<ten>` chữ thường không dấu (hue-ngo-mon, ha-noi-van-mieu). Kiểm `du-lieu/danh-sach.geojson` xem đã có điểm 'de-xuat' chưa; có thì dùng đúng id đó.
- Thời kỳ là một trong 5 vành: van-lang, thien-nien-ky-1, ly-tran-ho, le-mac-tay-son, nguyen. Theo năm xây công trình còn thấy, không theo năm lập di tích.
- Tọa độ [kinh độ, vĩ độ] WGS84 lấy từ OpenStreetMap, ghi `toa_do_tin`. Không lấy từ Google.

## 1. Hồ sơ `di-tich.json`
- Bắt buộc: id, ten, ten_ngan (≤ 12 ký tự, hiện dưới hạt trên trống), toa_do, thoi_ky, trang_thai (de-xuat → khoi-trang → thu-nghiem → chinh-thuc), giay_phep (CC-BY-4.0), nguon[] (tên, url, giấy phép, dùng cho gì).
- module[]: mã + tên + trạng thái (chua-lam, khoi-trang, da-duyet, da-phu-mau, da-rap). kit[]: mã V-xx, T-/C-/G-/M-/N-xx, H-xx dùng lại từ kit Ngọ Môn, thêm mã mới khi cần.
- `NGUON.md`: bảng số liệu · giá trị · nguồn · tin cậy. Số ước lượng ghi rõ.

## 2. Mặt bằng và mã module
Theo bước 1 của `dung-module-ban-do-3d`: gốc O, mét, nhóm + mã, khung dài × rộng × cao, tâm, góc xoay, mức chi tiết.

## 3. Ảnh tham chiếu
Wikimedia Commons trước (qua trình duyệt trên máy, cloud bị chặn), đủ góc. Chỉ ghi link + giấy phép vào hồ sơ, KHÔNG chép ảnh vào kho (ảnh BY-SA sẽ kéo cả kho sang SA). Kiến trúc theo mẫu thật Việt Nam.

## 4. Khối trắng → duyệt → kit → phủ màu
Làm đúng bước 3, 3b, 4 của `dung-module-ban-do-3d`, mỗi bước chờ người dùng duyệt ảnh so sánh. Màu mặc định là màu phong hoá.

## 5. Sổ module màn chơi `ban-do.json`
- Cùng định dạng `ban-do/<ch>-<n>.json` của Trăm Trứng, thêm khoá `"di_tich": "<id>"` để game dùng `ban_do_di_tich.gd`.
- Tọa độ mét TRONG GAME: O = tâm sân chơi, +X đông, −Z bắc. Tướng cao 2,1 m. `san_choi` khoảng 50 × 37 m.
- Vùng chơi chỉ đặt đồ thấp (`vat_can`: chau_canh, den_da, hop). Công trình cao đặt quanh viền phía bắc làm nền, thu nhỏ bằng `ti_le_cong_trinh` (Ngọ Môn 0,6). Không đặt công trình cao ở phía nam (camera nhìn từ nam lên).
- Công trình chính dùng `kieu: glb` + `tep: mo-hinh/<ten>.glb` + `du_phong: <kieu dựng bằng code>`; chưa có glb thì game dựng bằng code.
- `tran`: chuong_quai 1–3, do_kho, thoi_gian, trum. `mo_canh`: {tu, nhin} cho cảnh mở màn thấy công trình.
- Kieu chưa có trong plugin → thêm theo skill `di-tich-viet-plugin-godot`.

## 6. Chụp kiểm và kiểm tra
- Chụp: `Godot --path <game> res://addons/di_tich_viet/test/chup_di_tich.tscn -- --di-tich=<id> --ra=<thư mục>` (5 góc + người mẫu 2,1 m). Trên cloud dùng Godot 4.7.2 Linux + xvfb-run (xem skill plugin).
- Ảnh xem trước 640×320 JPG → `xem-truoc.jpg`.
- `python3 cong-cu/kiem_tra.py --sinh` phải ra `lỗi 0`.

## 7. Ghi lại
- Cập nhật trạng thái module trong hồ sơ.
- Ghi mục `bc-*` vào chỉ mục kho (skill `dat-co-tich-chi-muc-kho`) trỏ tới gói.
- Chép sang Mac: ghi vào thư mục chung, chờ ~12 giây, device_commit_files, so md5.

## Nguyên tắc
- Mỗi bước kết thúc bằng thứ người dùng xem được và chờ duyệt.
- Mọi con số có nguồn; chỗ ước lượng ghi rõ.
- Không trích xuất Google 3D Tiles, ảnh vệ tinh Google.