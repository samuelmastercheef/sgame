---
name: "dat-co-tich-chi-muc-kho"
description: "Tra và cập nhật chỉ mục 8 kho tài nguyên Đất Cổ Tích (nhân vật, giọng, bối cảnh, đạo cụ, chuyển động, hiệu ứng, âm thanh, cốt truyện). Dùng trước mọi việc đối chiếu thiết kế, màu, giọng, luật, và khi thêm tài sản mới."
---

# Chỉ mục kho tài nguyên Đất Cổ Tích

Chỉ mục là nguồn đối chiếu chuẩn của dự án. Nó không chứa file, chỉ TRỎ tới file đang có. Không di chuyển hay xoá file gốc để "gom kho" khi người dùng chưa đồng ý.

## Vị trí
- Chỉ mục: Mac `~/Downloads/ClaudeCode/kho-chi-muc/chi-muc.json` (bản sao thư mục chung dự án `kho-chi-muc/`).
- Kèm kết quả kiểm tra: `chi-muc-kiem-tra.json` (dung lượng, ngày sửa từng file).
- Trang tra cứu: (tài liệu nội bộ của dự án) (nguồn HTML `kho-chi-muc/chi-muc-kho.html`).
- Script: `lap_chi_muc.py` (sinh lại JSON), `kiem_tra_chi_muc.py` (kiểm đường dẫn), `_quet/tat-ca.json` (bản quét toàn bộ file).
- `ho-so-nhan-vat.json` (sinh bằng `ho_so_nhan_vat.py`): mỗi nhân vật một hồ sơ gồm hệ, vai, nội tại, kỹ năng (lấy từ `tram-trung-godot/scripts/hero_data.gd`, nguồn thắng), ngoại hình (cấu hình nhân vật), prompt concept, giọng, concept chuẩn, model chuẩn, model game hiện tại.
- `preset-render.json` (sinh bằng `xuat_preset_render.py` từ `xuong-nhan-vat/scripts/mau_render.py`): preset render chuẩn màu dùng chung cho mọi cảnh.
- Từ bản 1.1 có thêm kho `tp` (trang phục Việt cổ), sinh từ `trang-phuc/tp-bo-suu-tap.json`.

## Cấu trúc
Gốc đường dẫn: `mac:` = ~/Downloads/ClaudeCode/, `cit:` = ~/CitVoiceStudio/, `pf:` = thư mục chung dự án, `(tài liệu nội bộ của dự án)...` = trang duyệt.

8 kho, id mục `<kho>-<loai>-<ten>` (chữ thường, không dấu):
| Mã | Kho | Có gì |
|---|---|---|
| nv | Nhân vật 3D | concept chuẩn màu, Tripo gốc, tách phần, bản game/phim, rig, chân dung, thẻ bài, mã giọng |
| gi | Giọng nói | giọng CIT, tốc độ, trạng thái; mẫu giọng phái sinh |
| bc | Bối cảnh, kiến trúc di tích | concept chốt, Tripo goc/sach/game/phim, làng ghép, màn chơi |
| dc | Đạo cụ, vũ khí | đạo cụ di tích, vũ khí riêng từng tướng, thẻ bài 2D |
| dt | Chuyển động | thư viện clip, nhép môi, biểu cảm |
| hu | Hiệu ứng + preset render | VFX game/phim, shader, preset màu, đo màu concept |
| am | Âm thanh | SFX, nhạc, âm nền, trộn âm |
| ct | Cốt truyện, thế giới | kinh thư, tiểu thuyết, hồ sơ, kịch bản, kênh |

Mỗi kho có `nguon_chuan` (nguồn để đối chiếu), `muc` và `thieu` (phần còn thiếu). Đầu file có `luat_doi_chieu` (luật chung đã chốt). Trạng thái hợp lệ: chinh-thuc, thu-nghiem, tam, cho-duyet, de-xuat, tham-khao, ban-cu, ngung.

## Khi đối chiếu (kiểm tra nhất quán)
1. Đọc `chi-muc.json`, tìm mục theo id hoặc tên.
2. Lấy file chuẩn: nhân vật so với `concept_chuan_mau`; công trình so với `concept_chot`; giọng theo `giong_cit` + `toc_do` của mục `gi-*`; luật theo `luat_doi_chieu` và `luat` của mục.
3. Chỉ coi là chuẩn khi trạng thái `chinh-thuc`. Mục `de-xuat`, `cho-duyet`, `thu-nghiem` phải nói rõ là chưa chốt.
4. Nếu chỉ mục và skill khác nhau: lời người dùng > skill dat-co-tich-quy-tac-chung > chỉ mục. Phát hiện lệch thì sửa chỉ mục.

## Khi thêm hoặc đổi tài sản
0. Nhiều luồng cùng sửa chỉ mục: luôn lấy `lap_chi_muc.py` và `chi-muc-kho.html` MỚI NHẤT trên Mac trước khi sửa (stage về cloud), sửa bằng thay chuỗi, không viết lại cả file. Sao lưu `chi-muc.json.bak-<lý do>` trước khi chạy lại.
   Thứ tự chạy trên Mac (trong `kho-chi-muc/`): `python3 xuat_preset_render.py` → `python3 lap_chi_muc.py` → `python3 ho_so_nhan_vat.py` → `python3 kiem_tra_chi_muc.py`.
   Bản sửa màu đã chọn của 12 tướng được đọc tự động từ `xuong-nhan-vat/thu/mau/ket-qua-v3.txt`, `ket-qua-v4.txt` (dòng có `GLB=`; v4 đè v3).
1. Thêm hoặc sửa mục trong kho đúng mã (sửa `lap_chi_muc.py` rồi chạy, hoặc sửa thẳng JSON). Ghi trạng thái, đường dẫn theo gốc `mac:`/`cit:`/`pf:`, và gạch khỏi `thieu` nếu đã bù.
2. Chạy trên Mac: `cd ~/Downloads/ClaudeCode/kho-chi-muc && python3 kiem_tra_chi_muc.py`. Phải ra `hỏng 0`. Đường dẫn `pf:` kiểm ở cloud (trên Mac nó báo bỏ qua).
3. Ghép kết quả kiểm vào trang: lấy `chi-muc-kho.html` hiện tại làm khung, thay nội dung khối `<script id="du-lieu" type="application/json">…</script>` bằng `chi-muc-kiem-tra.json` (đã gộp phần `pf:` kiểm ở cloud, thay `</` bằng `<\/`), rồi publish lại cùng artifact (đọc artifact trước nếu luồng khác vừa publish).
4. Đưa file từ cloud sang Mac: ghi vào thư mục chung, chờ ~12 giây, device_commit_files, rồi so md5 trên Mac (tránh đẩy bản cũ).

## Lưu ý
- Chạy `kiem_tra_chi_muc.py` trên Mac ghi đè `chi-muc-kiem-tra.json` bằng bản thiếu phần `pf:`; giữ bản đã gộp cloud nếu cần trang đầy đủ.
- Kho Bộ gốc công khai (GitHub Releases, CC BY) dùng cùng id và nhóm; khi phát hành chỉ đóng gói mục `chinh-thuc`.
- Rà lại toàn bộ (quét file mới chưa vào chỉ mục): chạy lại bước quét `_quet/tat-ca.json` rồi so với các đường dẫn trong chỉ mục.