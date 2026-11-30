#!/usr/bin/env python3
"""Vẽ biểu tượng game (app icon) từ hình có sẵn: nền sơn mài, mặt trống đồng, chân dung Gióng.
Xuất vào assets/bieu-tuong/: icon-1024.png (Mac, project), icon.ico (Windows, nhiều cỡ), icon-256.png, icon-184.png (Steam).
Chạy: python3 cong-cu/ve_bieu_tuong.py   (cần Pillow)
Đổi tướng: TUONG = "auco" ... (tên file trong assets/heroes/chan-dung/).
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RA = os.path.join(GOC, "assets", "bieu-tuong")
TUONG = "giong"
N = 1024
K = 2                      # vẽ gấp đôi rồi thu nhỏ
S = N * K


def mo(p):
    return Image.open(os.path.join(GOC, p)).convert("RGBA")


def main():
    os.makedirs(RA, exist_ok=True)
    nen = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    # Ô vuông bo góc theo lưới biểu tượng macOS: thân 824/1024, góc ~185.
    pad = int(S * 100 / 1024)
    r = int(S * 185 / 1024)
    o = (pad, pad, S - pad, S - pad)
    mat = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mat).rounded_rectangle(o, radius=r, fill=255)
    # Bóng đổ nhẹ.
    bong = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bong.paste((40, 10, 4, 150), (0, int(S * 0.012)), mat)
    nen.alpha_composite(bong.filter(ImageFilter.GaussianBlur(S * 0.012)))
    # Nền sơn mài đỏ, sáng ở giữa trên.
    g = Image.radial_gradient("L").resize((S, S))
    sang = Image.new("RGBA", (S, S), (196, 52, 30, 255))
    toi = Image.new("RGBA", (S, S), (92, 18, 10, 255))
    lop = Image.composite(toi, sang, g)
    # Mặt trống đồng mờ phía sau.
    trong = mo("assets/ui/trong_mat.webp").resize((int(S * 0.96), int(S * 0.96)), Image.LANCZOS)
    trong = ImageEnhance.Brightness(trong).enhance(1.05)
    a = trong.getchannel("A").point(lambda v: v * 0.32)
    trong.putalpha(a)
    lop.alpha_composite(trong, ((S - trong.width) // 2, int(S * 0.05)))
    # Chân dung tướng: lấy nửa trên (đầu + vai), đặt giữa, chạm mép dưới.
    cd = mo(f"assets/heroes/chan-dung/{TUONG}.webp")
    bb = cd.getchannel("A").getbbox()
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    # Bỏ cây tre bên trái (bị cắt ngang ở mép ảnh gốc), lấy đầu tới ngực.
    cd = cd.crop((bb[0] + int(w * 0.24), bb[1], bb[2], bb[1] + int(h * 0.78)))
    cao = int(S * 0.80)
    cd = cd.resize((int(cd.width * cao / cd.height), cao), Image.LANCZOS)
    # Làm mờ dần mép cắt bên trái để không lộ đường cắt thẳng.
    ramp = Image.linear_gradient("L").rotate(90, expand=True).resize((cd.width, cd.height))
    ramp = ramp.point(lambda v: min(255, v * 7))   # trái 0 → đậm hẳn sau ~14% bề ngang
    from PIL import ImageChops
    cd.putalpha(ImageChops.multiply(cd.getchannel("A"), ramp))
    vien = Image.new("RGBA", cd.size, (255, 226, 150, 0))
    vien.putalpha(cd.getchannel("A").filter(ImageFilter.MaxFilter(int(S * 0.012) | 1)))
    x = (S - cd.width) // 2
    y = S - pad - cd.height
    sb = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sb.paste((30, 6, 2, 170), (x, y + int(S * 0.01)), cd.getchannel("A"))
    lop.alpha_composite(sb.filter(ImageFilter.GaussianBlur(S * 0.01)))
    lop.alpha_composite(vien, (x, y))
    lop.alpha_composite(cd, (x, y))
    # Vành đồng quanh ô.
    d = ImageDraw.Draw(lop)
    d.rounded_rectangle(o, radius=r, outline=(222, 172, 82, 255), width=int(S * 0.022))
    d.rounded_rectangle(tuple(v + (int(S * 0.03) if i < 2 else -int(S * 0.03)) for i, v in enumerate(o)),
                        radius=r - int(S * 0.03), outline=(120, 70, 24, 200), width=int(S * 0.006))
    nen.paste(lop, (0, 0), mat)
    d = ImageDraw.Draw(nen)
    d.rounded_rectangle(o, radius=r, outline=(222, 172, 82, 255), width=int(S * 0.022))
    out = nen.resize((N, N), Image.LANCZOS)
    out.save(os.path.join(RA, "icon-1024.png"))
    out.resize((256, 256), Image.LANCZOS).save(os.path.join(RA, "icon-256.png"))
    out.resize((184, 184), Image.LANCZOS).save(os.path.join(RA, "icon-184.png"))
    out.save(os.path.join(RA, "icon.ico"), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    print("ok", RA)


if __name__ == "__main__":
    main()
