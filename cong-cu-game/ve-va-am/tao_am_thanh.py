# Tạo toàn bộ âm thanh game bằng tổng hợp số (không cần mạng, không bản quyền):
#   tiếng chiêu, tiếng trúng đòn, tiếng gốm vỡ... và nhạc nền ngũ cung
#   (trống đồng, mõ, đàn tranh, sáo trúc, đàn bầu, cồng chiêng).
# Chạy: python3 cong-cu/tao_am_thanh.py assets/am-thanh      (cần ffmpeg để xuất .ogg)
import sys, os, subprocess, wave
import numpy as np

SR = 44100
out = next((a for a in sys.argv[1:] if not a.startswith("--")), "assets/am-thanh")
os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(11)


# ================================================================ khối cơ bản
def t_(dur):
    return np.arange(int(dur * SR)) / SR


def env(n, a=0.005, d=0.3, sustain=0.0):
    t = np.arange(n) / SR
    e = np.minimum(t / max(a, 1e-4), 1.0) * (sustain + (1 - sustain) * np.exp(-np.maximum(t - a, 0) / max(d, 1e-4)))
    return e


def osc(freq, dur=None, shape="sin"):
    """freq: số hoặc mảng tần số theo thời gian."""
    if np.isscalar(freq):
        freq = np.full(int(dur * SR), float(freq))
    ph = np.cumsum(freq) / SR * 2 * np.pi
    if shape == "sin":
        return np.sin(ph)
    if shape == "tri":
        return 2 / np.pi * np.arcsin(np.sin(ph))
    if shape == "saw":
        return 2 * ((ph / (2 * np.pi)) % 1) - 1
    raise ValueError(shape)


def band(x, lo, hi):
    """Lọc dải bằng FFT (mềm mép)."""
    n = len(x)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    g = np.ones_like(f)
    if lo > 0:
        g *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi > 0:
        g *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * g, n)


def noise(dur):
    return rng.uniform(-1, 1, int(dur * SR))


def norm(x, peak=0.9):
    m = np.max(np.abs(x)) + 1e-9
    return x / m * peak


def pad(x, n):
    return np.pad(x, (0, max(0, n - len(x))))[:n] if len(x) < n else x[:n]


def mix(*xs):
    n = max(len(x) for x in xs)
    return sum(pad(x, n) for x in xs)


def place(buf, x, at):
    i = int(at * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i]


def reverb(x, size=0.25, wet=0.25):
    """Vang phòng đơn giản: vài tiếng dội trễ, tắt dần."""
    y = x.copy()
    for k, (dl, g) in enumerate([(0.031, 0.5), (0.047, 0.42), (0.071, 0.36), (0.109, 0.3), (0.163, 0.22), (0.241, 0.16)]):
        d = int(dl * SR * size / 0.25)
        y[d:] += x[:-d] * g * wet * 2 if d < len(x) else 0
    return y


# ================================================================ nhạc cụ
def pluck(freq, dur, bright=0.5, decay=0.996):
    """Đàn tranh / đàn nguyệt: Karplus-Strong tính theo từng khối cho nhanh."""
    n = int(dur * SR)
    N = max(2, int(SR / freq))
    y = np.zeros(n + N + 1)
    y[: N + 1] = band(rng.uniform(-1, 1, N + 1), 0, 1500 + 6000 * bright)[: N + 1]
    k = N + 1
    while k < len(y):
        e = min(len(y), k + N)
        src_a = y[k - N : e - N]
        src_b = y[k - N - 1 : e - N - 1]
        y[k:e] = 0.5 * (src_a + src_b) * decay
        k = e
    return y[N + 1 : N + 1 + n] * env(n, 0.001, dur * 0.8, 0.0) ** 0.3


def sao(freq, dur, vib=5.5):
    """Sáo trúc: sóng sin + chút bồi âm + hơi thổi, rung giọng nhẹ."""
    t = t_(dur)
    f = freq * (1 + 0.006 * np.sin(2 * np.pi * vib * t) * np.minimum(t / 0.25, 1))
    x = osc(f) + 0.18 * osc(f * 2) + 0.05 * osc(f * 3)
    breath = band(noise(dur), freq * 0.9, freq * 3) * 0.12
    e = env(len(t), 0.04, 10, 1.0) * np.minimum(1, (dur - t) / 0.06)
    return (x + breath) * e


def dan_bau(freq, dur, bend=0.0):
    """Đàn bầu: một dây, luyến cao độ (bend tính theo nửa cung)."""
    t = t_(dur)
    b = 2 ** (bend * np.clip((t - dur * 0.35) / (dur * 0.4), 0, 1) / 12)
    f = freq * b * (1 + 0.008 * np.sin(2 * np.pi * 5 * t) * np.clip((t - 0.15) / 0.3, 0, 1))
    x = osc(f) + 0.35 * osc(f * 2) + 0.12 * osc(f * 3) + 0.05 * osc(f * 4)
    return x * env(len(t), 0.008, dur * 0.7, 0.15)


