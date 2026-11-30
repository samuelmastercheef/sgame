---
name: "dat-co-tich-phim-tieng-dong"
description: "Tiếng động (foley, SFX) cho phim và game Đất Cổ Tích: nước, tre, gỗ, đồng, bước chân, đòn đánh, gốm vỡ; tổng hợp vật lý hoặc nguồn có giấy phép, khớp hình từng khung."
---

# Tiếng động phim Đất Cổ Tích

Tiếng động là âm thanh gắn với một hành động thấy trên hình: mái chèo nhúng nước, gõ tre, bước chân trên đất, áo phất, đòn đánh, gốm vỡ. Luật chung xem `dat-co-tich-quy-tac-chung`; khung quy trình phim xem `dat-co-tich-dung-phim-3d`.

## 1. Nguyên tắc
- Mỗi hành động trên hình có một tiếng, đúng khung. Lệch quá 2 khung (24 fps) là thấy.
- Tiếng phải giống vật thật (nước, tre, gỗ lim, đồng, gốm, rơm). Không dùng nhiễu trắng lọc: nghe như tiếng xì.
- Vật chibi vẫn nghe như vật thật, chỉ nhẹ và tròn hơn một chút; không dùng tiếng hoạt hình "boing" trừ cảnh hài ở Làng Cổ Tích.
- Không máu: kẻ ác thua thì nghe tiếng gốm nứt, vỡ, hoá đá.

## 2. Bảng chấm tiếng (spotting)
Trước khi làm, lập `am/tieng-dong.json` từ bảng phân cảnh: mỗi dòng có `khung`, `vat`, `hanh_dong`, `vat_lieu`, `luc` (nhẹ/vừa/mạnh), `vi_tri` (trái/phải, gần/xa). Lấy khung từ animation Blender (marker hoặc keyframe chạm), không đoán bằng mắt.

## 3. Cách tạo tiếng
**Tổng hợp vật lý (ưu tiên, không vướng bản quyền)**: code ở `phim-thu/code/tron_am2.py`.
- Nước: bọt khí Minnaert, tần số f ≈ 3,26 / r (r tính bằng m), tắt dần nhanh, tần số trượt lên. Nhát chèo = loạt bọt khí + tiếng kéo + vài giọt khi nhấc mái.
- Gỗ, tre: cộng hưởng tắt nhanh (vài mode tần số, tre có mode cao và rỗng hơn gỗ).
- Đồng (trống, chiêng): nhiều mode không hài, tắt chậm, có tiếng đập ban đầu.
- Gốm vỡ: tiếng nứt ngắn + nhiều mảnh nhỏ rơi rải rác.
- Lửa: tiếng lách tách ngẫu nhiên + nền ù trầm.

**Nguồn ngoài**: Wikimedia Commons, Freesound (chỉ CC0 hoặc CC BY, ghi tác giả). API dễ bị chặn tần suất: mỗi lần gọi cách nhau vài giây. Lưu nguồn và giấy phép vào `am/nguon.json`.

## 4. Trộn tiếng động
- Đặt vị trí trái/phải theo vật trên hình; xa thì nhỏ và lọc bớt cao tần.
- Khi có lời thoại: tiếng động không đè lời, hạ khoảng 3–6 dB lúc nói.
- Cảnh đêm yên: tiếng động chính to hơn nền khoảng 25–30 dB.
- Xem phổ cả đoạn: không được có nền xì giữa các tiếng.

## 5. Game
- Tiếng ngắn, có 3–5 biến thể mỗi loại (đổi cao độ ±5%, đổi âm lượng) để không lặp.
- Giới hạn tần suất phát (`am_thanh.gd`), tránh 50 tiếng trúng đòn cùng lúc.
- Tiếng phép và lên cấp dùng nhạc cụ Việt (trống đồng, mõ, cồng), tổng hợp bằng `cong-cu/tao_am_thanh.py`.

## 6. Học thêm (mỗi lần dùng)
- Khi tiếng chưa giống thật, tìm trên internet: kỹ thuật foley cho vật liệu đó, tổng hợp âm thanh theo vật lý (procedural audio), bài phân tích âm thanh phim hoạt hình.
- Ưu tiên nguồn: bài nghiên cứu, sách procedural audio, bài của sound designer có tên tuổi, thư viện CC0.
- Thử trên 1 tiếng, cho người dùng nghe trước/sau. Tốt hơn thì đề xuất cập nhật skill này (propose_skills, kind=improvement), ghi link nguồn.

## Bài học
- 27/11 phim ch.22 v1: tiếng chèo làm từ nhiễu lọc bị chê ồn, không giống nước. Sửa bằng tổng hợp bọt khí Minnaert.