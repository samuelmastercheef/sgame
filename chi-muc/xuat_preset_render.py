# -*- coding: utf-8 -*-
"""Xuất preset render dùng chung (một file) từ xuong-nhan-vat/scripts/mau_render.py -> preset-render.json.
Mọi cảnh (nhân vật, bối cảnh, phim, Shorts) đọc file này thay vì chép số tay."""
import json, os, sys
sys.path.insert(0, os.path.abspath("../xuong-nhan-vat/scripts"))
import mau_render as mr  # chỉ dùng hằng số; bpy chỉ cần khi gọi dung()
p = dict(
    ten="Preset render chuẩn màu Đất Cổ Tích", nguon="mac:xuong-nhan-vat/scripts/mau_render.py", ban="ruc",
    blender=dict(mr.CHUAN, view_thay_the="AgX + Look Punchy (để so)", engine="EEVEE Next", taa_samples=48,
                 exposure=0.0, gamma=1.0, ghi_chu="key nắng ấm, fill lạnh = 1/4 key, rim lạnh; môi trường thấp; nền gradient tách khỏi ánh sáng (Light Path)"),
    hau_ky=dict(bao_hoa=mr.CHUAN.get("bao_hoa", 1.12), giu_da="hue 10–45°, bão hòa vừa không tăng", lenh="python mau_render.py hauky <thư mục|png> [bao_hoa]"),
    ffmpeg=dict(tham_so=mr.FFMPEG_MAU, lenh="python mau_render.py mp4 <k_%04d.png> <ra.mp4> [fps=24]"),
    kiem_mau=dict(script="mac:xuong-nhan-vat/scripts/so_mau_concept.py", nguong="ΔE vùng ≤5 (vùng lớn ≤3), bão hòa ≥ −8%, tương phản ≥90%, lệch viền ≤2 px"),
    cach_dung="Blender: import mau_render as mr; mr.dung('ruc', do_phan_giai=(1080,1350))  |  nơi khác: đọc preset-render.json")
json.dump(p, open("preset-render.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("preset-render.json OK", list(p["blender"])[:6])
