# Chỉ mục kho tài nguyên Đất Cổ Tích (bản 1.0, 28/11/2026)

Trang tra cứu: https://claude.ai/artifact/6KHSL1PFR7Gr3Quu66KfSY

Đây là NGUỒN ĐỐI CHIẾU CHUẨN. Mọi yêu cầu kiểm tra thiết kế, màu, giọng, luật thế giới tra `chi-muc.json` trước.
Không di chuyển file gốc: mỗi mục chỉ trỏ tới vị trí đang có.

## Gốc đường dẫn
- `mac:` = ~/Downloads/ClaudeCode/
- `cit:` = ~/CitVoiceStudio/
- `pf:`  = thư mục chung của dự án (/mnt/project-files/)

## 8 kho (id mục = `<kho>-<loai>-<ten>`, chữ thường không dấu)
| Mã | Kho | Nhóm Bộ gốc |
|---|---|---|
| nv | Nhân vật 3D | nv + bp (+ hv) |
| gi | Giọng nói | am (giọng) |
| bc | Bối cảnh, kiến trúc di tích | bc |
| dc | Đạo cụ, vũ khí | dc |
| dt | Chuyển động | dt |
| hu | Hiệu ứng + preset render | mới |
| am | Âm thanh (SFX, âm nền, nhạc) | am |
| ct | Cốt truyện, thế giới | mới |

Trạng thái: chinh-thuc, thu-nghiem, tam, cho-duyet, de-xuat, tham-khao, ban-cu, ngung.

## File
- `chi-muc.json`: chỉ mục (8 kho, mục, nguồn chuẩn, phần thiếu, luật đối chiếu).
- `chi-muc-kiem-tra.json`: chỉ mục + kết quả kiểm tra (dung lượng, ngày sửa từng file).
- `lap_chi_muc.py`: sinh lại chi-muc.json (sửa dữ liệu ở đây hoặc sửa thẳng JSON).
- `kiem_tra_chi_muc.py`: kiểm mọi đường dẫn còn tồn tại. Chạy trên Mac: `cd ~/Downloads/ClaudeCode/kho-chi-muc && python3 kiem_tra_chi_muc.py`.
- `_quet/tat-ca.json`: bản quét toàn bộ file tài sản ngày 28/11 (18.694 file).

## Thêm tài sản mới
1. Thêm một mục vào kho đúng mã, đặt id theo quy ước, ghi trạng thái và đường dẫn.
2. Chạy `kiem_tra_chi_muc.py`, sửa nếu có đường dẫn hỏng.
3. Cập nhật trang tra cứu (publish lại cùng artifact).
