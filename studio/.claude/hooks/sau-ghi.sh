#!/bin/bash
# Hook PostToolUse (Write/Edit): nhắc, không chặn. Lời nhắc đi vào ngữ cảnh qua additionalContext.
#  - file trong assets/: kiểm tên và kích thước
#  - file trong .claude/ (skill, quy tắc, vai, hook): nhắc cập nhật skill tài khoản liên quan
DAU_VAO="$(head -c 65536)"
F="$(printf '%s' "$DAU_VAO" | sed -n 's/.*"file_path"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -1)"
[ -z "$F" ] && exit 0
NHAC=""
case "$F" in
  */assets/*)
    B="$(basename "$F")"
    case "$B" in *[A-Z\ ]*) NHAC="$NHAC Tên tài nguyên nên chữ thường, không dấu cách: $B.";; esac
    if [ -f "$F" ]; then KB=$(du -k "$F" | cut -f1); [ "$KB" -gt 20480 ] && NHAC="$NHAC File nặng $((KB/1024)) MB; trên 50 MB sẽ bị chặn khi commit."; fi
    NHAC="$NHAC Thêm hoặc thay tài nguyên xong thì chạy /kiem-tra và mở ảnh ra nhìn.";;
  */.claude/skills/*|*/.claude/rules/*|*/.claude/agents/*|*/.claude/hooks/*)
    NHAC="Vừa sửa quy trình của studio. Nếu cách xử lý này cũng áp cho skill tài khoản (dat-co-tich-*, tram-trung-steam, di-tich-viet-*), đề xuất cập nhật skill đó bằng propose_skills.";;
esac
[ -z "$NHAC" ] && exit 0
NHAC="$(printf '%s' "$NHAC" | sed 's/\\/\\\\/g; s/"/\\"/g')"
printf '{"hookSpecificOutput":{"hookEventName":"PostToolUse","additionalContext":"Nhắc của studio:%s"}}\n' "$NHAC"
exit 0
