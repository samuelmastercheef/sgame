---
name: kiem-tra
description: Chạy game Trăm Trứng và kiểm (nhập, biên dịch, dữ liệu, bot chơi một màn, ảnh, fps) trước khi báo xong. Dùng sau mỗi thay đổi code, cảnh, dữ liệu hoặc tài nguyên của game.
---
# /kiem-tra

Việc kiểm thử dùng model rẻ (Fable trước, hết thì Haiku). Nếu đang ở model đắt, giao bước này cho vai kiểm thử.

1. Chạy `bash .claude/scripts/kiem_tra.sh` (thêm `--man=2-4` để đổi màn; `--nhanh` khi chỉ sửa dữ liệu hay tài liệu).
2. Đọc bảng kết quả. Mỗi bước là ĐẠT, KHÔNG ĐẠT hoặc CHƯA ĐÁNH GIÁ.
3. **Mở ảnh ra nhìn** trong `san-xuat/bang-chung/<ngày-giờ>/tran-*.png`. Script chỉ đếm ảnh, không biết ảnh đúng hay sai.
   Nhìn: nhân vật đứng thẳng và đúng tỉ lệ, chữ không tràn, HUD đủ, không có vật màu hồng tím (thiếu chất liệu), ngôn ngữ đúng.
4. KHÔNG ĐẠT: sửa rồi chỉ chạy lại bước hỏng. Không sửa ngưỡng hay bỏ bước để cho qua.
5. Báo cáo đúng ba nhóm: cái gì đạt, cái gì không đạt, cái gì chưa đánh giá và vì sao. Không gộp CHƯA ĐÁNH GIÁ vào ĐẠT.

Lưu ý đã biết:
- Trên máy đám mây game dựng hình bằng CPU (llvmpipe), fps khoảng 2 là bình thường và được ghi CHƯA ĐÁNH GIÁ. Fps chỉ chấm trên Mac.
- Trên Mac (M1 Pro, đo 30/11/2026): fps=98 ở màn 1-1, cả 7 bước đạt. Cùng dòng `[tai]` ghi `xu_ly_tb` khoảng 114 ms, không khớp với fps; chưa rõ số nào đo gì khi bot tua nhanh `--toc=4`, nên coi fps từ bot là số tham khảo và đo lại ở tốc độ 1 trước khi kết luận về hiệu năng.
- Trên máy đám mây tướng có thể hiện sát mép màn hình trong ảnh; trên Mac tướng ở gần giữa. Lệch khung chỉ kết luận từ ảnh chụp trên Mac.
- macOS không có lệnh `timeout`; script dùng `perl` để giới hạn thời gian.
- Trên Linux không có màn hình, script tự dùng `xvfb-run`.
- 165 dòng "UVs are required to generate tangents" khi nhập là cảnh báo của mô hình GLB, không phải lỗi script.
- Kiểm bố cục nhiều cỡ màn hình: `game/tram-trung/cong-cu/chay_ma_tran.sh` (nặng, chỉ chạy khi sửa giao diện).
- Tài sản 3D mới (GLB, màu, rig) chấm theo ngưỡng của skill `dat-co-tich-danh-gia-ket-qua` trước khi vào game.
