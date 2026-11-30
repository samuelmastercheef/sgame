---
name: "di-tich-viet-kho-mo"
description: "Quản lý kho mở Di Tích Việt cho cộng đồng: cấu trúc repo, giấy phép CC BY 4.0 + MIT, kiểm tra, nhận đóng góp và phát hành qua GitHub Releases + Zenodo. Dùng khi đẩy kho, duyệt gói mới, ra bản phát hành."
---

# Kho mở Di Tích Việt

Nguồn chính: Mac `~/Downloads/ClaudeCode/di-tich-viet/` (bản sao thư mục chung dự án `di-tich-viet/`). Tài liệu thiết kế: (tài liệu nội bộ của dự án)

## Cấu trúc (giữ nguyên)
| Thư mục | Nội dung | Giấy phép |
|---|---|---|
| du-lieu/danh-sach.geojson | mọi di tích (điểm), kể cả chưa có màn | CC BY 4.0 |
| du-lieu/thoi-ky.json | 5 vành trống đồng | CC BY 4.0 |
| di-tich/<id>/ | di-tich.json, ban-do.json, NGUON.md, xem-truoc.jpg, mo-hinh/*.glb | CC BY 4.0 |
| addons/di_tich_viet/, cong-cu/, schema/, test/ | plugin + công cụ | MIT |
| du-lieu/osm/ (nếu có) | hình học từ OpenStreetMap | ODbL |

## Vì sao mô hình này (giải thích khi được hỏi)
- GitHub công khai: miễn phí, đóng góp bằng pull request, JSON so được từng dòng, GeoJSON hiện thành bản đồ ngay trên GitHub.
- File lớn (glb, zip gói game) ở GitHub Releases: mỗi tệp tới 2 GB, không tốn hạn mức Git LFS (bản miễn phí chỉ 1 GB lưu + 1 GB tải/tháng). Không bật LFS.
- Zenodo nối với repo: mỗi Release có bản lưu trữ + DOI để trích dẫn.
- CC BY 4.0 (không SA) vì Trăm Trứng là game thương mại; khớp kho Bộ gốc công khai (CC BY).
- Ảnh tham chiếu bên thứ ba chỉ ghi link.

## Duyệt một gói đóng góp
1. `python3 cong-cu/kiem_tra.py` → phải `lỗi 0`; cảnh báo thiếu glb chấp nhận được (game dựng bằng code).
2. Mở NGUON.md: mọi số có nguồn hoặc ghi ước lượng. Ảnh trong gói chỉ là ảnh tự làm (xem trước, texture tự vẽ).
3. Chụp màn bằng `test/chup_di_tich.tscn`, xem 5 góc: công trình cao không che vùng chơi, không gì nằm giữa đường đi.
4. Kiểm kiến trúc theo mẫu thật Việt Nam, không mẫu chung chung kiểu Trung Hoa.
5. Gói mới vào game với trạng thái thu-nghiem; chinh-thuc sau khi người dùng duyệt.

## Phát hành
1. `python3 cong-cu/kiem_tra.py --sinh` (sinh lại danh-sach.geojson), lỗi 0.
2. Tăng `version` trong `addons/di_tich_viet/plugin.cfg`, ghi thay đổi vào README.
3. Đóng gói mỗi di tích thành `<id>.zip` với đường dẫn bên trong `di-tich/<id>/...` (để plugin mount vào res://di-tich/<id>/), glb nén bằng `cong-cu/gltfpack` có sẵn trên Mac (meshopt).
4. Tạo tag + GitHub Release, đính kèm các zip. Zenodo tự lấy bản.
5. Phiên Cloud không tạo được repo GitHub: nhờ người dùng tạo repo `di-tich-viet` rồi thêm vào phiên bằng add_repo, sau đó đẩy nhánh + mở PR nháp.

## Lưu ý
- Chỉ đóng gói mục chinh-thuc vào bản phát hành ổn định; thu-nghiem vào bản thử.
- Đường dẫn trong chỉ mục Đất Cổ Tích dùng gốc `mac:di-tich-viet/...`.