def trong(dur=0.6, f0=95, f1=52, hit=0.6):
    """Trống đồng / trống cái: thân trầm hạ tần số + tiếng mặt trống."""
    t = t_(dur)
    f = f1 + (f0 - f1) * np.exp(-t / 0.05)
    body = osc(f) * env(len(t), 0.002, dur * 0.35)
    skin = band(noise(dur), 150, 1800) * env(len(t), 0.001, 0.03) * hit
    return body + skin


def mo(freq=900, dur=0.12):
    """Mõ gỗ: tiếng gõ khô, ngắn."""
    t = t_(dur)
    x = osc(freq, dur) + 0.5 * osc(freq * 2.71, dur)
    return x * env(len(t), 0.0005, 0.025) + band(noise(dur), 1500, 5000) * env(len(t), 0.0003, 0.004) * 0.5


def cong(freq=110, dur=3.0, bright=1.0):
    """Cồng chiêng: bồi âm không hài hoà, ngân dài, có 'ù' rung."""
    t = t_(dur)
    parts = [(1.0, 1.0), (1.48, 0.5), (2.03, 0.45 * bright), (2.68, 0.3 * bright), (3.41, 0.18 * bright), (4.12, 0.1 * bright)]
    x = sum(a * osc(freq * r * (1 + 0.003 * np.sin(2 * np.pi * 1.7 * t))) * np.exp(-t / (dur * (0.5 / r ** 0.6)))
            for r, a in parts)
    strike = band(noise(dur), 300, 3000) * env(len(t), 0.001, 0.02) * 0.6
    return (x + strike) * np.minimum(t / 0.004, 1)


def cheng(dur=0.25):
    """Chũm chọe nhỏ / phách: tiếng sáng."""
    t = t_(dur)
    return band(noise(dur), 3500, 12000) * env(len(t), 0.001, dur * 0.3)


# ================================================================ xuất file
def save(x, name, peak=0.9):
    x = norm(x, peak)
    wav = os.path.join(out, name + ".wav")
    data = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())
    ogg = os.path.join(out, name + ".ogg")
    try:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-c:a", "libvorbis", "-q:a", "5", ogg], check=True)
        os.remove(wav)
    except Exception as e:  # không có ffmpeg thì giữ .wav
        print("giữ wav:", name, e)


# ================================================================ TIẾNG CHIÊU
def sfx_giao():  # đâm giáo: vút gió + leng keng mũi đồng
    d = 0.32; t = t_(d)
    sweep = band(noise(d), 600, 5000) * np.exp(-((t - 0.07) / 0.05) ** 2)
    ring = (osc(2350, d) + 0.6 * osc(3720, d)) * env(len(t), 0.001, 0.07) * 0.3
    return mix(sweep, np.concatenate([np.zeros(int(0.05 * SR)), ring]))


def sfx_roi():  # roi sắt lửa quất trúng: phựt + lửa xèo
    d = 0.3; t = t_(d)
    whip = band(noise(d), 1200, 7000) * np.exp(-((t - 0.03) / 0.015) ** 2) * 1.2
    fire = band(noise(d), 300, 2500) * env(len(t), 0.01, 0.12) * 0.6
    thud = osc(140 * np.exp(-t / 0.08) + 60) * env(len(t), 0.001, 0.06) * 0.7
    return whip + fire + thud


def sfx_tre():  # tre đằng ngà: lách cách ống tre + gai trồi
    d = 0.35; x = np.zeros(int(d * SR))
    for k, (f, at) in enumerate([(620, 0), (780, 0.045), (540, 0.09)]):
        place(x, mo(f, 0.1) * (1 - k * 0.2), at)
    place(x, band(noise(0.12), 2000, 7000) * env(int(0.12 * SR), 0.002, 0.03) * 0.4, 0.0)
    return x


def sfx_set():  # trống trời: sét nổ + tiếng trống rền
    d = 1.4; t = t_(d)
    crack = band(noise(d), 1500, 12000) * env(len(t), 0.0005, 0.05) * 1.3
    rumble = band(noise(d), 30, 260) * env(len(t), 0.02, 0.45) * 1.6
    zap = osc(1800 * np.exp(-t / 0.05) + 200, None, "saw") * env(len(t), 0.0005, 0.04) * 0.25
    drum = trong(0.9, 110, 45) * 0.9
    return mix(crack, rumble, zap, drum)


def sfx_gio():  # gió núi sóc: luồng gió xoáy dâng rồi tan
    d = 0.9; t = t_(d)
    nz = noise(d)
    lo = band(nz, 250, 1400); hi = band(nz, 1400, 5000)
    sw = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    wob = 0.5 + 0.5 * np.sin(2 * np.pi * (3 + 6 * t / d) * t)
    return (lo * sw * 1.2 + hi * sw * wob * 0.7)


def sfx_ten():  # cung tên vàng: dây cung bật + tên vút
    d = 0.4; t = t_(d)
    twang = (osc(190 * (1 + 0.15 * np.exp(-t / 0.02)), None, "tri") + 0.4 * osc(380, d)) * env(len(t), 0.001, 0.09) * 0.8
    whoosh = band(noise(d), 2000, 8000) * np.exp(-((t - 0.09) / 0.06) ** 2) * 0.6
    return twang + whoosh


