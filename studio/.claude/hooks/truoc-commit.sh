#!/bin/bash
# Hook PreToolUse (Bash): chỉ làm việc khi lệnh là `git commit`. Chặn (thoát 2) khi file sắp commit
# có JSON hỏng, thư mục sao-luu-*, hoặc file vượt ngưỡng. Không kiểm được thì nói rõ, không im lặng.
DAU_VAO="$(head -c 65536)"
case "$DAU_VAO" in *'git commit'*|*'git -C'*commit*) ;; *) exit 0;; esac
GOC="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}"
cd "$GOC" 2>/dev/null || exit 0
MAX_MB=$(awk '$1=="tep_lon_nhat_mb:"{print $2;exit}' studio.yaml 2>/dev/null); MAX_MB=${MAX_MB:-50}
LOI=""
while IFS= read -r f; do
  [ -f "$f" ] || continue
  case "$f" in
    sao-luu-*|*/sao-luu-*) LOI="$LOI\n- thư mục sao lưu tay: $f (dùng commit và nhánh)";;
  esac
  KB=$(du -k "$f" | cut -f1)
  [ "$KB" -gt $((MAX_MB*1024)) ] && LOI="$LOI\n- file $((KB/1024)) MB vượt $MAX_MB MB: $f"
  case "$f" in
    *.json)
      if command -v python3 >/dev/null 2>&1; then
        python3 -c 'import json,sys;json.load(open(sys.argv[1],encoding="utf-8"))' "$f" 2>/dev/null || LOI="$LOI\n- JSON hỏng: $f"
      else echo "truoc-commit: CHƯA ĐÁNH GIÁ JSON (không có python3): $f" >&2; fi;;
  esac
done < <(git -c core.quotepath=off diff --cached --name-only --diff-filter=ACM 2>/dev/null)
if [ -n "$LOI" ]; then printf 'Chặn commit:%b\n' "$LOI" >&2; exit 2; fi
exit 0
