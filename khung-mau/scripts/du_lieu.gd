extends RefCounted
## Mọi con số của game nằm ở đây. Code trong main.gd không viết cứng số cân bằng.

## Tướng. Chọn bằng tham số: -- --tuong=nhanh
const TUONG := {
	"mau": {"mau": 100.0, "toc": 5.0, "sat_thuong": 10.0, "hoi_chieu": 0.60, "mau_ao": Color(0.80, 0.25, 0.20)},
	"nhanh": {"mau": 70.0, "toc": 6.5, "sat_thuong": 7.0, "hoi_chieu": 0.40, "mau_ao": Color(0.20, 0.45, 0.80)},
}

## Quái: máu, tốc chạy, sát thương mỗi giây khi chạm, thóc rơi, cỡ, màu.
const QUAI := {
	"be": {"mau": 12.0, "toc": 2.6, "sat_thuong": 8.0, "thoc": 1, "co": 0.45, "mau_sac": Color(0.35, 0.60, 0.65)},
	"trau": {"mau": 45.0, "toc": 1.7, "sat_thuong": 14.0, "thoc": 3, "co": 0.75, "mau_sac": Color(0.55, 0.40, 0.25)},
}

## Màn: thời lượng (giây) và các đợt quái. Chọn bằng: -- --man=1-2
## Mỗi đợt: từ giây nào, quái gì, bao nhiêu con mỗi giây.
const MAN := {
	"1-1": {"thoi_luong": 60.0, "dot": [
		{"tu": 0.0, "quai": "be", "moi_giay": 1.2},
		{"tu": 20.0, "quai": "trau", "moi_giay": 0.3},
		{"tu": 40.0, "quai": "be", "moi_giay": 1.5},
	]},
	"1-2": {"thoi_luong": 90.0, "dot": [
		{"tu": 0.0, "quai": "be", "moi_giay": 1.8},
		{"tu": 15.0, "quai": "trau", "moi_giay": 0.5},
		{"tu": 60.0, "quai": "trau", "moi_giay": 0.6},
	]},
}

## Thẻ lên cấp. "nhan": nhân chỉ số; "cong": cộng chỉ số. Tên và mô tả là khoá trong ngon_ngu/chu.csv.
const THE := [
	{"id": "sat_thuong", "ten": "THE_SAT_THUONG", "mo_ta": "THE_SAT_THUONG_MT", "nhan": {"sat_thuong": 1.25}},
	{"id": "hoi_chieu", "ten": "THE_HOI_CHIEU", "mo_ta": "THE_HOI_CHIEU_MT", "nhan": {"hoi_chieu": 0.85}},
	{"id": "toc", "ten": "THE_TOC", "mo_ta": "THE_TOC_MT", "nhan": {"toc": 1.12}},
	{"id": "mau", "ten": "THE_MAU", "mo_ta": "THE_MAU_MT", "cong": {"mau_toi_da": 25.0}},
	{"id": "hut", "ten": "THE_HUT", "mo_ta": "THE_HUT_MT", "nhan": {"tam_hut": 1.4}},
	{"id": "them_dan", "ten": "THE_THEM_DAN", "mo_ta": "THE_THEM_DAN_MT", "cong": {"so_dan": 1.0}},
]

const BAN_KINH_SAN := 14.0       # sân tròn, tướng không ra khỏi
const TOC_DAN := 16.0
const TAM_DANH := 9.0            # quái trong tầm này mới bị nhắm
const TAM_HUT := 2.2             # thóc trong tầm này bay về tướng
const TRAN_QUAI := 120           # số quái tối đa trên sân


## Thóc cần để lên cấp tiếp theo.
static func thoc_can(cap: int) -> int:
	return 4 + cap * 3
