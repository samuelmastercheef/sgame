extends RefCounted
## Bắt lỗi trình bày tự động (dùng khi chụp ảnh kiểm thử, không chạy trong game thật).
##
## Bật bằng `-- --kiem-bo-cuc` cùng các cờ chụp (--chup-sanh, --chup, --chup-mini).
## Mỗi ảnh chụp ghi thêm <ảnh>.json liệt kê lỗi. Tổng hợp: python3 cong-cu/kiem_bo_cuc.py <thư mục>.
##
## Thiết bị giả lập (để quy ra cỡ thật trên máy người chơi):
##   --cao-that=2400   chiều cao màn hình thật, điểm ảnh (mặc định = cửa sổ hiện tại)
##   --mat-do=3        điểm ảnh trên 1 pt (điện thoại 3, máy tính bảng 2, PC 1, Mac Retina 2)
##   --cham            máy cảm ứng: nút phải >= 44 pt (Apple HIG) / 48 dp (Android); PC chỉ cần >= 24 px
##
## Loại lỗi:
##   ngoai_khung  phần tử nhìn thấy nằm ngoài màn hình (không tính phần trong khung cuộn)
##   tran_cha     phần tử tràn khỏi khung cha có cắt (clip_contents) hoặc khỏi bảng (PanelContainer)
##   chu_cat      chữ tự xuống dòng nhưng không đủ chỗ (số dòng hiện < số dòng)
##   nut_chong    hai nút bấm chồng lên nhau
##   chu_chong    hai dòng chữ đè lên nhau
##   nut_nho      nút quá nhỏ để bấm
##   chu_nho      chữ quá nhỏ để đọc (< 11 pt trên máy thật)

const NGUONG_CHU_PT := 11.0
const NUT_CHAM_PT := 44.0
const NUT_CHUOT_PX := 24.0


static func bat() -> bool:
	return "--kiem-bo-cuc" in OS.get_cmdline_user_args()


## Chờ một khung hình đã vẽ để chụp. Màn Mac khoá / cửa sổ bị che thì Godot ngừng vẽ và
## RenderingServer.frame_post_draw không bao giờ tới: khi chụp kiểm thử thì ép vẽ luôn.
static func cho_ve(n: Node) -> void:
	await n.get_tree().process_frame
	RenderingServer.force_draw(false)


## Quét cây giao diện và ghi <tien_to>.json. Gọi ngay sau khi lưu ảnh.
static func ghi(node: Node, tien_to: String) -> void:
	if not bat():
		return
	var kq := quet(node.get_tree().root)
	var f := FileAccess.open(tien_to + ".json", FileAccess.WRITE)
	if f:
		f.store_string(JSON.stringify(kq, "  "))
	print("[kiem_bo_cuc] %s: %d lỗi" % [tien_to.get_file(), kq["loi"].size()])