# ================================================================ TIẾNG TÁC ĐỘNG
def sfx_trung():  # trúng đòn: bụp chắc
    d = 0.16; t = t_(d)
    thud = osc(180 * np.exp(-t / 0.03) + 70) * env(len(t), 0.001, 0.05)
    clk = band(noise(d), 800, 4000) * env(len(t), 0.0005, 0.012) * 0.7
    return thud + clk


def sfx_trung_manh():  # trúng đòn mạnh (chí mạng): bụp + kim loại
    d = 0.3; t = t_(d)
    return mix(sfx_trung(), (osc(1250, d) + 0.5 * osc(1980, d)) * env(len(t), 0.001, 0.08) * 0.35)


def sfx_vo_gom():  # quái gốm vỡ: chạm men loảng xoảng
    d = 0.5; x = np.zeros(int(d * SR))
    place(x, band(noise(0.06), 1500, 9000) * env(int(0.06 * SR), 0.0005, 0.015) * 1.2, 0)
    for k in range(7):
        f = rng.uniform(2200, 5200); at = 0.01 + k * rng.uniform(0.015, 0.045)
        dd = 0.12
        tt = t_(dd)
        place(x, (osc(f, dd) + 0.5 * osc(f * 1.53, dd)) * env(len(tt), 0.0005, 0.03) * rng.uniform(0.2, 0.45), at)
    place(x, trong(0.2, 160, 80, 0.2) * 0.5, 0)
    return x


def sfx_thoc():  # nhặt thóc: tiếng tinh nhỏ
    d = 0.14; t = t_(d)
    return (osc(1760, d) + 0.3 * osc(3520, d)) * env(len(t), 0.001, 0.04)


def sfx_len_cap():  # lên cấp: rải đàn tranh ngũ cung đi lên + cồng
    x = np.zeros(int(2.2 * SR))
    notes = [293.66, 349.23, 392.0, 440.0, 523.25, 587.33, 698.46]
    for k, f in enumerate(notes):
        place(x, pluck(f, 1.2, 0.8) * 0.8, k * 0.06)
    place(x, cong(220, 2.0, 0.6) * 0.35, 0.42)
    place(x, cheng(0.4) * 0.3, 0.42)
    return reverb(x, 0.3, 0.3)


def sfx_bi_danh():  # Gióng bị đánh: hự trầm
    d = 0.25; t = t_(d)
    return osc(120 * np.exp(-t / 0.1) + 50, None, "tri") * env(len(t), 0.002, 0.08) + \
        band(noise(d), 200, 1200) * env(len(t), 0.001, 0.03) * 0.5


def sfx_trum_ra():  # trùm xuất hiện: hồi trống dồn + cồng lớn
    x = np.zeros(int(4.0 * SR))
    tt = 0.0
    for k in range(14):
        place(x, trong(0.4, 100, 50, 0.5) * (0.4 + k * 0.04), tt)
        tt += 0.16 * (0.93 ** k)
    place(x, cong(73.4, 3.2, 1.0) * 1.2, tt + 0.05)
    place(x, trong(1.0, 90, 40, 0.8) * 1.2, tt + 0.05)
    return reverb(x, 0.4, 0.3)


def sfx_vay_quanh():  # đợt cá yêu vây quanh: 3 tiếng mõ + trống báo
    x = np.zeros(int(1.2 * SR))
    for k in range(3):
        place(x, mo(700, 0.12), k * 0.14)
    place(x, trong(0.7, 95, 50) * 0.9, 0.45)
    return x


def sfx_nut():  # bấm nút / chọn thẻ
    d = 0.1; t = t_(d)
    return mo(1100, 0.1) * 0.8 + osc(660, d) * env(len(t), 0.001, 0.03) * 0.3


# ================================================================ TIẾNG CHIÊU RIÊNG 12 TƯỚNG
def sweep_noise(d, lo0, lo1, hi0, hi1, k=6):
    """Tiếng gió quét: lọc dải trượt dần (ghép từng đoạn)."""
    x = np.zeros(int(d * SR)); seg = d / k
    for i in range(k):
        f = i / max(k - 1, 1)
        part = band(noise(seg + 0.02), lo0 + (lo1 - lo0) * f, hi0 + (hi1 - hi0) * f)
        place(x, part * np.hanning(len(part)), i * seg - 0.01 if i else 0)
    return x


def sfx_no():  # nổ vòng sáng quanh mình: bùng + vang
    d = 0.9; t = t_(d)
    boom = osc(90 * np.exp(-t / 0.12) + 40) * env(len(t), 0.002, 0.25) * 1.2
    burst = band(noise(d), 300, 6000) * env(len(t), 0.001, 0.12)
    shine = (osc(880, d) + 0.5 * osc(1320, d)) * env(len(t), 0.01, 0.35) * 0.2
    return reverb(mix(boom, burst, shine), 0.3, 0.25)


def sfx_quet():  # quét vũ khí dài một vòng: vù lớn + tre lách cách
    d = 0.6
    x = sweep_noise(d, 300, 900, 1500, 4000) * 1.2
    place(x, sfx_tre() * 0.5, 0.25)
    return x


