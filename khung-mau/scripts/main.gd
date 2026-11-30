extends Node3D
## Khung mẫu: game sinh tồn nhìn từ trên xuống, mọi thứ dựng bằng khối trong code.
## Tướng tự đánh quái gần nhất, nhặt thóc để lên cấp, mỗi cấp chọn một trong ba thẻ.
## Sống hết thời lượng của màn là thắng. Số cân bằng nằm ở scripts/du_lieu.gd.
##
## Tham số dòng lệnh (sau dấu --):
##   --man=1-1       chọn màn
##   --tuong=nhanh   chọn tướng
##   --ngon-ngu=en   chọn ngôn ngữ
##   --tu-choi       bật bot chơi thử (xem scripts/bot.gd)

const DuLieu = preload("res://scripts/du_lieu.gd")
const Bot = preload("res://scripts/bot.gd")

signal len_cap_hien          # bảng chọn thẻ vừa hiện
signal ket_thuc(thang: bool)

var man_id := "1-1"
var tuong_id := "mau"
var man: Dictionary
var chi_so := {}             # chỉ số đang có của tướng trong trận
var mau := 0.0
var cap := 1
var thoc := 0
var ha := 0
var thoi_gian := 0.0
var bat_tu := false          # bot dùng để thử hết màn
var lai := Vector2.ZERO      # hướng lái do bot hoặc tay kéo đặt; khác 0 thì thắng bàn phím
var dang_chon_the := false
var tam_dung := false
var da_ket_thuc := false
var the_dang_hien: Array = []

var tuong: Node3D
var quai: Array = []         # mỗi phần tử: {"nut", "mau", "loai"}
var dan: Array = []          # {"nut", "huong", "song"}
var hat_thoc: Array = []     # {"nut", "so"}
var _hoi_chieu := 0.0
var _no_dot: Array = []      # số quái lẻ còn nợ của từng đợt
var _keo_tu := Vector2.ZERO
var _dang_keo := false

var _thanh_mau: ProgressBar
var _thanh_thoc: ProgressBar
var _chu_tren: Label
var _bang: PanelContainer
var _bang_hop: VBoxContainer


func _ready() -> void:
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--man="):
			man_id = a.substr(6)
		elif a.begins_with("--tuong="):
			tuong_id = a.substr(8)
		elif a.begins_with("--ngon-ngu="):
			TranslationServer.set_locale(a.substr(11))
	for ma in ["vi", "en"]:   # thêm ngôn ngữ: thêm cột vào ngon_ngu/chu.csv và thêm mã vào đây
		var duong := "res://ngon_ngu/chu.%s.translation" % ma
		if ResourceLoader.exists(duong):
			TranslationServer.add_translation(load(duong))
	if not DuLieu.MAN.has(man_id):
		push_warning("Không có màn %s, dùng 1-1" % man_id)
		man_id = "1-1"
	if not DuLieu.TUONG.has(tuong_id):
		push_warning("Không có tướng %s, dùng mau" % tuong_id)
		tuong_id = "mau"
	man = DuLieu.MAN[man_id]
	var t: Dictionary = DuLieu.TUONG[tuong_id]
	chi_so = {"mau_toi_da": t["mau"], "toc": t["toc"], "sat_thuong": t["sat_thuong"],
		"hoi_chieu": t["hoi_chieu"], "tam_hut": DuLieu.TAM_HUT, "so_dan": 1.0}
	mau = chi_so["mau_toi_da"]
	for _i in man["dot"].size():
		_no_dot.append(0.0)
	_dung_san()
	_dung_tuong(t["mau_ao"])
	_dung_giao_dien()
	if "--tu-choi" in OS.get_cmdline_user_args():
		var b := Bot.new()
		add_child(b)
		b.setup(self)


# ---------- Dựng cảnh ----------

func _khoi(mesh: Mesh, mau_sac: Color, cha: Node3D, vi_tri := Vector3.ZERO) -> MeshInstance3D:
	var m := MeshInstance3D.new()
	m.mesh = mesh
	var vl := StandardMaterial3D.new()
	vl.albedo_color = mau_sac
	vl.roughness = 0.9
	m.material_override = vl
	m.position = vi_tri
	cha.add_child(m)
	return m


