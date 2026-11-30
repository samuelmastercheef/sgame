extends Node
## Autoload "SteamTichHop": TOÀN BỘ phần Steam của Trăm Trứng nằm trong file này.
## Phần còn lại của game không gọi Steam trực tiếp, nên bản mobile/web chạy y như cũ.
##
## BẬT khi đủ cả 3 điều kiện:
##   1. Bản xuất có feature tag "steam" (export preset "Steam Windows/Mac/Linux"),
##      hoặc chạy thử với tham số `-- --steam`.
##   2. Project Settings > tram_trung/steam/bat = true (mặc định true; đặt false để tắt hẳn).
##   3. Thư viện GodotSteam (GDExtension) có mặt và Steam client đang chạy.
## Thiếu bất kỳ điều kiện nào: module im lặng, không lỗi, game chạy bình thường.
## Tắt tạm khi chạy: `-- --khong-steam`.
##
## Việc module tự làm (không cần sửa code game):
##   - Khởi tạo Steam, chạy callback mỗi khung hình.
##   - Thành tựu + chỉ số: đọc bản lưu Luu.d sau mỗi lần lưu (hoặc 5 giây một lần).
##   - Rich Presence: đoán trạng thái từ cảnh hiện tại + Luu.run.
##   - Overlay (Shift+Tab): tự tạm dừng trận khi mở, tự chạy lại khi đóng.
##   - Lưu đám mây: dùng Steam Auto-Cloud (khai trong Steamworks, xem README), không cần code.

signal san_sang                      ## Steam khởi tạo xong.
signal overlay_doi(dang_mo: bool)    ## Overlay Steam mở/đóng.
signal thanh_tuu_mo(id: String)      ## Vừa mở một thành tựu.

const Cfg = preload("res://steam/cau_hinh_steam.gd")
const TEP_THE := "res://scripts/game_data.gd"  # nơi có deck_ids() (50 thẻ gốc)
const CAI_DAT_BAT := "tram_trung/steam/bat"
const KHOANG_KIEM_TRA := 5.0      # giây, khi Luu chưa có tín hiệu da_luu
const KHOANG_GUI_TOI_THIEU := 60.0  # Steam giới hạn storeStats, gửi thưa thôi

var dang_bat := false   ## true khi Steam đã chạy được. Code khác chỉ nên đọc biến này.
var ly_do_tat := ""     ## Vì sao không bật (để ghi log / hiện ở màn cài đặt nếu muốn).

var _s: Object = null           # singleton "Steam" của GodotSteam
var _da_mo := {}                # thành tựu đã mở (bộ nhớ đệm)
var _chi_so_cu := {}
var _can_gui := false
var _lan_gui_cuoi := -1000.0
var _dem_kiem_tra := 0.0
var _bam_luu := ""              # dấu bản lưu lần kiểm tra trước
var _rp_cu := ""
var _dem_rp := 0.0
var _ta_dung_cay := false       # overlay đã tự pause cây cảnh


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS   # vẫn chạy callback khi game tạm dừng
	if not ProjectSettings.has_setting(CAI_DAT_BAT):
		ProjectSettings.set_setting(CAI_DAT_BAT, true)
	var args := OS.get_cmdline_user_args()
	if "--khong-steam" in args:
		_tat("tắt bằng --khong-steam")
		return
	if not bool(ProjectSettings.get_setting(CAI_DAT_BAT, true)):
		_tat("tắt trong Project Settings")
		return
	if not (OS.has_feature("steam") or "--steam" in args):
		_tat("bản xuất không có feature tag steam")
		return
	if not Engine.has_singleton("Steam"):
		_tat("thiếu thư viện GodotSteam")
		return
	_s = Engine.get_singleton("Steam")
	_khoi_tao()


func _tat(ly_do: String) -> void:
	ly_do_tat = ly_do
	dang_bat = false
	set_process(false)
	print_verbose("[Steam] không bật: ", ly_do)