def sfx_lua():  # phun lửa: phừng + lửa reo
    d = 1.4; t = t_(d)
    roar = band(noise(d), 150, 2500) * env(len(t), 0.06, 0.8, 0.3) * 1.1
    crack = np.zeros(len(t))
    for k in range(18):
        place(crack, band(noise(0.02), 2000, 8000) * np.hanning(int(0.02 * SR)) * rng.uniform(0.3, 0.8), rng.uniform(0.05, d - 0.1))
    low = osc(70 + 20 * np.sin(2 * np.pi * 3 * t)) * env(len(t), 0.05, 0.6) * 0.6
    return mix(roar, crack, low) * np.minimum(1, (d - t) / 0.3)


def sfx_hac():  # tiếng hạc: sáo trúc vút cao + đàn tranh
    x = np.zeros(int(1.0 * SR))
    place(x, sao(1174.7, 0.35) * 0.6, 0.0)
    place(x, sao(1568.0, 0.4) * 0.6, 0.12)
    place(x, pluck(587.3, 0.8, 0.9) * 0.5, 0.0)
    return reverb(x, 0.35, 0.3)


def sfx_trieu_hoi():  # gọi bạn đồng hành: cồng nhỏ + rải đàn lên
    x = np.zeros(int(1.6 * SR))
    for k, f in enumerate([392.0, 440.0, 587.33, 698.46]):
        place(x, pluck(f, 0.8, 0.7) * 0.6, k * 0.05)
    place(x, cong(196, 1.4, 0.5) * 0.4, 0.0)
    place(x, trong(0.4, 120, 60, 0.3) * 0.5, 0.0)
    return reverb(x, 0.3, 0.3)


def sfx_hoi_mau():  # hồi máu: sáo ấm + ngân sáng
    x = np.zeros(int(1.6 * SR))
    for k, f in enumerate([587.33, 698.46, 880.0]):
        place(x, sao(f, 0.6) * 0.45, k * 0.12)
    t = t_(1.2)
    place(x, (osc(1760, 1.2) + 0.4 * osc(2637, 1.2)) * env(len(t), 0.05, 0.4) * 0.15, 0.25)
    return reverb(x, 0.4, 0.35)


def sfx_riu():  # rìu bổ: vút + phập gỗ
    d = 0.4; t = t_(d)
    whoosh = band(noise(d), 400, 3000) * np.exp(-((t - 0.06) / 0.04) ** 2)
    chop = np.zeros(len(t))
    place(chop, mix(mo(420, 0.12) * 1.2, trong(0.2, 150, 70, 0.6) * 0.8), 0.09)
    return whoosh + chop


def sfx_dan():  # tiếng đàn thần Thạch Sanh: đàn nguyệt rải buồn ma mị
    x = np.zeros(int(2.0 * SR))
    for k, f in enumerate([293.66, 392.0, 349.23, 293.66, 440.0]):
        place(x, pluck(f, 1.0, 0.6) * 0.7, k * 0.13)
    place(x, dan_bau(587.33, 1.2, -2) * 0.3, 0.3)
    return reverb(x, 0.5, 0.4)


def sfx_da():  # ném đá / đồi rơi: rầm
    d = 0.8; t = t_(d)
    impact = osc(60 * np.exp(-t / 0.1) + 30) * env(len(t), 0.001, 0.3) * 1.4
    rubble = band(noise(d), 200, 3000) * env(len(t), 0.002, 0.18)
    pebbles = np.zeros(len(t))
    for k in range(8):
        place(pebbles, mo(rng.uniform(500, 1200), 0.06) * rng.uniform(0.15, 0.35), 0.08 + k * rng.uniform(0.03, 0.06))
    return mix(impact, rubble, pebbles)


def sfx_nui():  # núi trồi / tường dựng: ầm ầm rung đất
    d = 1.2; t = t_(d)
    rumble = band(noise(d), 25, 300) * env(len(t), 0.08, 0.6, 0.2) * 1.8
    grind = band(noise(d), 300, 1500) * env(len(t), 0.05, 0.3) * 0.5 * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * t))
    thump = trong(0.8, 70, 32, 0.4)
    return mix(rumble, grind, thump) * np.minimum(1, (d - t) / 0.2)


def sfx_no_ban():  # nỏ bắn: cạch + phựt
    d = 0.3; t = t_(d)
    clack = mo(1300, 0.06) * 0.8
    thwip = band(noise(d), 1500, 7000) * np.exp(-((t - 0.04) / 0.025) ** 2) * 0.8
    string = osc(240, d, "tri") * env(len(t), 0.001, 0.05) * 0.5
    return mix(clack, thwip, string)


def sfx_trong():  # Cóc đánh trống: 2 tiếng trống đồng dồn
    x = np.zeros(int(1.2 * SR))
    place(x, trong(0.8, 105, 48, 0.7), 0.0)
    place(x, trong(0.8, 115, 50, 0.7) * 0.9, 0.16)
    place(x, cheng(0.3) * 0.3, 0.16)
    return reverb(x, 0.35, 0.3)