func _dung_san() -> void:
	var moi_truong := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.16, 0.22, 0.18)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.75, 0.78, 0.72)
	env.ambient_light_energy = 0.55
	moi_truong.environment = env
	add_child(moi_truong)
	var nang := DirectionalLight3D.new()
	nang.rotation_degrees = Vector3(-55, 35, 0)
	nang.light_energy = 1.1
	add_child(nang)
	var cam := Camera3D.new()
	cam.name = "Cam"
	cam.fov = 50.0
	add_child(cam)
	var san := PlaneMesh.new()
	san.size = Vector2(80, 80)
	_khoi(san, Color(0.33, 0.47, 0.27), self)
	var mat_trong := CylinderMesh.new()
	mat_trong.top_radius = 4.0
	mat_trong.bottom_radius = 4.0
	mat_trong.height = 0.04
	_khoi(mat_trong, Color(0.50, 0.52, 0.38), self, Vector3(0, 0.02, 0))
	# Lũy tre quanh sân
	var cay := CylinderMesh.new()
	cay.top_radius = 0.12
	cay.bottom_radius = 0.16
	cay.height = 2.4
	for i in 48:
		var goc := TAU * i / 48.0
		var r := DuLieu.BAN_KINH_SAN + 0.8
		_khoi(cay, Color(0.24, 0.42, 0.20), self, Vector3(cos(goc) * r, 1.2, sin(goc) * r))


func _dung_tuong(mau_ao: Color) -> void:
	tuong = Node3D.new()
	tuong.name = "Tuong"
	add_child(tuong)
	var than := BoxMesh.new()
	than.size = Vector3(0.7, 0.8, 0.5)
	_khoi(than, mau_ao, tuong, Vector3(0, 0.6, 0))
	var dau := SphereMesh.new()
	dau.radius = 0.38
	dau.height = 0.76
	_khoi(dau, Color(0.95, 0.80, 0.65), tuong, Vector3(0, 1.35, 0))
	var non := CylinderMesh.new()
	non.top_radius = 0.0
	non.bottom_radius = 0.62
	non.height = 0.35
	_khoi(non, Color(0.90, 0.82, 0.55), tuong, Vector3(0, 1.78, 0))
	var chan := BoxMesh.new()
	chan.size = Vector3(0.22, 0.25, 0.25)
	_khoi(chan, Color(0.25, 0.20, 0.15), tuong, Vector3(-0.18, 0.12, 0))
	_khoi(chan, Color(0.25, 0.20, 0.15), tuong, Vector3(0.18, 0.12, 0))


func _dung_giao_dien() -> void:
	var lop := CanvasLayer.new()
	add_child(lop)
	var tren := VBoxContainer.new()
	tren.set_anchors_preset(Control.PRESET_TOP_WIDE)
	tren.offset_left = 24
	tren.offset_right = -24
	tren.offset_top = 24
	tren.mouse_filter = Control.MOUSE_FILTER_IGNORE
	lop.add_child(tren)
	_thanh_thoc = _thanh(Color(0.95, 0.80, 0.25))
	tren.add_child(_thanh_thoc)
	_thanh_mau = _thanh(Color(0.85, 0.25, 0.22))
	tren.add_child(_thanh_mau)
	_chu_tren = Label.new()
	_chu_tren.add_theme_font_size_override("font_size", 30)
	_chu_tren.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_chu_tren.mouse_filter = Control.MOUSE_FILTER_IGNORE
	tren.add_child(_chu_tren)
	var nut := Button.new()
	nut.text = "II"
	nut.add_theme_font_size_override("font_size", 34)
	nut.custom_minimum_size = Vector2(80, 80)
	nut.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	nut.offset_left = -104
	nut.offset_top = -104
	nut.offset_right = -24
	nut.offset_bottom = -24
	nut.pressed.connect(dat_tam_dung.bind(true))
	lop.add_child(nut)
	_bang = PanelContainer.new()
	_bang.set_anchors_preset(Control.PRESET_CENTER)
	_bang.custom_minimum_size = Vector2(560, 0)
	_bang.offset_left = -280
	_bang.offset_right = 280
	_bang.grow_vertical = Control.GROW_DIRECTION_BOTH
	_bang.visible = false
	lop.add_child(_bang)
	var le := MarginContainer.new()
	for canh in ["left", "right", "top", "bottom"]:
		le.add_theme_constant_override("margin_" + canh, 24)
	_bang.add_child(le)
	_bang_hop = VBoxContainer.new()
	_bang_hop.add_theme_constant_override("separation", 16)
	le.add_child(_bang_hop)


func _thanh(mau_sac: Color) -> ProgressBar:
	var p := ProgressBar.new()
	p.custom_minimum_size = Vector2(0, 22)
	p.show_percentage = false
	p.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var day := StyleBoxFlat.new()
	day.bg_color = mau_sac
	p.add_theme_stylebox_override("fill", day)
	return p


func _mo_bang(tieu_de: String, nut: Array) -> void:
	for c in _bang_hop.get_children():
		c.queue_free()
	var td := Label.new()
	td.text = tieu_de
	td.add_theme_font_size_override("font_size", 36)
	td.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	td.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_bang_hop.add_child(td)
	for n in nut:
		var b := Button.new()
		b.text = n["chu"]
		b.add_theme_font_size_override("font_size", 28)
		b.custom_minimum_size = Vector2(0, 96)
		b.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		b.pressed.connect(n["goi"])
		_bang_hop.add_child(b)
	_bang.visible = true