func _khoi_tao() -> void:
	# GodotSteam 4.14+: steamInitEx(app_id, embed_callbacks) -> {status, verbal}. status 0 = OK.
	var kq = _goi("steamInitEx", [Cfg.APP_ID, false])
	if not (kq is Dictionary) or int(kq.get("status", 1)) != 0:
		var loi: String = str(kq.get("verbal", "")) if kq is Dictionary else "không gọi được steamInitEx"
		_tat("khởi tạo lỗi: " + loi)
		return
	dang_bat = true
	set_process(true)
	print("[Steam] đã bật cho ", _goi("getPersonaName", []))
	if _s.has_signal("overlay_toggled"):
		_s.connect("overlay_toggled", _khi_overlay)
	if "--steam-xoa-thanh-tuu" in OS.get_cmdline_user_args():
		_goi("resetAllStats", [true])   # chỉ để test: xóa hết thành tựu của tài khoản này
		_goi("storeStats", [])
	var luu := _luu()
	if luu and luu.has_signal("da_luu"):
		luu.connect("da_luu", _kiem_tra_thanh_tuu)
	_kiem_tra_thanh_tuu()
	san_sang.emit()


func _process(delta: float) -> void:
	_goi("run_callbacks", [])
	var luu := _luu()
	if luu and not luu.has_signal("da_luu"):
		_dem_kiem_tra += delta
		if _dem_kiem_tra >= KHOANG_KIEM_TRA:
			_dem_kiem_tra = 0.0
			_kiem_tra_thanh_tuu()
	_dem_rp += delta
	if _dem_rp >= 2.0:
		_dem_rp = 0.0
		_cap_nhat_rich_presence()
	if _can_gui and _gio() - _lan_gui_cuoi >= KHOANG_GUI_TOI_THIEU:
		_gui_len_steam()


func _notification(what: int) -> void:
	if what == NOTIFICATION_WM_CLOSE_REQUEST or what == NOTIFICATION_PREDELETE:
		if dang_bat:
			if _can_gui:
				_gui_len_steam()
			_goi("steamShutdown", [])


# ============================================================ API cho phần còn lại của game

## Mở một thành tựu bằng tay (dùng khi thành tựu không suy ra được từ bản lưu).
func mo_thanh_tuu(id: String) -> void:
	if not dang_bat or _da_mo.get(id, false):
		return
	var kq = _goi("getAchievement", [id])
	if kq is Dictionary and bool(kq.get("achieved", false)):
		_da_mo[id] = true
		return
	if _goi("setAchievement", [id]):
		_da_mo[id] = true
		_can_gui = true
		_lan_gui_cuoi = -1000.0   # thành tựu: gửi ngay để hiện thông báo
		thanh_tuu_mo.emit(id)


## Có DLC theo tên khai trong cau_hinh_steam.gd không. Tắt Steam: luôn false.
func co_dlc(ten: String) -> bool:
	if not dang_bat or not Cfg.DLC.has(ten):
		return false
	return bool(_goi("isDLCInstalled", [int(Cfg.DLC[ten])]))


## Tên Steam của người chơi ("" khi tắt).
func ten_nguoi_choi() -> String:
	return str(_goi("getPersonaName", [])) if dang_bat else ""


## Ngôn ngữ người chơi chọn cho game trên Steam ("vietnamese", "english"...). "" khi tắt.
func ngon_ngu() -> String:
	return str(_goi("getCurrentGameLanguage", [])) if dang_bat else ""


## Đặt trạng thái bạn bè thấy bằng tay. token là "#..." trong rich_presence.vdf.
func dat_trang_thai(token: String, tham_so := {}) -> void:
	if not dang_bat:
		return
	for k in tham_so:
		_goi("setRichPresence", [str(k), str(tham_so[k])])
	_goi("setRichPresence", ["steam_display", token])
	_rp_cu = token + str(tham_so)


# ============================================================ thành tựu + chỉ số

