extends RefCounted
## Cấu hình Steam của Trăm Trứng Phiêu Lưu. CHỈ CÓ DỮ LIỆU, không có lệnh Steam.
## Sửa ở đây khi đổi App ID, thêm thành tựu, thêm chỉ số. Tên API (id) phải trùng với
## tên đã khai trong Steamworks > Stats & Achievements.

## App ID do Steamworks cấp. 480 = Spacewar (app thử của Valve,
## ai cũng dùng được để test). Đổi thành App ID thật khi có.
const APP_ID := 480

## Thành tựu: chỉ đọc từ bản lưu Luu.d, nên không phải chèn lệnh vào code trận đấu.
## loai:
##   "so"      : số ở khóa `khoa` (dạng "a/b") >= nguong
##   "dem"     : số phần tử của mảng/từ điển ở `khoa` >= nguong
##   "co"      : khóa `khoa` có giá trị true
##   "tuong_mo": số tướng đã mở >= nguong
##   "sao_tong": tổng sao mọi màn >= nguong
##   "du_the"  : sở hữu đủ mọi thẻ gốc
const THANH_TUU := [
	{"id": "TRUNG_NO_DAU_TIEN", "ten": "Quả trứng đầu tiên nở", "mo_ta": "Chơi xong trận đầu tiên.", "loai": "so", "khoa": "thong_ke/tran", "nguong": 1},
	{"id": "QUA_DAM_NGU_TINH", "ten": "Dẹp yên Đầm Ngư Tinh", "mo_ta": "Thắng màn 1-10.", "loai": "co", "khoa": "da_thang/1_10"},
	{"id": "QUA_RUNG_MOC_TINH", "ten": "Xuyên Rừng Mộc Tinh", "mo_ta": "Thắng màn 2-10.", "loai": "co", "khoa": "da_thang/2_10"},
	# ... thêm thành tựu của game bạn ở đây
]

## Chỉ số (Stats) gửi lên Steam, kiểu INT. Khai cùng tên trong Steamworks.
## "khoa" như trên; "sao_tong" và "tuong_mo" là giá trị tính.
const CHI_SO := [
	{"id": "so_tran", "khoa": "thong_ke/tran"},
	{"id": "so_quai", "khoa": "thong_ke/quai"},
	{"id": "vo_tan_giay", "khoa": "vo_tan_best"},
	{"id": "tong_sao", "khoa": "sao_tong"},
	{"id": "so_tuong", "khoa": "tuong_mo"},
	{"id": "trong_dong_cao_nhat", "khoa": "choi_them/td_thang"},
	{"id": "bac_thong_thao", "khoa": "choi_them/tt_tong_bac"},
]

## Rich Presence: dòng trạng thái bạn bè thấy trên Steam ("Đang ở màn 2-7").
## Chuỗi thật nằm trong file rich_presence.vdf, tải lên Steamworks > Rich Presence.
const RP_SANH := "#TrangThai_Sanh"
const RP_CHUONG := "#TrangThai_Chuong"
const RP_VO_TAN := "#TrangThai_VoTan"
const RP_MINI := "#TrangThai_Mini"
const RP_BAN_DO := "#TrangThai_BanDo"

## DLC (để trống nếu game không có DLC).
## Ví dụ nếu sau này bán gói trang phục: {"trang_phuc_tet": 1234560}
const DLC := {}