# ---------- Vòng lặp ----------

func _unhandled_input(e: InputEvent) -> void:
	# Kéo ngón tay hoặc chuột ở bất kỳ đâu để lái.
	if e is InputEventMouseButton and e.button_index == MOUSE_BUTTON_LEFT:
		_dang_keo = e.pressed
		_keo_tu = e.position
		if not e.pressed:
			lai = Vector2.ZERO
	elif e is InputEventMouseMotion and _dang_keo:
		var d: Vector2 = e.position - _keo_tu
		lai = d.limit_length(80.0) / 80.0 if d.length() > 8.0 else Vector2.ZERO


func _huong_ban_phim() -> Vector2:
	var v := Vector2.ZERO
	if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT): v.x -= 1
	if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT): v.x += 1
	if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP): v.y -= 1
	if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN): v.y += 1
	return v.normalized()


func _process(delta: float) -> void:
	var cam: Camera3D = $Cam
	cam.position = tuong.position + Vector3(0, 17, 11)
	cam.look_at(tuong.position + Vector3(0, 0.8, 0))
	_cap_nhat_giao_dien()
	if dang_chon_the or tam_dung or da_ket_thuc:
		return
	thoi_gian += delta
	_di_chuyen(delta)
	_sinh_quai(delta)
	_quai_duoi(delta)
	_danh(delta)
	_dan_bay(delta)
	_nhat_thoc(delta)
	if mau <= 0.0:
		_ket_thuc(false)
	elif thoi_gian >= man["thoi_luong"]:
		_ket_thuc(true)


func _di_chuyen(delta: float) -> void:
	var h := lai if lai.length() > 0.05 else _huong_ban_phim()
	if h.length() < 0.05:
		return
	var buoc: Vector3 = Vector3(h.x, 0, h.y) * float(chi_so["toc"]) * delta
	var p := tuong.position + buoc
	var phang := Vector2(p.x, p.z).limit_length(DuLieu.BAN_KINH_SAN)
	tuong.position = Vector3(phang.x, 0, phang.y)
	tuong.rotation.y = atan2(h.x, h.y)


func _sinh_quai(delta: float) -> void:
	var dot: Array = man["dot"]
	for i in dot.size():
		if thoi_gian < dot[i]["tu"]:
			continue
		_no_dot[i] += dot[i]["moi_giay"] * delta
		while _no_dot[i] >= 1.0:
			_no_dot[i] -= 1.0
			if quai.size() < DuLieu.TRAN_QUAI:
				_them_quai(dot[i]["quai"])


func _them_quai(loai: String) -> void:
	var d: Dictionary = DuLieu.QUAI[loai]
	var cau := SphereMesh.new()
	cau.radius = d["co"]
	cau.height = d["co"] * 1.7
	var goc := randf() * TAU
	var r := DuLieu.BAN_KINH_SAN + 3.0
	var nut := _khoi(cau, d["mau_sac"], self, Vector3(cos(goc) * r, d["co"] * 0.85, sin(goc) * r))
	quai.append({"nut": nut, "mau": d["mau"], "loai": loai})


func _quai_duoi(delta: float) -> void:
	for q in quai:
		var d: Dictionary = DuLieu.QUAI[q["loai"]]
		var nut: MeshInstance3D = q["nut"]
		var toi := tuong.position - nut.position
		toi.y = 0
		var xa := toi.length()
		if xa > d["co"] + 0.45:
			nut.position += toi / xa * d["toc"] * delta
		elif not bat_tu:
			mau -= d["sat_thuong"] * delta


func quai_gan_nhat(tam: float) -> Dictionary:
	var tot := {}
	var gan := tam
	for q in quai:
		var xa: float = (q["nut"].position - tuong.position).length()
		if xa < gan:
			gan = xa
			tot = q
	return tot


func _danh(delta: float) -> void:
	_hoi_chieu -= delta
	if _hoi_chieu > 0.0:
		return
	var muc := quai_gan_nhat(DuLieu.TAM_DANH)
	if muc.is_empty():
		return
	_hoi_chieu = chi_so["hoi_chieu"]
	var huong: Vector3 = muc["nut"].position - tuong.position
	huong.y = 0
	huong = huong.normalized()
	var n := int(chi_so["so_dan"])
	for i in n:
		var lech := (i - (n - 1) / 2.0) * 0.22
		var giao := BoxMesh.new()
		giao.size = Vector3(0.12, 0.12, 0.9)
		var nut := _khoi(giao, Color(0.95, 0.90, 0.60), self, tuong.position + Vector3(0, 0.8, 0))
		var h := huong.rotated(Vector3.UP, lech)
		nut.rotation.y = atan2(h.x, h.z)
		dan.append({"nut": nut, "huong": h, "song": 0.8})