def sfx_mua():  # gọi mưa: sấm xa + mưa rào
    d = 2.2; t = t_(d)
    rain = band(noise(d), 1500, 9000) * np.minimum(t / 0.5, 1) * np.minimum(1, (d - t) / 0.5) * 0.5
    thunder = band(noise(d), 30, 220) * env(len(t), 0.15, 0.8) * 1.6
    return mix(rain, thunder)


def sfx_chim():  # chim vàng anh: líu lo
    x = np.zeros(int(0.9 * SR))
    for k in range(5):
        dd = 0.09; t = t_(dd)
        f0 = rng.uniform(2200, 3200)
        chirp = osc(f0 * (1 + 0.35 * np.sin(np.pi * t / dd))) * np.hanning(len(t))
        place(x, chirp * 0.5, k * 0.11 + rng.uniform(0, 0.03))
    return reverb(x, 0.25, 0.25)


def sfx_nuoc():  # Bống Bống: nước dâng ào + bọt
    d = 1.0; t = t_(d)
    wash = band(noise(d), 300, 3000) * np.sin(np.pi * np.clip(t / d, 0, 1)) * 0.8
    bubbles = np.zeros(len(t))
    for k in range(10):
        dd = 0.05; tt = t_(dd)
        f = rng.uniform(500, 1400)
        place(bubbles, osc(f * (1 + 2 * tt / dd)) * np.hanning(len(tt)) * 0.3, rng.uniform(0.05, 0.8))
    return mix(wash, bubbles)


def sfx_rui_bay():  # vật xoay bay (rìu, nón): vù vù đều nhịp
    d = 0.8; t = t_(d)
    nz = band(noise(d), 500, 3000)
    pulse = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(2 * np.pi * 14 * t)) ** 2
    return nz * pulse * np.sin(np.pi * np.clip(t / d, 0, 1))


def sfx_la():  # lá đa: lá xào xạc + ngân nhẹ
    d = 1.0; t = t_(d)
    rustle = np.zeros(len(t))
    for k in range(30):
        place(rustle, band(noise(0.03), 2500, 9000) * np.hanning(int(0.03 * SR)) * rng.uniform(0.2, 0.6), rng.uniform(0, d - 0.05))
    chime = (osc(1318.5, d) + 0.4 * osc(1975.5, d)) * env(len(t), 0.02, 0.35) * 0.15
    return mix(rustle, chime)


def sfx_trang():  # bay lên cung trăng: ngân lung linh đi lên
    x = np.zeros(int(1.8 * SR))
    for k, f in enumerate([880, 1046.5, 1174.7, 1396.9, 1568, 1760]):
        dd = 0.8; t = t_(dd)
        place(x, (osc(f, dd) + 0.3 * osc(f * 2.01, dd)) * env(len(t), 0.002, 0.25) * 0.3, k * 0.08)
    place(x, sao(587.33, 1.0) * 0.3, 0.1)
    return reverb(x, 0.5, 0.4)


def sfx_dua():  # dưa hấu vỡ: bộp + nước bắn
    d = 0.5; t = t_(d)
    thud = osc(110 * np.exp(-t / 0.05) + 60) * env(len(t), 0.001, 0.08) * 1.1
    splat = band(noise(d), 600, 5000) * env(len(t), 0.003, 0.08) * 0.8
    drips = np.zeros(len(t))
    for k in range(5):
        place(drips, mo(rng.uniform(800, 1600), 0.04) * 0.15, 0.08 + k * 0.05)
    return mix(thud, splat, drips)


def sfx_cat():  # đảo hoang: cát gió rì rào
    d = 1.2; t = t_(d)
    sand = band(noise(d), 2000, 8000) * (0.4 + 0.3 * np.sin(2 * np.pi * 2 * t)) * np.sin(np.pi * t / d)
    wind = band(noise(d), 200, 900) * np.sin(np.pi * t / d) * 0.6
    return mix(sand, wind)


def sfx_banh():  # bánh dày lăn / bánh chưng: bịch mềm + mõ vui
    d = 0.35; t = t_(d)
    thump = osc(150 * np.exp(-t / 0.04) + 80) * env(len(t), 0.002, 0.08)
    x = np.zeros(len(t))
    place(x, mo(880, 0.1) * 0.4, 0.05)
    place(x, mo(1175, 0.1) * 0.35, 0.12)
    return mix(thump, x)


def sfx_le_to():  # lễ tổ / phép lớn: cồng chiêng + trống + chuông
    x = np.zeros(int(3.0 * SR))
    place(x, cong(98, 2.8, 0.9) * 0.9, 0.0)
    place(x, trong(1.0, 90, 42, 0.6), 0.0)
    place(x, cong(196, 2.0, 0.5) * 0.35, 0.35)
    place(x, cheng(0.5) * 0.3, 0.35)
    return reverb(x, 0.5, 0.35)


def sfx_keo():  # khắc nhập: tiếng hút vào + cạch khoá
    d = 0.7; t = t_(d)
    suck = sweep_noise(d * 0.8, 3000, 300, 8000, 1200) * 0.9
    x = np.zeros(len(t))
    place(x, suck, 0)
    place(x, mix(mo(700, 0.12), mo(950, 0.1) * 0.6), d * 0.78)
    return x


