#!/bin/bash
# Hook PreToolUse (Bash): cảnh báo trước lệnh đẩy ra ngoài. Chặn (thoát 2) lệnh tải bản lên Steam và push thẳng nhánh main;
# người dùng muốn làm thì tự chạy hoặc nói rõ trong phiên.
DAU_VAO="$(head -c 65536)"
case "$DAU_VAO" in
  *steamcmd*run_app_build*|*'butler push'*) echo "Chặn: lệnh tải bản dựng ra ngoài không đảo ngược được. In lệnh cho người dùng và hỏi trước (xem /phat-hanh)." >&2; exit 2;;
  *'git push'*' main'*|*'git push'*':main'*) echo "Chặn: đẩy thẳng lên main. Đẩy nhánh làm việc và mở pull request." >&2; exit 2;;
  *'git tag '*|*'gh release'*) echo "Lưu ý: tạo tag hoặc bản phát hành là bước ra ngoài; chỉ làm khi người dùng đã đồng ý." >&2; exit 0;;
esac
exit 0