func _dan_bay(delta: float) -> void:
	for i in range(dan.size() - 1, -1, -1):
		var d: Dictionary = dan[i]
		var nut: MeshInstance3D = d["nut"]
		nut.position += d["huong"] * DuLieu.TOC_DAN * delta
		d["song"] -= delta
		var trung := false
		for j in range(quai.size() - 1, -1, -1):
			var q: Dictionary = quai[j]
			var co: float = DuLieu.QUAI[q["loai"]]["co"]
			var cach: Vector3 = q["nut"].position - nut.position
			cach.y = 0
			if cach.length() < co + 0.25:
				q["mau"] -= chi_so["sat_thuong"]
				if q["mau"] <= 0.0:
					_quai_guc(j)
				trung = true
				break
		if trung or d["song"] <= 0.0:
			nut.queue_free()
			dan.remove_at(i)


func _quai_guc(j: int) -> void:
	var q: Dictionary = quai[j]
	var vi_tri: Vector3 = q["nut"].position
	q["nut"].queue_free()
	quai.remove_at(j)
	ha += 1
	var hat := SphereMesh.new()
	hat.radius = 0.16
	hat.height = 0.32
	var nut := _khoi(hat, Color(0.98, 0.85, 0.30), self, Vector3(vi_tri.x, 0.2, vi_tri.z))
	hat_thoc.append({"nut": nut, "so": DuLieu.QUAI[q["loai"]]["thoc"]})


func _nhat_thoc(delta: float) -> void:
	for i in range(hat_thoc.size() - 1, -1, -1):
		var nut: MeshInstance3D = hat_thoc[i]["nut"]
		var toi := tuong.position - nut.position
		toi.y = 0
		var xa := toi.length()
		if xa < 0.6:
			thoc += hat_thoc[i]["so"]
			nut.queue_free()
			hat_thoc.remove_at(i)
		elif xa < chi_so["tam_hut"]:
			nut.position += toi / xa * 12.0 * delta
	if thoc >= DuLieu.thoc_can(cap):
		thoc -= DuLieu.thoc_can(cap)
		cap += 1
		_hien_chon_the()


# ---------- Thẻ, tạm dừng, kết thúc ----------

func _hien_chon_the() -> void:
	dang_chon_the = true
	var bo: Array = DuLieu.THE.duplicate()
	bo.shuffle()
	the_dang_hien = bo.slice(0, 3)
	var nut: Array = []
	for i in the_dang_hien.size():
		var t: Dictionary = the_dang_hien[i]
		nut.append({"chu": "%s\n%s" % [tr(t["ten"]), tr(t["mo_ta"])], "goi": chon_the.bind(i)})
	_mo_bang(tr("LEN_CAP"), nut)
	len_cap_hien.emit()


func chon_the(i: int) -> void:
	if not dang_chon_the or i >= the_dang_hien.size():
		return
	var t: Dictionary = the_dang_hien[i]
	for k in t.get("nhan", {}):
		chi_so[k] *= t["nhan"][k]
	for k in t.get("cong", {}):
		chi_so[k] += t["cong"][k]
	if t["id"] == "mau":
		mau = chi_so["mau_toi_da"]
	dang_chon_the = false
	_bang.visible = false


func dat_tam_dung(bat: bool) -> void:
	if da_ket_thuc or dang_chon_the:
		return
	tam_dung = bat
	if bat:
		_mo_bang(tr("TAM_DUNG"), [{"chu": tr("CHOI_TIEP"), "goi": dat_tam_dung.bind(false)}])
	else:
		_bang.visible = false


func _ket_thuc(thang: bool) -> void:
	da_ket_thuc = true
	_mo_bang(tr("THANG") if thang else tr("THUA"),
		[{"chu": tr("CHOI_LAI"), "goi": func(): get_tree().reload_current_scene()}])
	ket_thuc.emit(thang)


func thang_ngay() -> void:
	if not da_ket_thuc:
		dang_chon_the = false
		tam_dung = false
		_ket_thuc(true)


func _cap_nhat_giao_dien() -> void:
	_thanh_mau.max_value = chi_so["mau_toi_da"]
	_thanh_mau.value = maxf(mau, 0.0)
	_thanh_thoc.max_value = DuLieu.thoc_can(cap)
	_thanh_thoc.value = thoc
	var con := maxf(man["thoi_luong"] - thoi_gian, 0.0)
	_chu_tren.text = "%s   %02d:%02d   %s" % [tr("CAP") % cap, int(con) / 60, int(con) % 60, tr("HA") % ha]