def sfx_tre_dam():  # cây tre trăm đốt phóng ra: lách cách nối dài
    x = np.zeros(int(0.8 * SR))
    for k in range(10):
        place(x, mo(520 + k * 40, 0.08) * (0.9 - k * 0.05), k * 0.045)
    place(x, sweep_noise(0.5, 400, 1200, 2500, 6000) * 0.6, 0.0)
    return x


def sfx_no_lon():  # khắc xuất: nổ tung lớn
    d = 1.4; t = t_(d)
    boom = osc(70 * np.exp(-t / 0.18) + 30) * env(len(t), 0.002, 0.45) * 1.5
    blast = band(noise(d), 200, 7000) * env(len(t), 0.001, 0.2) * 1.1
    debris = np.zeros(len(t))
    for k in range(12):
        place(debris, mo(rng.uniform(400, 1500), 0.07) * rng.uniform(0.1, 0.3), 0.1 + k * rng.uniform(0.03, 0.07))
    return reverb(mix(boom, blast, debris), 0.4, 0.3)


def sfx_gay():  # gậy nện đất: bộp trầm + bụi
    d = 0.35; t = t_(d)
    hit = trong(0.35, 130, 55, 0.8)
    dust = band(noise(d), 500, 3000) * env(len(t), 0.01, 0.1) * 0.4
    return mix(hit, dust)


def sfx_phep():  # đạn phép: lấp lánh vút nhẹ
    d = 0.35; t = t_(d)
    f = 1400 + 900 * np.exp(-t / 0.06)
    sparkle = (osc(f) + 0.4 * osc(f * 1.5)) * env(len(t), 0.002, 0.1) * 0.5
    air = band(noise(d), 3000, 9000) * env(len(t), 0.002, 0.06) * 0.3
    return sparkle + air


SFX_MOI = {
    "no": sfx_no, "quet": sfx_quet, "lua": sfx_lua, "hac": sfx_hac, "trieu_hoi": sfx_trieu_hoi,
    "hoi_mau": sfx_hoi_mau, "riu": sfx_riu, "dan": sfx_dan, "da": sfx_da, "nui": sfx_nui,
    "no_ban": sfx_no_ban, "trong": sfx_trong, "mua": sfx_mua, "chim": sfx_chim, "nuoc": sfx_nuoc,
    "rui_bay": sfx_rui_bay, "la": sfx_la, "trang": sfx_trang, "dua": sfx_dua, "cat": sfx_cat,
    "banh": sfx_banh, "le_to": sfx_le_to, "keo": sfx_keo, "tre_dam": sfx_tre_dam, "no_lon": sfx_no_lon,
    "gay": sfx_gay, "phep": sfx_phep,
}


# ================================================================ NHẠC NỀN
D = 293.66  # Rê
PENT = [0, 3, 5, 7, 10]  # ngũ cung hơi Bắc: Rê Fa Sol La Đô


def note(deg, octv=0, root=D):
    o, i = divmod(deg, 5)
    return root * 2 ** ((PENT[i] + 12 * (o + octv)) / 12)


def loop_render(length, fill):
    """Vẽ nhạc dài hơn rồi gập phần đuôi về đầu để vòng lặp liền mạch."""
    tail = 4.0
    buf = np.zeros(int((length + tail) * SR))
    fill(buf)
    n = int(length * SR)
    y = buf[:n].copy()
    y[: len(buf) - n] += buf[n:]
    return y


