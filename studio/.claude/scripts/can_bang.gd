extends SceneTree
## In bảng chỉ số 12 tướng và độ lệch so với trung vị. Chỉ đưa số đo, không phán quyết.
## Chạy qua .claude/scripts/can_bang.sh
const HeroData = preload("res://scripts/hero_data.gd")

func _trung_vi(a: Array) -> float:
	var b := a.duplicate(); b.sort()
	var n := b.size()
	return float(b[n / 2]) if n % 2 == 1 else (float(b[n / 2 - 1]) + float(b[n / 2])) / 2.0

func _sat_thuong_chieu(s: Dictionary) -> float:
	# sát thương trung bình mỗi giây của một chiêu lên MỘT mục tiêu, nếu tính được
	var cd := float(s.get("cd", 0.0))
	if cd <= 0.0: return -1.0
	if s.has("dps") and s.has("dur"): return float(s["dps"]) * float(s["dur"]) / cd
	if s.has("dmg"): return float(s["dmg"]) * float(s.get("n", 1)) / cd
	return -1.0

func _initialize() -> void:
	var hang: Array = []
	for id in HeroData.ORDER:
		var h: Dictionary = HeroData.HEROES[id]
		var b: Dictionary = h["basic"]
		var dps_thuong := float(b["dmg"]) / float(b["cd"])
		var dps_chieu := 0.0; var khong_tinh := 0
		for s in h["skills"]:
			var v := _sat_thuong_chieu(s)
			if v < 0.0: khong_tinh += 1
			else: dps_chieu += v
		hang.append({"id": id, "he": h["he"], "hp": float(h["hp"]), "toc": float(h["speed"]),
			"dps_thuong": dps_thuong, "dps_chieu": dps_chieu, "khong_tinh": khong_tinh})
	var tv := {}
	for k in ["hp", "toc", "dps_thuong", "dps_chieu"]:
		tv[k] = _trung_vi(hang.map(func(x): return x[k]))
	print("tuong\the\tmau\ttoc\tdps_thuong\tdps_chieu\tkhong_tinh\tlech_mau%\tlech_thuong%\tlech_chieu%")
	for x in hang:
		print("%s\t%s\t%.0f\t%.1f\t%.1f\t%.1f\t%d\t%+.0f\t%+.0f\t%+.0f" % [x["id"], x["he"], x["hp"], x["toc"], x["dps_thuong"], x["dps_chieu"], x["khong_tinh"],
			100.0 * (x["hp"] / tv["hp"] - 1.0), 100.0 * (x["dps_thuong"] / tv["dps_thuong"] - 1.0),
			100.0 * (x["dps_chieu"] / tv["dps_chieu"] - 1.0) if tv["dps_chieu"] > 0.0 else 0.0])
	print("trung_vi\t-\t%.0f\t%.1f\t%.1f\t%.1f" % [tv["hp"], tv["toc"], tv["dps_thuong"], tv["dps_chieu"]])
	print("# dps_chieu chỉ tính trên một mục tiêu và bỏ qua chiêu triệu hồi, hồi máu, khống chế (cột khong_tinh = số chiêu không tính được).")
	print("# Số này KHÔNG phải sức mạnh thật: không tính nội tại, tầm đánh, số mục tiêu. Dùng để tìm chỗ đáng xem, rồi kiểm bằng bot và người chơi.")
	quit(0)