static func quet(root: Window) -> Dictionary:
	var args := OS.get_cmdline_user_args()
	var vp := root.get_visible_rect()
	var cao_that := float(root.size.y)
	var mat_do := 1.0
	var cham := "--cham" in args
	for a in args:
		if a.begins_with("--cao-that="):
			cao_that = float(a.substr(11))
		elif a.begins_with("--mat-do="):
			mat_do = float(a.substr(9))
	var ty_le := cao_that / maxf(1.0, vp.size.y)   # điểm ảnh thật trên 1 đơn vị logic
	var loi: Array = []
	var nut: Array = []
	var chu: Array = []
	# Gom phần tử nhìn thấy theo thứ tự vẽ (lớp CanvasLayer, rồi thứ tự cây).
	var ds: Array = []
	_duyet(root, ds, 0)
	var thu_tu := 0
	for e in ds:
		e[1] = thu_tu
		thu_tu += 1
	ds.sort_custom(func(a, b): return a[0] < b[0] or (a[0] == b[0] and a[1] < b[1]))
	for e in ds:
		var c: Control = e[2]
		# Một lớp phủ kín màn hình (bảng nổi, mini game, thoại) che mọi thứ vẽ trước nó:
		# những thứ phía sau không còn tính chồng lấn.
		if _che_phu(c, vp):
			nut.clear()
			chu.clear()
		_kiem_mot(c, vp, ty_le, mat_do, cham, loi, nut, chu)
	# Nút chồng nhau.
	for i in nut.size():
		for j in range(i + 1, nut.size()):
			var a: Control = nut[i]
			var b: Control = nut[j]
			if a.is_ancestor_of(b) or b.is_ancestor_of(a) or _lop(a) != _lop(b):
				continue
			var ra := _vung_thay(a)
			var rb := _vung_thay(b)
			var giao := ra.intersection(rb)
			if giao.get_area() > 0.15 * minf(ra.get_area(), rb.get_area()):
				loi.append(_muc("nut_chong", a, "chồng với %s %s %s" % [_ten(b), str(rb), str(b.get_path()).get_file()]))
	# Chữ đè chữ.
	for i in chu.size():
		for j in range(i + 1, chu.size()):
			var a: Control = chu[i]
			var b: Control = chu[j]
			if a.is_ancestor_of(b) or b.is_ancestor_of(a) or _lop(a) != _lop(b):
				continue
			var ra := _vung_chu(a).intersection(_vung_thay(a))
			var rb := _vung_chu(b).intersection(_vung_thay(b))
			var giao := ra.intersection(rb)
			if giao.get_area() > 0.2 * minf(ra.get_area(), rb.get_area()) and giao.size.y > 6.0:
				loi.append(_muc("chu_chong", a, "đè lên chữ \"%s\"" % _chu(b).left(30)))
	return {"khung": [vp.size.x, vp.size.y], "cua_so": [root.size.x, root.size.y], "cao_that": cao_that,
		"mat_do": mat_do, "cham": cham, "ngang": root.has_node("ManHinh") and root.get_node("ManHinh").ngang, "loi": loi}


static func _duyet(n: Node, ds: Array, lop: int) -> void:
	if n is CanvasLayer:
		if not n.visible:
			return
		lop = (n as CanvasLayer).layer
	if n is Window and n != n.get_tree().root:
		return
	if n is Control:
		var c := n as Control
		if not c.is_visible_in_tree() or c.get_global_transform_with_canvas().get_scale().x < 0.05:
			return
		if _mo(c) or c.has_meta("kbc_bo_qua"):
			return
		c.set_meta("_kbc_lop", lop)
		ds.append([lop, 0, c])
	for k in n.get_children():
		_duyet(k, ds, lop)


static func _lop(c: Control) -> int:
	return int(c.get_meta("_kbc_lop", 0))


## Lớp phủ kín: phủ >= 95% màn hình và chặn chuột, hoặc là nền tối gần đục.
static func _che_phu(c: Control, vp: Rect2) -> bool:
	var r := _vung(c)
	if r.intersection(vp).get_area() < vp.get_area() * 0.95:
		return false
	if c is ColorRect:
		return (c as ColorRect).color.a >= 0.45
	if c is TextureRect:
		return (c as TextureRect).texture != null
	return c.mouse_filter == Control.MOUSE_FILTER_STOP and c.get_parent() is Control


## Phần nhìn thấy thật: cắt theo mọi khung cha có cắt (khung cuộn, clip_contents) và màn hình.
static func _vung_thay(c: Control) -> Rect2:
	var r := _vung(c)
	var n := c.get_parent()
	while n:
		if n is Control and ((n as Control).clip_contents or n is ScrollContainer):
			r = r.intersection(_vung(n as Control))
		n = n.get_parent()
	return r


