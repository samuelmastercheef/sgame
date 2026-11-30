extends Node
## Bot chơi thử tự động. Chỉ bật khi chạy với: -- --tu-choi
## Dùng để biết game chạy hết một màn không lỗi và để chụp ảnh màn hình mà nhìn.
## Tham số thêm:
##   --chup=/duong/dan/tien-to   chụp ảnh, tên file là <tiền tố>-<nhãn>.png
##   --moc=5,30                  chụp ở các giây này (thời gian trong game)
##   --toc=4                     tua nhanh
##   --het=80                    tự thoát sau số giây trong game
##   --bat-tu                    tướng không mất máu
##   --chup-tam-dung=20          ở giây 20 mở bảng tạm dừng, chụp rồi chơi tiếp
##   --thang-o=45                ở giây 45 cho thắng luôn, chụp bảng kết thúc
## In ra: dòng [bot] mỗi 10 giây, dòng [tai] có fps, và "[bot] KET THUC" khi xong.

var main: Node
var tien_to := ""
var moc: Array = []
var het := 600.0
var tam_dung_o := -1.0
var thang_o := -1.0
var _cho_the := 0.0
var _da_chup_len_cap := false
var _lan_in := 0.0
var _dang_thoat := false
var _khung := 0
var _tg_do := 0.0


func setup(m: Node) -> void:
	main = m
	process_mode = Node.PROCESS_MODE_ALWAYS
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--chup="):
			tien_to = a.substr(7)
		elif a.begins_with("--moc="):
			for s in a.substr(6).split(","):
				moc.append(float(s))
		elif a.begins_with("--toc="):
			Engine.time_scale = float(a.substr(6))
		elif a.begins_with("--het="):
			het = float(a.substr(6))
		elif a.begins_with("--chup-tam-dung="):
			tam_dung_o = float(a.substr(16))
		elif a.begins_with("--thang-o="):
			thang_o = float(a.substr(10))
		elif a == "--bat-tu":
			main.bat_tu = true
	main.ket_thuc.connect(_khi_ket_thuc)
	print("[bot] bat dau man=%s tuong=%s may_ve=%s" % [main.man_id, main.tuong_id, RenderingServer.get_video_adapter_name()])


func _process(delta: float) -> void:
	if _dang_thoat:
		return
	var t: float = main.thoi_gian
	_khung += 1
	_tg_do += delta / maxf(Engine.time_scale, 0.01)
	if main.dang_chon_the:
		# Chờ nửa giây thật cho bảng hiện ra rồi chụp một lần và chọn thẻ đầu.
		_cho_the += delta / maxf(Engine.time_scale, 0.01)
		if _cho_the > 0.5:
			_cho_the = 0.0
			if not _da_chup_len_cap:
				_da_chup_len_cap = true
				await _chup("len-cap")
			main.chon_the(0)
		return
	if tam_dung_o >= 0.0 and t >= tam_dung_o:
		tam_dung_o = -1.0
		main.dat_tam_dung(true)
		await _chup("tam-dung")
		main.dat_tam_dung(false)
	if not moc.is_empty() and t >= moc[0]:
		var gi: float = moc.pop_front()
		await _chup("%03d" % int(gi))
	if thang_o >= 0.0 and t >= thang_o:
		thang_o = -1.0
		main.thang_ngay()
		return
	if t - _lan_in >= 10.0:
		_lan_in = t
		print("[bot] t=%.0f cap=%d ha=%d mau=%.0f quai=%d" % [t, main.cap, main.ha, main.mau, main.quai.size()])
		print("[tai] t=%.0f fps=%.0f quai=%d" % [t, _khung / maxf(_tg_do, 0.001), main.quai.size()])
		_khung = 0
		_tg_do = 0.0
	if t >= het:
		print("[bot] HET GIO t=%.0f cap=%d ha=%d" % [t, main.cap, main.ha])
		_thoat(0)
		return
	main.lai = _chon_huong()


## Né đám quái gần, hướng tới hạt thóc gần nhất, không ôm mép sân.
func _chon_huong() -> Vector2:
	var p: Vector3 = main.tuong.position
	var huong := Vector2.ZERO
	for q in main.quai:
		var d: Vector3 = p - q["nut"].position
		var xa := maxf(Vector2(d.x, d.z).length(), 0.2)
		if xa < 4.5:
			huong += Vector2(d.x, d.z) / (xa * xa) * 3.0
	var gan := 99.0
	var toi := Vector2.ZERO
	for h in main.hat_thoc:
		var d: Vector3 = h["nut"].position - p
		var xa := Vector2(d.x, d.z).length()
		if xa < gan:
			gan = xa
			toi = Vector2(d.x, d.z)
	if gan < 99.0:
		huong += toi.normalized() * 0.8
	huong -= Vector2(p.x, p.z) * 0.02
	return huong.normalized() if huong.length() > 0.05 else Vector2.ZERO


func _chup(nhan: String) -> void:
	if tien_to == "":
		return
	await RenderingServer.frame_post_draw
	var anh := get_viewport().get_texture().get_image()
	var duong := "%s-%s.png" % [tien_to, nhan]
	var ma := anh.save_png(duong)
	print("[bot] chup %s %s" % [nhan, "ok" if ma == OK else "LOI %d" % ma])


func _khi_ket_thuc(thang: bool) -> void:
	if _dang_thoat:
		return
	_dang_thoat = true
	print("[bot] KET THUC t=%.0f cap=%d ha=%d thang=%s" % [main.thoi_gian, main.cap, main.ha, str(thang)])
	await get_tree().create_timer(0.3, true, false, true).timeout
	await _chup("ket-thuc")
	get_tree().quit(0)


func _thoat(ma: int) -> void:
	_dang_thoat = true
	get_tree().quit(ma)
