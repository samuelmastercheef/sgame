---
paths:
  - "**/*.tscn"
  - "**/*.tres"
  - "**/*.uid"
  - "**/*.import"
---
# Quy tắc file cảnh và tài nguyên Godot

Trình biên tập Godot viết các file này. Sửa tay sai có thể làm cảnh không nạp được hoặc mất tham chiếu
mà không báo lỗi.

- Không đổi giá trị `format=` ở đầu `[gd_scene]` hay `[gd_resource]`.
- Không dùng lại `id`: mỗi `[ext_resource]` và `[sub_resource]` có id riêng trong file.
- Không chép một khối node kèm `unique_id=`; bỏ dòng đó ở bản chép.
- Không bịa `uid://`. Tham chiếu mới thì bỏ `uid=` và để `godot --headless --path . --import` tự gán.
- Không sửa hay xóa file `.uid`; commit nó cùng script. Đổi tên script ngoài trình biên tập thì đổi tên `.uid` theo.
- Không sửa tay file `.import`; muốn đổi cách nhập thì đổi trong trình biên tập rồi commit.
- Sau khi sửa tay: chạy `bash .claude/scripts/kiem_tra.sh` và xem cảnh đó có nạp không lỗi.

(Phần này theo quy tắc `scene-files` của Claude Code Game Studios, giấy phép MIT, xem `THAM-KHAO.md`.)