def nhac_tran():
    bpm = 108; b = 60 / bpm; bars = 16; L = bars * 4 * b

    # Giai điệu sáo (bậc ngũ cung, số phách); None = nghỉ
    mel = [
        (5, 1), (7, 0.5), (6, 0.5), (5, 1), (3, 1), (4, 1.5), (5, 0.5), (3, 1), (None, 1),
        (2, 1), (3, 0.5), (4, 0.5), (5, 1), (7, 1), (6, 2), (None, 2),
        (5, 1), (7, 0.5), (8, 0.5), (7, 1), (5, 1), (6, 1), (5, 0.5), (3, 0.5), (4, 2),
        (3, 1), (2, 1), (1, 1), (2, 0.5), (3, 0.5), (0, 3), (None, 1),
    ]
    bass = [0, 0, 3, 3, 1, 1, 4, 0]  # mỗi bậc 2 ô nhịp

    def fill(buf):
        # Trống + mõ
        for bar in range(bars):
            t0 = bar * 4 * b
            for beat, amp in [(0, 1.0), (1.5, 0.5), (2, 0.8), (3.5, 0.45)]:
                place(buf, trong(0.5, 100, 52) * 0.55 * amp, t0 + beat * b)
            for k in range(8):
                place(buf, mo(950 if k % 2 == 0 else 760, 0.1) * (0.18 if k % 2 else 0.24), t0 + k * 0.5 * b)
            if bar % 4 == 3:
                for k in range(4):
                    place(buf, trong(0.3, 140, 80, 0.7) * 0.35, t0 + (3 + k * 0.25) * b)
            if bar % 8 == 0:
                place(buf, cong(146.8, 3.0, 0.7) * 0.18, t0)
        # Đàn tranh rải (ostinato)
        pattern = [0, 2, 4, 2, 5, 4, 2, 4]
        for bar in range(bars):
            rootdeg = bass[(bar // 2) % len(bass)]
            for k, p in enumerate(pattern):
                f = note(rootdeg + p, -1)
                place(buf, pluck(f, 0.9, 0.55) * 0.16, bar * 4 * b + k * 0.5 * b)
            place(buf, dan_bau(note(rootdeg, -2), 4 * b * 0.95) * 0.13, bar * 4 * b)
        # Sáo: chơi giai điệu 2 lần (lần 2 cao hơn quãng tám ở nửa sau cho dâng)
        tt = 0.0
        for rep in range(2):
            for deg, beats in mel:
                if deg is not None:
                    up = 1 if (rep == 1 and tt > L * 0.75) else 0
                    place(buf, sao(note(deg, up), beats * b * 0.97) * 0.2, tt)
                tt += beats * b
    y = loop_render(L, fill)
    return reverb(y, 0.3, 0.22)


def nhac_trum():
    bpm = 132; b = 60 / bpm; bars = 16; L = bars * 4 * b
    root = 277.18  # Đô thăng: căng hơn
    mel = [
        (0, 0.5), (1, 0.5), (2, 1), (4, 1), (3, 0.5), (2, 0.5), (1, 2), (None, 1), (0, 1),
        (2, 0.5), (3, 0.5), (4, 1), (6, 1.5), (5, 0.5), (4, 2), (None, 2),
        (6, 1), (5, 0.5), (4, 0.5), (3, 1), (4, 1), (2, 2), (1, 1), (0, 1),
        (1, 0.5), (2, 0.5), (1, 0.5), (0, 0.5), (-1, 2), (None, 2),
    ]

    def fill(buf):
        for bar in range(bars):
            t0 = bar * 4 * b
            for k in range(8):
                amp = 1.0 if k in (0, 3, 6) else 0.45
                place(buf, trong(0.45, 105, 48) * 0.6 * amp, t0 + k * 0.5 * b)
            for k in range(16):
                place(buf, mo(1050, 0.08) * (0.16 if k % 4 else 0.25), t0 + k * 0.25 * b)
            place(buf, cheng(0.3) * 0.22, t0 + 1 * b); place(buf, cheng(0.3) * 0.22, t0 + 3 * b)
            if bar % 2 == 0:
                place(buf, cong(root / 4, 3.0, 1.0) * 0.32, t0)
            if bar % 4 == 3:
                for k in range(8):
                    place(buf, trong(0.25, 150, 85, 0.8) * 0.3 * (0.5 + k / 14), t0 + (2 + k * 0.25) * b)
        bassline = [0, 0, -1, -1, 1, 1, 0, -1]
        for bar in range(bars):
            d0 = bassline[(bar // 2) % len(bassline)]
            for k in range(8):
                place(buf, pluck(note(d0 + (0 if k % 2 == 0 else 2), -2, root), 0.4, 0.7) * 0.22, bar * 4 * b + k * 0.5 * b)
        tt = 0.0
        for rep in range(2):
            for deg, beats in mel:
                if deg is not None:
                    bend = 2 if beats >= 2 else 0
                    place(buf, dan_bau(note(deg, 0, root), beats * b * 0.98, bend) * 0.26, tt)
                tt += beats * b
    y = loop_render(L, fill)
    return reverb(y, 0.35, 0.25)


def nhac_thang():
    x = np.zeros(int(6.5 * SR))
    seq = [0, 2, 4, 5, 7, 9]
    for k, d in enumerate(seq):
        place(x, pluck(note(d, 0), 1.6, 0.8) * 0.5, k * 0.11)
        place(x, trong(0.4, 110, 55) * 0.35, k * 0.11)
    place(x, cong(146.8, 5.0, 0.9) * 0.6, 0.7)
    for k, (d, bt) in enumerate([(7, 0.5), (9, 0.5), (10, 2.5)]):
        place(x, sao(note(d, 0), bt * 0.5) * 0.35, 0.75 + sum(q for _, q in [(7, 0.5), (9, 0.5), (10, 2.5)][:k]) * 0.5)
    place(x, cheng(0.8) * 0.4, 0.7)
    return reverb(x, 0.45, 0.35)


def nhac_thua():
    x = np.zeros(int(6.0 * SR))
    place(x, dan_bau(note(4, -1), 1.6, -3) * 0.5, 0.0)
    place(x, dan_bau(note(2, -1), 1.6, -2) * 0.5, 1.4)
    place(x, dan_bau(note(0, -1), 2.6, -5) * 0.5, 2.8)
    for k in range(3):
        place(x, trong(1.0, 80, 38, 0.3) * 0.6, k * 1.4)
    place(x, cong(73.4, 3.0, 0.5) * 0.4, 2.8)
    return reverb(x, 0.5, 0.35)


def nhac_sanh():
    """Nhạc sảnh: chậm, êm, đàn tranh rải + sáo, trống nhẹ (vòng lặp)."""
    bpm = 80; b = 60 / bpm; bars = 16; L = bars * 4 * b
    mel = [
        (4, 2), (5, 1), (4, 1), (2, 2), (3, 2),
        (1, 2), (2, 1), (3, 1), (2, 4),
        (4, 2), (6, 1), (5, 1), (4, 2), (2, 2),
        (3, 1.5), (2, 0.5), (1, 2), (0, 4),
    ]
    bass = [0, 3, 1, 4, 0, 3, 2, 0]

    def fill(buf):
        for bar in range(bars):
            t0 = bar * 4 * b
            place(buf, trong(0.6, 90, 50) * 0.28, t0)
            place(buf, trong(0.4, 110, 60, 0.6) * 0.16, t0 + 2.5 * b)
            for k in range(4):
                place(buf, mo(820, 0.08) * 0.08, t0 + k * b + 0.5 * b)
            if bar % 8 == 0:
                place(buf, cong(146.8, 4.0, 0.5) * 0.12, t0)
            rootdeg = bass[(bar // 2) % len(bass)]
            for k, pdeg in enumerate([0, 2, 4, 7, 4, 2]):
                place(buf, pluck(note(rootdeg + pdeg, -1), 1.4, 0.45) * 0.14, t0 + k * (4 * b / 6))
            place(buf, dan_bau(note(rootdeg, -2), 4 * b * 0.95) * 0.09, t0)
        tt = 0.0
        for rep in range(2):
            for deg, beats in mel:
                if deg is not None:
                    place(buf, sao(note(deg, 0), beats * b * 0.97) * 0.15, tt)
                tt += beats * b
    y = loop_render(L, fill)
    return reverb(y, 0.4, 0.3)


def nhac_mini():
    """Nhạc mini game: vui, nhanh, mõ + trống + đàn tranh nảy (vòng lặp)."""
    bpm = 126; b = 60 / bpm; bars = 8; L = bars * 4 * b
    mel = [(4, 0.5), (5, 0.5), (7, 1), (5, 0.5), (4, 0.5), (2, 1), (4, 0.5), (2, 0.5), (1, 1), (2, 2),
           (4, 0.5), (5, 0.5), (7, 1), (8, 0.5), (7, 0.5), (5, 1), (4, 0.5), (2, 0.5), (1, 0.5), (2, 0.5), (0, 2)]

    def fill(buf):
        for bar in range(bars):
            t0 = bar * 4 * b
            for beat, amp in [(0, 1.0), (1, 0.5), (2, 0.85), (3, 0.5)]:
                place(buf, trong(0.4, 110, 56) * 0.45 * amp, t0 + beat * b)
            for k in range(8):
                place(buf, mo(1000 if k % 2 == 0 else 800, 0.08) * 0.18, t0 + k * 0.5 * b)
            rootdeg = [0, 3, 1, 4][bar % 4]
            for k, pdeg in enumerate([0, 4, 2, 4, 0, 4, 2, 5]):
                place(buf, pluck(note(rootdeg + pdeg, -1), 0.5, 0.6) * 0.15, t0 + k * 0.5 * b)
        tt = 0.0
        for rep in range(2):
            for deg, beats in mel:
                place(buf, sao(note(deg, 0), beats * b * 0.9) * 0.17, tt)
                tt += beats * b
    y = loop_render(L, fill)
    return reverb(y, 0.25, 0.2)


if __name__ == "__main__":
    # "--chi-nhac-moi": chỉ tạo nhạc sảnh + nhạc mini game (bản 1.0).
    if "--chi-nhac-moi" in sys.argv:
        for name, fn in [("nhac_sanh", nhac_sanh), ("nhac_mini", nhac_mini)]:
            save(fn(), name, 0.85); print("nhac", name)
        sys.exit(0)
    # Thêm "--chi-tuong" để chỉ tạo tiếng chiêu riêng 12 tướng (giữ nguyên nhạc + tiếng cũ).
    if "--chi-tuong" in sys.argv:
        rng = np.random.default_rng(23)
        for name, fn in SFX_MOI.items():
            save(fn(), name); print("sfx", name)
        sys.exit(0)
    sfx = {
        "giao": sfx_giao, "roi": sfx_roi, "tre": sfx_tre, "set": sfx_set, "gio": sfx_gio, "ten": sfx_ten,
        "trung": sfx_trung, "trung_manh": sfx_trung_manh, "vo_gom": sfx_vo_gom, "thoc": sfx_thoc,
        "len_cap": sfx_len_cap, "bi_danh": sfx_bi_danh, "trum_ra": sfx_trum_ra, "vay_quanh": sfx_vay_quanh,
        "nut": sfx_nut,
    }
    for name, fn in sfx.items():
        save(fn(), name); print("sfx", name)
    for name, fn in [("nhac_tran", nhac_tran), ("nhac_trum", nhac_trum), ("nhac_thang", nhac_thang), ("nhac_thua", nhac_thua),
                     ("nhac_sanh", nhac_sanh), ("nhac_mini", nhac_mini)]:
        save(fn(), name, 0.85); print("nhac", name)
    rng = np.random.default_rng(23)
    for name, fn in SFX_MOI.items():
        save(fn(), name); print("sfx", name)
