---
paths:
  - "game/**/assets/**"
---
# Quy tắc tài nguyên (mô hình, hình, âm thanh)

- Tên file chữ thường không dấu, nối bằng gạch ngang (`thach-sanh-rig.glb`). Không dấu cách, không chữ hoa.
- Tướng: `assets/heroes/<ten>-rig.glb`, quay mặt về +Z, có clip tên chứa `idle`, `walk`, `run`, `attack`.
- Ngân sách bản game: khoảng 20 nghìn tam giác mỗi tướng, atlas 2048. File trên 50 MB bị hook chặn khi commit.
- Tài sản 3D phải qua ngưỡng của skill `dat-co-tich-danh-gia-ket-qua` (màu so với concept, bóng dáng, rig) TRƯỚC khi vào thư mục này.
- Commit file `.import` cùng tài nguyên. Không sửa tay `.import`.
- Thay một mô hình là thêm khoảng 10 MB vào lịch sử Git: chỉ commit bản đã duyệt, không commit bản thử.
- Hình và âm thanh tự tạo bằng công cụ trong `cong-cu/`; nguồn ngoài phải có giấy phép ghi rõ.
- Kiến trúc và đạo cụ theo nguyên bản Việt, ưu tiên Lý và Trần.
- Thêm hoặc thay tài nguyên xong: `bash .claude/scripts/kiem_tra.sh` rồi mở ảnh ra nhìn.