static func _kiem_mot(c: Control, vp: Rect2, ty_le: float, mat_do: float, cham: bool, loi: Array, nut: Array, chu: Array) -> void:
	var r := _vung(c)
	if r.size.x < 1.0 or r.size.y < 1.0:
		return
	var trong_cuon := _trong_cuon(c)
	var co_noi_dung := c is Label or c is Button or c is TextureRect or c is Range or c is PanelContainer
	# Ngoài màn hình (cho phép lệch 2 px; nền phủ kín màn hình thì to hơn là bình thường).
	if co_noi_dung and not trong_cuon and not _phu_kin(c, vp):
		var giao := r.intersection(vp.grow(2.0))
		var trang_tri := c is TextureRect and c.mouse_filter == Control.MOUSE_FILTER_IGNORE and _lech(r, vp) <= 16.0
		if giao.get_area() < r.get_area() * 0.98 and not trang_tri:
			loi.append(_muc("ngoai_khung", c, "ra ngoài %d px" % int(_lech(r, vp))))
	# Tràn khung cha có cắt / tràn bảng.
	var cha := c.get_parent() as Control
	var khung_cha := cha != null and (cha.clip_contents or cha is PanelContainer or cha is Panel or cha is BaseButton)
	if (co_noi_dung or c is Container) and khung_cha and not (cha is ScrollContainer):
		var rc := _vung(cha).grow(4.0)
		if not rc.encloses(r) and r.intersection(rc).get_area() < r.get_area() * 0.97:
			loi.append(_muc("tran_cha", c, "tràn khỏi %s %d px" % [_ten(cha), int(_lech(r, rc))]))
	# Chữ.
	var font_px := 0.0
	if c is Label:
		var l := c as Label
		if l.text.strip_edges() != "" and l.visible_characters != 0:
			font_px = l.get_theme_font_size("font_size")
			if l.autowrap_mode != TextServer.AUTOWRAP_OFF and l.get_line_count() > l.get_visible_line_count():
				loi.append(_muc("chu_cat", c, "hiện %d/%d dòng" % [l.get_visible_line_count(), l.get_line_count()]))
			if l.autowrap_mode != TextServer.AUTOWRAP_OFF and l.size.x > 20.0:
				# Một từ rộng hơn khung thì bị ngắt giữa từ ("Watermelo / n").
				var f := l.get_theme_font("font")
				for tu in l.text.replace("\n", " ").split(" ", false):
					var w := f.get_string_size(tu, HORIZONTAL_ALIGNMENT_LEFT, -1, int(font_px)).x
					if w > l.size.x + 1.0:
						loi.append(_muc("chu_cat", c, "từ \"%s\" rộng %d > khung %d, bị ngắt giữa từ" % [tu, int(w), int(l.size.x)]))
						break
			elif l.autowrap_mode == TextServer.AUTOWRAP_OFF and (l.clip_text or l.text_overrun_behavior != TextServer.OVERRUN_NO_TRIMMING):
				var w := l.get_theme_font("font").get_multiline_string_size(l.text, HORIZONTAL_ALIGNMENT_LEFT, -1, int(font_px)).x
				if w > l.size.x + 2.0:
					loi.append(_muc("chu_cat", c, "chữ rộng %d > khung %d" % [int(w), int(l.size.x)]))
			if _vung_thay(c).get_area() > 4.0:
				chu.append(c)
	elif c is Button and (c as Button).text.strip_edges() != "":
		font_px = c.get_theme_font_size("font_size")
		var bt := c as Button
		if bt.clip_text or bt.text_overrun_behavior != TextServer.OVERRUN_NO_TRIMMING:
			var w := bt.get_theme_font("font").get_multiline_string_size(bt.text, HORIZONTAL_ALIGNMENT_LEFT, -1, int(font_px)).x
			if w > bt.size.x - 8.0:
				loi.append(_muc("chu_cat", c, "chữ nút rộng %d > %d" % [int(w), int(bt.size.x)]))
	if font_px > 0.0:
		var pt := font_px * ty_le / mat_do
		if pt < NGUONG_CHU_PT:
			loi.append(_muc("chu_nho", c, "%.1f pt (chữ %d px logic)" % [pt, int(font_px)]))
	# Nút.
	if c is BaseButton and c.mouse_filter != Control.MOUSE_FILTER_IGNORE and not (c as BaseButton).disabled:
		if _vung_thay(c).get_area() > 4.0:
			nut.append(c)
		var canh := minf(r.size.x, r.size.y) * ty_le
		if cham and canh / mat_do < NUT_CHAM_PT:
			loi.append(_muc("nut_nho", c, "cạnh %.0f pt < %d pt" % [canh / mat_do, int(NUT_CHAM_PT)]))
		elif not cham and canh < NUT_CHUOT_PX:
			loi.append(_muc("nut_nho", c, "cạnh %.0f px < %d px" % [canh, int(NUT_CHUOT_PX)]))


