extends Node
## Bảng xếp hạng Steam cho Thử Thách Ngày. Nằm dưới autoload SteamTichHop (ChoiThem gắn vào khi Steam
## đã bật, không bao giờ trên điện thoại / web). Mọi lệnh Steam đi qua SteamTichHop._goi (an toàn khi API đổi tên).
##
## Mỗi ngày một bảng "thu_thach_ngay_YYYYMMDD", tạo tự động bằng findOrCreateLeaderboard
## (xếp giảm dần, hiện số). Không cần khai trước trên Steamworks.
##
## API cho game:
##   gui_diem(ten_bang, diem)            gửi điểm, Steam giữ điểm cao nhất
##   tai(ten_bang, kieu, xong)           kieu 0 = top 10, 1 = quanh tôi, 2 = bạn bè
##                                       xong.call([{hang, ten, diem, la_minh}])

signal da_gui(ten_bang: String, ok: bool)

const XEP_GIAM := 2     # k_ELeaderboardSortMethodDescending
const HIEN_SO := 1      # k_ELeaderboardDisplayTypeNumeric

var _cha: Node
var _handle := {}       # ten_bang -> handle
var _cho := {}          # ten_bang -> [Callable(handle)]
var _hang_doi: Array = []
var _dang_tim := ""
var _cho_tai := []      # [[handle, xong]] theo thứ tự gửi


func _ready() -> void:
	_cha = get_parent()
	var s: Object = _cha.get("_s")
	if s == null:
		return
	for ten in ["leaderboard_find_result", "leaderboard_score_uploaded", "leaderboard_scores_downloaded"]:
		if not s.has_signal(ten):
			push_warning("[Steam] thiếu tín hiệu " + ten)
	if s.has_signal("leaderboard_find_result"):
		s.connect("leaderboard_find_result", _khi_tim)
	if s.has_signal("leaderboard_score_uploaded"):
		s.connect("leaderboard_score_uploaded", _khi_gui)
	if s.has_signal("leaderboard_scores_downloaded"):
		s.connect("leaderboard_scores_downloaded", _khi_tai)


func _goi(ham: String, args: Array) -> Variant:
	return _cha._goi(ham, args)


func gui_diem(ten_bang: String, diem: int) -> void:
	_voi_bang(ten_bang, func(h: int):
		_goi("uploadLeaderboardScore", [diem, true, PackedInt32Array(), h]))


func tai(ten_bang: String, kieu: int, xong: Callable) -> void:
	_voi_bang(ten_bang, func(h: int):
		_cho_tai.append([h, xong])
		var dau := 1
		var cuoi := 10
		if kieu == 1:
			dau = -4
			cuoi = 5
		_goi("downloadLeaderboardEntries", [dau, cuoi, kieu, h]))


func _voi_bang(ten_bang: String, viec: Callable) -> void:
	if _handle.has(ten_bang):
		viec.call(int(_handle[ten_bang]))
		return
	if not _cho.has(ten_bang):
		_cho[ten_bang] = []
		_hang_doi.append(ten_bang)
	_cho[ten_bang].append(viec)
	_tim_tiep()


func _tim_tiep() -> void:
	if _dang_tim != "" or _hang_doi.is_empty():
		return
	_dang_tim = _hang_doi.pop_front()
	_goi("findOrCreateLeaderboard", [_dang_tim, XEP_GIAM, HIEN_SO])


## Tín hiệu GodotSteam: (handle, found). Nhận thêm tham số thừa cho các bản khác nhau.
func _khi_tim(h = 0, tim_thay = 1, _a = null, _b = null) -> void:
	var ten := _dang_tim
	_dang_tim = ""
	if ten != "" and int(h) != 0 and int(tim_thay) != 0:
		_handle[ten] = int(h)
		for viec in _cho.get(ten, []):
			viec.call(int(h))
	else:
		push_warning("[Steam] không tìm/tạo được bảng " + ten)
	_cho.erase(ten)
	_tim_tiep()


func _khi_gui(ok = true, _h = 0, _diem = null, _b = null) -> void:
	da_gui.emit("", bool(ok))


## Tín hiệu GodotSteam 4.x: (message, handle, entries). Bản cũ: (message, entries). Tìm mảng trong tham số.
func _khi_tai(a = null, b = null, c = null, _d = null) -> void:
	var ds: Array = []
	var h := 0
	for x in [a, b, c]:
		if x is Array:
			ds = x
		elif x is int:
			h = x
	var xong := Callable()
	for i in _cho_tai.size():
		if h == 0 or int(_cho_tai[i][0]) == h:
			xong = _cho_tai[i][1]
			_cho_tai.remove_at(i)
			break
	if not xong.is_valid():
		return
	var toi = _goi("getSteamID", [])
	var out: Array = []
	for e in ds:
		if not (e is Dictionary):
			continue
		var sid = e.get("steam_id", 0)
		var ten = _goi("getFriendPersonaName", [sid])
		out.append({"hang": int(e.get("global_rank", 0)), "ten": str(ten) if ten != null else str(sid),
			"diem": int(e.get("score", 0)), "la_minh": toi != null and str(sid) == str(toi)})
	xong.call(out)
