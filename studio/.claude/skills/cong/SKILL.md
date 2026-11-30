---
name: cong
description: Chấm một cổng mốc của Trăm Trứng (cổng 1 ngày 31/3/2027, cổng 2 ngày 30/6/2027) với ba kết quả đạt, không đạt, chưa đánh giá. Dùng khi người dùng hỏi đã qua mốc chưa, hoặc trước khi chuyển giai đoạn.
---
# /cong

1. `bash .claude/scripts/cong.sh cong_1` (đủ 12 tướng, khoảng 15 phút trên máy đám mây; thử nhanh: `--tuong=giong,au_co`).
   Tiêu chí lấy từ `studio.yaml`, mục `cong`. Chạy bot là việc kiểm thử: dùng model rẻ.
2. Mở ảnh từng tướng trong `san-xuat/cong/<lần chấm>/` ra nhìn: tướng đứng thẳng, đúng mô hình, đòn đánh có hiệu ứng. Nhìn xong ghi vào `san-xuat/cong/cong_1-xac-nhan.txt` một dòng `anh_da_nhin: dat <ngày, ai nhìn, ghi chú>` hoặc `anh_da_nhin: khong <lý do>`.
3. Ba tiêu chí chỉ người hoặc máy thật chấm được cũng ghi vào file đó: `anh_da_nhin`, `fps_tren_mac`, `nguoi_choi_thu`. Chưa ai ghi thì là CHƯA ĐÁNH GIÁ. Không ghi `dat` thay người dùng cho `nguoi_choi_thu`.
4. Tổng chỉ ĐẠT khi mọi tiêu chí đạt. Còn CHƯA ĐÁNH GIÁ thì chưa qua cổng, và báo cáo phải nêu ai cần làm gì để chấm được.
5. Qua hay không qua cổng là quyết định của người dùng; kết quả chấm là căn cứ. Đổi tiêu chí trong `studio.yaml` là đổi phạm vi: hỏi người dùng.