static func _vung(c: Control) -> Rect2:
	var t := c.get_global_transform_with_canvas()
	return Rect2(t.origin, c.size * t.get_scale())


## Vùng chữ thật (Label rộng hết hàng nhưng chữ chỉ chiếm một phần).
static func _vung_chu(c: Control) -> Rect2:
	var r := _vung(c)
	var l := c as Label
	var f := l.get_theme_font("font")
	var fs := l.get_theme_font_size("font_size")
	var w := minf(r.size.x, f.get_string_size(l.text.split("\n")[0], HORIZONTAL_ALIGNMENT_LEFT, -1, fs).x) if l.autowrap_mode == TextServer.AUTOWRAP_OFF else r.size.x
	var h := minf(r.size.y, l.get_line_height() * maxi(1, l.get_visible_line_count()))
	var x := r.position.x
	if l.horizontal_alignment == HORIZONTAL_ALIGNMENT_CENTER:
		x += (r.size.x - w) * 0.5
	elif l.horizontal_alignment == HORIZONTAL_ALIGNMENT_RIGHT:
		x += r.size.x - w
	var y := r.position.y
	if l.vertical_alignment == VERTICAL_ALIGNMENT_CENTER:
		y += (r.size.y - h) * 0.5
	elif l.vertical_alignment == VERTICAL_ALIGNMENT_BOTTOM:
		y += r.size.y - h
	return Rect2(x, y, w, h)


static func _mo(c: Control) -> bool:
	var a := 1.0
	var n: Node = c
	while n:
		if n is CanvasItem:
			a *= (n as CanvasItem).modulate.a
			if n == c:
				a *= (n as CanvasItem).self_modulate.a
		n = n.get_parent()
	return a < 0.15


static func _trong_cuon(c: Control) -> bool:
	var n := c.get_parent()
	while n:
		if n is ScrollContainer:
			return true
		n = n.get_parent()
	return false


static func _trong_khung_nhin(c: Control, vp: Rect2) -> bool:
	return vp.encloses(_vung(c))


static func _phu_kin(c: Control, vp: Rect2) -> bool:
	return _vung(c).encloses(vp.grow(-4.0))


static func _lech(r: Rect2, k: Rect2) -> float:
	return maxf(maxf(k.position.x - r.position.x, r.end.x - k.end.x), maxf(k.position.y - r.position.y, r.end.y - k.end.y))


static func _chu(c: Control) -> String:
	if c is Label:
		return (c as Label).text.replace("\n", " ")
	if c is Button:
		return (c as Button).text.replace("\n", " ")
	return ""


static func _ten(c: Node) -> String:
	var s := c.get_class()
	var t := _chu(c as Control) if c is Control else ""
	if t != "":
		s += " \"%s\"" % t.left(28)
	return s


static func _muc(loai: String, c: Control, chi_tiet: String) -> Dictionary:
	var r := _vung(c)
	return {"loai": loai, "nut": _ten(c), "duong": str(c.get_path()).replace("/root/", ""), "vung": [int(r.position.x), int(r.position.y), int(r.size.x), int(r.size.y)], "chi_tiet": chi_tiet}
