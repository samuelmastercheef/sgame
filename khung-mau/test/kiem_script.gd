extends Node
## Nạp thử mọi .gd trong scripts/ để bắt lỗi biên dịch.
## godot --headless --path . res://test/kiem_script.tscn   (thoát mã 1 nếu có lỗi)
func _ready() -> void:
	var loi := _quet("res://scripts")
	print("[kiem_script] %d file lỗi" % loi)
	get_tree().quit(1 if loi > 0 else 0)


func _quet(d: String) -> int:
	var loi := 0
	for f in DirAccess.get_files_at(d):
		if f.ends_with(".gd"):
			var s: GDScript = load(d + "/" + f)
			if s == null or not s.can_instantiate():
				print("[kiem_script] LỖI ", d + "/" + f)
				loi += 1
	for sub in DirAccess.get_directories_at(d):
		loi += _quet(d + "/" + sub)
	return loi