func _kiem_tra_thanh_tuu() -> void:
	if not dang_bat:
		return
	var luu := _luu()
	if luu == null:
		return
	var d: Dictionary = luu.get("d")
	var bam := str(hash(JSON.stringify(d)))
	if bam == _bam_luu:
		return
	_bam_luu = bam
	for t in Cfg.THANH_TUU:
		if not _da_mo.get(t["id"], false) and _dat_dieu_kien(t, d):
			mo_thanh_tuu(t["id"])
	for c in Cfg.CHI_SO:
		var v := int(_gia_tri(d, c["khoa"]))
		if _chi_so_cu.get(c["id"], -1) != v:
			_chi_so_cu[c["id"]] = v
			_goi("setStatInt", [c["id"], v])
			_can_gui = true


func _dat_dieu_kien(t: Dictionary, d: Dictionary) -> bool:
	match str(t["loai"]):
		"so", "tuong_mo", "sao_tong":
			var khoa: String = t.get("khoa", t["loai"])
			return float(_gia_tri(d, khoa)) >= float(t["nguong"])
		"dem":
			var x = _gia_tri(d, t["khoa"])
			return (x is Array or x is Dictionary) and x.size() >= int(t["nguong"])
		"co":
			return bool(_gia_tri(d, t["khoa"]))
		"du_the":
			var goc: Array = []
			if ResourceLoader.exists(TEP_THE):
				goc = load(TEP_THE).deck_ids()
			var co: Array = d.get("the", [])
			for id in goc:
				if not (id in co):
					return false
			return goc.size() > 0
	return false


## Đọc giá trị trong bản lưu theo đường dẫn "a/b". Hai khóa tính sẵn: tuong_mo, sao_tong.
func _gia_tri(d: Dictionary, khoa: String) -> Variant:
	if khoa == "tuong_mo":
		var n := 0
		for id in d.get("heroes", {}):
			if bool(d["heroes"][id].get("mo", false)):
				n += 1
		return n
	if khoa == "sao_tong":
		var s := 0
		for k in d.get("sao", {}):
			s += int(d["sao"][k])
		return s
	var x: Variant = d
	for phan in khoa.split("/"):
		if x is Dictionary and x.has(phan):
			x = x[phan]
		else:
			return 0
	return x


func _gui_len_steam() -> void:
	_goi("storeStats", [])
	_can_gui = false
	_lan_gui_cuoi = _gio()


# ============================================================ rich presence

func _cap_nhat_rich_presence() -> void:
	var canh := get_tree().current_scene
	if canh == null:
		return
	var tep := canh.scene_file_path.get_file().get_basename()
	var luu := _luu()
	var run: Dictionary = luu.get("run") if luu else {}
	var token := Cfg.RP_SANH
	var ts := {}
	match tep:
		"main":
			if run.get("mode", "") == "vo_tan":
				token = Cfg.RP_VO_TAN
			elif run.get("mode", "") == "chuong":
				token = Cfg.RP_CHUONG
				ts = {"chuong": run.get("ch", 1), "man": run.get("n", 1)}
		"xem_ban_do":
			token = Cfg.RP_BAN_DO
		_:
			if tep.begins_with("mini") or canh.name.to_lower().begins_with("mini"):
				token = Cfg.RP_MINI
	if token + str(ts) != _rp_cu:
		dat_trang_thai(token, ts)


# ============================================================ overlay

func _khi_overlay(dang_mo: bool, _a = null, _b = null) -> void:
	overlay_doi.emit(dang_mo)
	var cay := get_tree()
	if dang_mo and not cay.paused:
		cay.paused = true
		_ta_dung_cay = true
	elif not dang_mo and _ta_dung_cay:
		cay.paused = false
		_ta_dung_cay = false


# ============================================================ tiện ích

func _luu() -> Node:
	return get_node_or_null("/root/Luu")


func _gio() -> float:
	return Time.get_ticks_msec() / 1000.0


## Gọi hàm GodotSteam an toàn: tên hàm đổi giữa các bản thì chỉ bỏ qua, không làm sập game.
func _goi(ham: String, args: Array) -> Variant:
	if _s == null or not _s.has_method(ham):
		return null
	return _s.callv(ham, args)
