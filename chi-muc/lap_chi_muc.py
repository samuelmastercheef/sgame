# -*- coding: utf-8 -*-
"""Lập chỉ mục 8 kho tài nguyên Đất Cổ Tích -> chi-muc.json
Gốc đường dẫn:  mac: = ~/Downloads/ClaudeCode/   cit: = ~/CitVoiceStudio/
                pf:  = thư mục chung của dự án (/mnt/project-files/)   http = artifact
Không di chuyển file gốc: mỗi mục chỉ TRỎ tới vị trí đang có."""
import json, datetime

A = lambda k: "https://claude.ai/artifact/" + k
KHO = []
def kho(id, ten, mo_ta, bo_goc, nguon_chuan, muc, thieu):
    KHO.append(dict(id=id, ten=ten, mo_ta=mo_ta, nhom_bo_goc=bo_goc,
                    nguon_chuan=nguon_chuan, muc=muc, thieu=thieu))

# ---------------- 1. NHÂN VẬT 3D ----------------
HERO = [  # id, tên, hệ/vai, giọng, mã chân dung
 ("giong","Thánh Gióng","Hỏa","gi-giong","giong"),
 ("son-tinh","Sơn Tinh","Thổ","gi-son-tinh","sontinh"),
 ("an-duong-vuong","An Dương Vương","Kim","gi-an-duong-vuong","adv"),
 ("thach-sanh","Thạch Sanh","Kim","gi-thach-sanh","thachsanh"),
 ("au-co","Âu Cơ","Mộc","gi-au-co","auco"),
 ("coc","Cóc","Thủy","gi-coc","coc"),
 ("tam","Tấm","Thủy","gi-tam","tam"),
 ("chu-cuoi","Chú Cuội","Mộc","gi-chu-cuoi","cuoi"),
 ("mai-an-tiem","Mai An Tiêm","Thổ","gi-mai-an-tiem","maiantiem"),
 ("lang-lieu","Lang Liêu","Hỏa","gi-lang-lieu","langlieu"),
 ("anh-khoai","Anh Khoai","Mộc","gi-anh-khoai","anhkhoai"),
 ("chu-dong-tu","Chử Đồng Tử","Thủy","gi-chu-dong-tu","chudongtu"),
]
TRIPO_GAME = {"giong","au-co","coc"}
# bản sửa màu đã chọn (đọc kết quả vòng sửa màu, v4 đè v3)  — thêm 28/11 tối
import os, re
_CHON = {}
for _f in ("ket-qua-v3.txt", "ket-qua-v4.txt"):
    _p = os.path.join("..", "xuong-nhan-vat/thu/mau", _f)
    if os.path.exists(_p):
        for _l in open(_p, encoding="utf-8"):
            _m = re.match(r"(\S+) CHON\d=(\S+)(?: GLB=(\S+))?(.*)", _l.strip())
            if _m and _m.group(3): _CHON[_m.group(1)] = (_m.group(3), (_m.group(2) + _m.group(4)).strip())
nv = []
for t, ten, he, gi, cd in HERO:
    m = dict(id=f"nv-anh-hung-{t}", ten=ten, loai="anh-hung (12 tướng v1.0)", he=he,
        trang_thai="chinh-thuc (concept + Tripo) / game dùng bản rig cũ",
        tep={
         "concept_chuan_mau": f"mac:xuong-nhan-vat/concept/dau-vao-tripo/{t}-truoc-2048.png",
         "tripo_goc": f"mac:xuong-nhan-vat/thu/tripo/{t}/{t}.glb",
         "rig_dang_chay_game": f"mac:tram-trung-godot/assets/heroes/{t}-rig.glb",
         "rig_nguon_blend": f"mac:thu-3d/rig/{t}-rig.blend",
         "chan_dung_game": f"mac:tram-trung-godot/assets/heroes/chan-dung/{cd}.webp",
         "the_bai_2d": f"mac:co-tich-assets/hinh-the/{t}/",
        },
        giong=gi, tag=["nhan-vat","12-tuong",he.lower()],
        thieu=["Bản Tripo chưa tách phần, gắn xương, nhép môi (game vẫn chạy rig Hunyuan cũ)"])
    if t in _CHON:
        m["tep"]["ban_sua_mau_chon"] = "mac:xuong-nhan-vat/" + _CHON[t][0]
        m["ghi_chu"] = "Bản sửa màu đã chọn: " + _CHON[t][1]
    if t in ("giong", "an-duong-vuong"):
        m["tep"]["concept_giap_don_gian"] = "mac:xuong-nhan-vat/concept/giap-don-gian/"
    if t in TRIPO_GAME:
        m["tep"]["tripo_trong_game"] = f"mac:tram-trung-godot/assets/heroes/tripo/{t}.glb"
    if t == "giong":
        m["tep"]["tripo_cuoi_ngua_sat"] = "mac:xuong-nhan-vat/thu/tripo/giong-cuoi-ngua-sat/giong-cuoi-ngua-sat.glb"
        m["tep"]["rig_khong_ngua"] = "mac:tram-trung-godot/assets/heroes/giong-rig-khong-ngua.glb"
        m["luat"] = ["Vũ khí = cây tre đằng ngà dài, không phải gậy sắt",
                     "Thú cưỡi: 2 bản (có ngựa / không ngựa), chung bộ xương"]
        m["thieu"].append("Ngựa sắt: chưa tách người/ngựa thành bộ xương chung")
    if t == "an-duong-vuong":
        m["luat"] = ["Vũ khí = nỏ liên châu (nhiều mũi, lẫy vuốt Kim Quy)"]
    nv.append(m)

DOT2 = [("cout","Cô Út","Thủy"),("damsan","Đam San","Hỏa"),("lieuhanh","Liễu Hạnh","Hỏa"),
        ("phapvan","Pháp Vân","Mộc"),("sodua","Sọ Dừa","Kim"),("sodua-chang-trai","Sọ Dừa (chàng trai)","Kim"),
        ("thienyana","Thiên Y A Na","Thổ")]
for t, ten, he in DOT2:
    nv.append(dict(id=f"nv-dot-2-{t}", ten=ten, loai="anh-hung đợt 2", he=he, trang_thai="thu-nghiem",
        tep={"concept_chuan_mau": f"mac:xuong-nhan-vat/concept/dau-vao-tripo/{t}-truoc-2048.png",
             "cau_hinh": f"mac:xuong-nhan-vat/cau-hinh/tripo/{t}.json",
             "tripo_goc": f"mac:xuong-nhan-vat/thu/tripo/{t}/{t}.glb",
             "tach_phan": f"mac:xuong-nhan-vat/thu/tripo/{t}/tach/{t}-tach.glb",
             "ban_game": f"mac:xuong-nhan-vat/thu/tripo/{t}/game/{t}-game.glb",
             "ban_phim": f"mac:xuong-nhan-vat/thu/tripo/{t}/phim/{t}-game.glb",
             "ban_sua_mau": f"mac:xuong-nhan-vat/thu/mau/{t}/{t}-mau.glb",
             "trang_duyet": A("WFPt8KJGoNSAnVEQambpr8")},
        giong=None, tag=["nhan-vat","dot-2",he.lower()],
        thieu=["Chưa chọn giọng", "Chưa duyệt chính thức"]))
for p in nv:
    if p["id"] == "nv-dot-2-cout":
        p["tep"]["cau_hinh_concept"] = "mac:xuong-nhan-vat/cau-hinh/dot-2/cout.json"

DAC_BIET = [
 dict(id="nv-dan-dat-con-lac", ten="Con Lạc (linh vật dẫn chuyện)", loai="dan-dat", trang_thai="thu-nghiem (bộ kit v2)",
      tep={"kit_glb": "mac:xuong-nhan-vat/thu/con-lac/con-lac.glb", "kit_game": "mac:xuong-nhan-vat/thu/con-lac/con-lac-game.glb",
           "cau_hinh": "mac:xuong-nhan-vat/cau-hinh/con-lac.json"}, giong="gi-con-lac",
      thieu=["Chưa có bản Pop Mart qua Tripo"]),
 dict(id="nv-dan-dat-ut", ten="Út (người kể tiểu thuyết)", loai="dan-dat", trang_thai="thu-nghiem",
      tep={"concept_chuan_mau": "mac:xuong-nhan-vat/concept/dau-vao-tripo/ut-truoc-2048.png",
           "tripo_goc": "mac:xuong-nhan-vat/thu/tripo/ut/ut.glb", "concept_v2": "mac:xuong-nhan-vat/concept/ut/v2/"},
      giong="gi-con-lac", thieu=["Chưa gắn xương, nhép môi"]),
 dict(id="nv-dac-biet-tieu-tien", ten="Tiểu Tiên (cô gái chim Lạc)", loai="dac-biet", trang_thai="thu-nghiem",
      tep={"concept_chuan_mau": "mac:xuong-nhan-vat/concept/dau-vao-tripo/tieu-tien-truoc-2048.png",
           "tripo_thu": "mac:xuong-nhan-vat/thu/tieu-tien-online/tripo-thu-1.glb",
           "cau_hinh": "mac:xuong-nhan-vat/cau-hinh/tieu-tien.json", "trang_duyet": A("3D396gB38u3Ad1svRSSFJF")},
      giong="gi-tieu-tien", thieu=["Chưa chốt bản 3D (khóa theo concept)"]),
 dict(id="nv-than-thu-chim-lac", ten="Chim Lạc", loai="than-thu", trang_thai="thu-nghiem",
      tep={"concept_chuan_mau": "mac:xuong-nhan-vat/concept/dau-vao-tripo/chim-lac-truoc-2048.png",
           "tripo_goc": "mac:xuong-nhan-vat/thu/tripo/chim-lac/chim-lac.glb",
           "concept_pa1": "mac:xuong-nhan-vat/concept/chim-lac/pa1-hoan-thien/", "trang_duyet": A("JXGBhQNc6CLQwRsMgW6WXr")},
      luat=["Linh thiêng, chuẩn Đông Sơn; có 2 bản: uy nghi và chibi"], giong=None, thieu=["Chưa gắn xương cánh"]),
 dict(id="nv-phu-ech-con", ten="Ếch con", loai="phu", trang_thai="ban-cu (Hunyuan)",
      tep={"game_ready": "mac:thu-3d/game-ready/ech-con.glb", "rig_blend": "mac:thu-3d/rig/ech-con-rig.blend"},
      giong="gi-ech-con", thieu=["Chưa làm lại kiểu Pop Mart"]),
]
for t, ten, ma in [("ngu-tinh","Ngư Tinh",None),("ho-tinh","Hồ Tinh","ho_tinh"),("moc-tinh","Mộc Tinh","moc_tinh")]:
    d = dict(id=f"nv-quai-{t}", ten=ten, loai="quai (Ba Tinh)", trang_thai="ban-cu (Hunyuan)",
             tep={"game_ready": f"mac:thu-3d/game-ready/{t}.glb", "rig_blend": f"mac:thu-3d/rig/{t}-rig.blend"},
             giong=f"gi-{t}", thieu=["Chưa làm lại kiểu Pop Mart qua Tripo"])
    if ma: d["tep"]["sprite_game"] = f"mac:tram-trung-godot/assets/enemies/{ma}.webp"
    DAC_BIET.append(d)
DAC_BIET.append(dict(id="nv-kit-bo-goc", ten="Bộ kit nhân vật gốc (46 xương, mặt điêu khắc, 10 khẩu hình)",
    loai="bo-phan (bp)", trang_thai="tham-khao (kiểu dáng bị loại, giữ hệ xương + nhép môi)",
    tep={"bo_phan_mat": "mac:xuong-nhan-vat/bo-goc/mat/mac-dinh/", "hoa_van": "mac:xuong-nhan-vat/bo-goc/hoa-van/",
         "scripts": "mac:xuong-nhan-vat/scripts/", "README": "mac:xuong-nhan-vat/README.md",
         "tai_lieu": A("8bu77EDWCpwn7qQbECd6Gm")}, giong=None, thieu=[]))
nv += DAC_BIET

kho("nv", "Kho nhân vật 3D",
    "Mỗi nhân vật: concept chuẩn màu, model Tripo gốc, bản game/phim, rig, chân dung, thẻ bài, giọng.",
    "nv + bp (+ hv hoa văn)",
    ["Concept chuẩn màu = xuong-nhan-vat/concept/dau-vao-tripo/ (chuẩn màu, chuẩn hình)",
     "Quy trình: skill dat-co-tich-nhan-vat-3d", A("6D85EcCX8KLuEfMYm1Zhjt") + " (thiết kế nhân vật gốc Lạc Việt)"],
    nv,
    ["Vua Hùng, Lạc Long Quân, Thủy Tinh, Sứ giả, Bụt, Cám, Mỵ Nương: có vai/giọng nhưng chưa có model 3D",
     "12 tướng: bản Tripo chưa tách phần, gắn xương, nhép môi; chưa thay rig Hunyuan trong game",
     "Bộ biểu cảm (vui, buồn, giận, sợ) cho model Tripo: chưa có",
     "Quần chúng dân làng (nam, nữ, già, trẻ): chưa có"])

# ---------------- 2. GIỌNG ----------------
GIONG = [ # id, vai, giọng CIT, tốc độ, trạng thái
 ("gi-ke-phim","Người kể phim","giọng nữ Bắc ấm mới (ứng viên Đoan Trang / Ngọc Huyền / Mai Anh)","0.85","cho-duyet"),
 ("gi-con-lac","Con Lạc / Út (thoại)","Trúc Ly","1.1","chinh-thuc"),
 ("gi-au-co","Âu Cơ","Ngọc Linh","0.9","chinh-thuc"),
 ("gi-giong","Thánh Gióng","Hải Đăng","0.9","chinh-thuc"),
 ("gi-son-tinh","Sơn Tinh","Quốc Tuấn","0.95","chinh-thuc (theo Shorts)"),
 ("gi-thuy-tinh","Thủy Tinh","Adam bựa","1.0","chinh-thuc (theo Shorts)"),
 ("gi-vua-hung","Vua Hùng","Thanh Bình","0.9","chinh-thuc (theo Shorts)"),
 ("gi-su-gia","Sứ giả","Thiện Minh","1.0","chinh-thuc (theo Shorts)"),
 ("gi-an-duong-vuong","An Dương Vương","Minh Đức","0.9","chinh-thuc (theo Shorts)"),
 ("gi-thach-sanh","Thạch Sanh","Xuân Vĩnh","0.95","chinh-thuc (theo Shorts)"),
 ("gi-chu-cuoi","Chú Cuội","Phạm Tuyên","1.05","de-xuat"),
 ("gi-chu-dong-tu","Chử Đồng Tử","Quang Sơn","0.95","de-xuat"),
 ("gi-lang-lieu","Lang Liêu","Đức Trí","0.95","de-xuat"),
 ("gi-tam","Tấm","Quỳnh Anh","1.0","de-xuat"),
 ("gi-coc","Cóc","Adam (miền Nam)","1.1","de-xuat"),
 ("gi-mai-an-tiem","Mai An Tiêm","Thái Sơn","0.95","de-xuat"),
 ("gi-but","Bụt","Thiền Tâm Đức","0.85","de-xuat"),
 ("gi-tieu-tien","Tiểu Tiên","Mỹ Duyên","1.05","de-xuat"),
 ("gi-ech-con","Ếch con","Kim Thanh","1.15","de-xuat"),
 ("gi-ngu-tinh","Ngư Tinh","Minh Triết (-8% cao độ, vang hang)","0.95","de-xuat"),
 ("gi-ho-tinh","Hồ Tinh","Thùy Dung","0.95","de-xuat"),
 ("gi-moc-tinh","Mộc Tinh","Ngọc Trân (-6% cao độ)","0.9","de-xuat"),
 ("gi-anh-khoai","Anh Khoai","giọng phái sinh Khoai A (Quốc Tuấn -2 st) hoặc B (Xuân Vĩnh +1,5 st)","1.0","cho-duyet"),
]
gm = []
for i, vai, g, sp, st in GIONG:
    d = dict(id=i, ten=vai, giong_cit=g, toc_do=sp, trang_thai=st, tep={})
    if i == "gi-anh-khoai":
        d["tep"] = {"mau_A": "cit:giong-moi/khoai-a.wav", "mau_B": "cit:giong-moi/khoai-b.wav"}
    gm.append(d)
for t, ten in [("be-trai","Bé trai"),("be-gai","Bé gái"),("ong-gia","Ông cụ"),("ba-gia","Bà cụ")]:
    gm.append(dict(id=f"gi-quan-chung-{t}", ten=f"Quần chúng: {ten}", giong_cit="giọng phái sinh (rubberband từ giọng CIT có sẵn)",
                   toc_do="", trang_thai="cho-duyet", tep={"mau": f"cit:giong-moi/{t}.wav"}))
gm.append(dict(id="gi-thu-ke-chuyen", ten="Thử giọng kể tự nhiên A/B (ngắt, đổi nhịp, cao độ theo cảm xúc)",
               giong_cit="Đoan Trang, Trúc Ly, Ngọc Linh", toc_do="0.8-1.2", trang_thai="cho-duyet",
               tep={"ban_a": "pf:kho-giong/thu-tu-nhien/ban-a.mp3", "ban_b": "pf:kho-giong/thu-tu-nhien/ban-b.mp3",
                    "trang": A("97FnobskXBD5hLxTNJRij6")}))
gm.append(dict(id="gi-thoai-tap-01", ten="Thoại Làng Cổ Tích tập 1 (cần lồng tiếng lại)", giong_cit="nhiều", toc_do="",
               trang_thai="ngung (sai bảng giọng)", tep={"wav": "mac:lang-co-tich/tap-01/giong/", "kich_ban": "mac:lang-co-tich/tap-01/ma-nguon/kich_ban.py"}))
gm.append(dict(id="gi-thoai-shorts", ten="Giọng các Shorts đã làm (33 tập)", giong_cit="nhiều", toc_do="",
               trang_thai="chinh-thuc (đăng từ 1/12)", tep={"video": "pf:video-thu-dat-co-tich/", "bao_cao": "pf:video-thu-dat-co-tich/bao-cao-kiem-tra-giong.md"}))
kho("gi", "Kho giọng nói",
    "Mỗi nhân vật có tên một giọng gốc duy nhất cho game, phim, Shorts; biến thể cảm xúc phải lấy từ chính giọng gốc đó.",
    "am (giọng)",
    ["Bảng giọng chuẩn: skill dat-co-tich-giong-noi mục 1", A("2KrW4PZYkw7k3GsoR3Ps55") + " (bảng giọng nghe thử)",
     A("4AWtQYJov5kcjHFkAzS5hm") + " (giọng mới phái sinh)", A("HN72U1BFAZaeBHw5NyCqtc") + " (kế hoạch kho giọng vùng miền)"],
    gm,
    ["Người kể phim: chưa chọn (3 ứng viên chờ nghe)", "11 giọng 'đề xuất' chưa được duyệt bằng tai",
     "Bản cảm xúc (vui, sợ, giận, dỗ dành) cho từng nhân vật: chưa có", "Câu mẫu chuẩn mỗi nhân vật (1 câu nghe thử): chưa đủ",
     "Giọng cho 7 tướng đợt 2: chưa chọn", "Giọng miền Trung theo tỉnh, trẻ em, người già: mới có 4 giọng phái sinh chờ duyệt"])

# ---------------- 3. BỐI CẢNH & KIẾN TRÚC ----------------
LANG = [("dinh","Đình làng"),("cong-lang","Cổng làng"),("nha-ngoi","Nhà ngói 3 gian"),("nha-tranh","Nhà tranh"),
        ("tam-quan","Tam quan chùa"),("gac-chuong","Gác chuông"),("thap-thien-mu","Tháp chùa (kiểu Thiên Mụ)"),
        ("thap-rua","Tháp hồ (kiểu Tháp Rùa)"),("cau-son","Cầu son (kiểu Thê Húc)"),("chua-mot-cot","Chùa Một Cột"),
        ("khue-van-cac","Khuê Văn Các"),("cay-da","Cây đa"),("ben-nuoc","Bến nước"),("gieng-nuoc","Giếng nước"),
        ("bui-tre","Bụi tre"),("cay-dua","Cây dừa")]
bc = []
for k, ten in LANG:
    d = dict(id=f"bc-lang-{k}", ten=ten, loai="kiến trúc / cảnh vật Làng Cổ Tích", trang_thai="chinh-thuc (làng v25 duyệt 28/11)",
        tep={"concept_chot": f"mac:lang-co-tich/concept-lang/chot/{k}.png",
             "tripo_goc": f"mac:lang-co-tich/concept-lang/tripo/goc/{k}.glb",
             "ban_sach": f"mac:lang-co-tich/concept-lang/tripo/sach/{k}.glb",
             "ban_game": f"mac:lang-co-tich/concept-lang/tripo/game/{k}.glb",
             "ban_phim": f"mac:lang-co-tich/concept-lang/tripo/phim/{k}.glb"}, tag=["lang-co-tich"], thieu=[])
    if k == "ben-nuoc": d["thieu"] = ["Bậc bến nước lỗi; trong làng ghép đã thay bằng khối bậc đá ong"]
    if k == "chua-mot-cot": d["thieu"] = ["Cột có vẻ tách rời: cần kiểm tra"]
    if k in ("dinh","nha-ngoi","nha-tranh","cay-da","gieng-nuoc"):
        d["tep"]["ban_trong_tram_trung"] = f"mac:tram-trung-godot/assets/kien-truc/{k}.glb"
    bc.append(d)
bc += [
 dict(id="bc-tong-the-lang-co-tich", ten="Làng Cổ Tích ghép hoàn chỉnh", loai="quần thể", trang_thai="chinh-thuc (v25, 28/11)",
      tep={"blend": "mac:lang-co-tich/lang-ghep/lang.blend", "glb_game": "mac:lang-co-tich/lang-ghep/lang-game.glb",
           "cau_hinh": "mac:lang-co-tich/lang-ghep/lang-ghep.json", "script": "mac:lang-co-tich/lang-ghep/ghep_lang_v3.py",
           "trang": A("3E3Hdg3U8bc8Dt6wjgJKnU")}, thieu=["367k tam giác (mục tiêu game ≤300k)"]),
 dict(id="bc-man-1-1-cong-mong-phu", ten="Màn 1-1: Cổng làng Mông Phụ", loai="màn chơi Trăm Trứng", trang_thai="thu-nghiem",
      tep={"tripo": "mac:ban-do-3d-di-tich/man-1-1/cong/tripo/cong-mong-phu.glb", "game": "mac:tram-trung-godot/assets/kien-truc/cong-lang-mong-phu.glb",
           "du_lieu_man": "pf:ban-do-3d-di-tich/man-1-1/code/ban-do/1-1.json", "tham_chieu": "pf:ban-do-3d-di-tich/man-1-1/cong-tham-chieu/",
           "trang": A("Gb3a7xLgRyzBX9MPdRZAg8")}, thieu=[]),
 dict(id="bc-man-1-3-dinh-lang", ten="Màn 1-3: Đình làng", loai="màn chơi Trăm Trứng", trang_thai="chinh-thuc (màu thật duyệt 27/11)",
      tep={"du_lieu_man": "pf:ban-do-3d-di-tich/man-1-3/code/ban-do/1-3.json", "mat_bang": "pf:ban-do-3d-di-tich/man-1-3/mat-bang.svg",
           "anh_mau_that": "pf:ban-do-3d-di-tich/man-1-3/trang-mau-that/anh/", "trang": A("VJGAuDNQzP6HTKg61tBeSe")}, thieu=[]),
 dict(id="bc-ke-hoach-30-man", ten="Kế hoạch 30 màn gắn di tích", loai="kế hoạch", trang_thai="chinh-thuc (duyệt, thí điểm 1-1..1-3)",
      tep={"trang": A("9VKaEmF1EjoEEu8zyMrBQ2")}, thieu=["27 màn còn lại chưa dựng"]),
 dict(id="bc-nen-2d", ten="Nền 2D chung (sân đình, lò rèn, đường núi, rặng tre...)", loai="nền 2D", trang_thai="tham-khao",
      tep={"nen_chung": "mac:lang-co-tich/nen-chung/", "nen_video_gioi_thieu": "mac:video-gioi-thieu-12-tuong/nen/",
           "nen_giong": "mac:giong-assets/nen/"}, thieu=[]),
 dict(id="bc-mat-dat-game", ten="Texture mặt đất game (cỏ, đất, sân đá)", loai="texture", trang_thai="chinh-thuc",
      tep={"thu_muc": "mac:tram-trung-godot/assets/ground/", "cong_cu": "mac:tram-trung-godot/cong-cu/ve_nen.py"}, thieu=[]),
 dict(id="bc-canh-lo-ren", ten="Cảnh lò rèn của Gióng (3D, kiểu vinyl)", loai="cảnh phim", trang_thai="thu-nghiem",
      tep={"thu_muc": "mac:xuong-nhan-vat/thu/giong/lo-ren/", "script": "mac:xuong-nhan-vat/scripts/canh_lo_ren.py"}, thieu=[]),
 dict(id="bc-ban-do-the-gioi", ten="Bản đồ Đất Cổ Tích", loai="bản đồ", trang_thai="tham-khao",
      tep={"html": "pf:ban-do/ban-do-dat-co-tich.html", "trang": A("Y9WZtP2GXGKS5LWjaPeiq8")}, thieu=[]),
]
kho("bc", "Kho bối cảnh và kiến trúc di tích",
    "Kiến trúc, cảnh vật, quần thể, màn chơi; mỗi mục có concept chốt, Tripo gốc, bản sạch, bản game (≤15k tam giác), bản phim.",
    "bc",
    ["Luật: kiến trúc và đạo cụ phải theo nguyên bản Việt, nhất là thời Lý, Trần; không kiểu Trung Quốc chung chung",
     "Quy trình: skill dat-co-tich-boi-canh-dao-cu, dung-module-ban-do-3d, dat-co-tich-phim-boi-canh"],
    bc,
    ["Chùa thời Lý, Trần chuẩn (Phật Tích, Dâu, Phổ Minh) để đối chiếu", "Rừng, núi, sông, đầm, hang yêu, thủy cung, kinh thành Cổ Loa",
     "Ruộng lúa, chợ quê, lò gạch bản Tripo (hiện chỉ có khối)", "27 màn di tích còn lại", "Bầu trời và ánh sáng theo giờ dùng chung (HDRI)"])

# ---------------- 4. ĐẠO CỤ & VŨ KHÍ ----------------
dc = [
 dict(id="dc-di-tich-nghe", ten="Nghê đá (bản tạm)", loai="đạo cụ di tích", trang_thai="tam (chờ concept chuẩn Lý–Trần)",
      tep={"tripo": "mac:ban-do-3d-di-tich/man-1-3/dao-cu/tripo/nghe-tam.glb", "game": "mac:tram-trung-godot/assets/dao-cu/nghe-tam.glb",
           "trang": A("M7WyFsNoSaaEz9wjMyn9qB")}, thieu=["Nghê trông giống chó: cần làm lại theo nguyên bản"]),
 dict(id="dc-di-tich-lu-huong", ten="Lư hương (bản tạm)", loai="đạo cụ di tích", trang_thai="tam (chờ concept chuẩn Lý–Trần)",
      tep={"tripo": "mac:ban-do-3d-di-tich/man-1-3/dao-cu/tripo/lu-huong-tam.glb", "game": "mac:tram-trung-godot/assets/dao-cu/lu-huong-tam.glb"}, thieu=[]),
 dict(id="dc-di-tich-bia-rua", ten="Bia rùa", loai="đạo cụ di tích", trang_thai="thu-nghiem (concept, chưa 3D)",
      tep={"concept": "mac:ban-do-3d-di-tich/man-1-3/dao-cu/concept/", "tham_chieu": "mac:ban-do-3d-di-tich/man-1-3/dao-cu/tham-chieu/"},
      thieu=["Chưa chốt concept, chưa có 3D"]),
 dict(id="dc-vu-khi-tre-dang-nga", ten="Tre đằng ngà của Gióng", loai="vũ khí", trang_thai="thu-nghiem (concept sửa)",
      tep={"concept_sua": "mac:xuong-nhan-vat/concept/vu-khi-sua/giong-moi-2048.png"}, thieu=["Chưa có model riêng tháo rời được"]),
 dict(id="dc-vu-khi-no-lien-chau", ten="Nỏ liên châu của An Dương Vương", loai="vũ khí", trang_thai="thu-nghiem (concept sửa)",
      tep={"concept_sua": "mac:xuong-nhan-vat/concept/vu-khi-sua/an-duong-vuong-moi-2048.png"}, thieu=["Chưa có model riêng"]),
 dict(id="dc-kit-vinyl", ten="8 đạo cụ vinyl của bộ kit (bản thử)", loai="đạo cụ", trang_thai="tham-khao",
      tep={"script": "mac:xuong-nhan-vat/scripts/bang_dao_cu.py"}, thieu=[]),
 dict(id="dc-the-bai-2d", ten="Hình thẻ bài 2D (96 hình + 96 thẻ đóng khung)", loai="hình 2D", trang_thai="ban-cu (Draw Things)",
      tep={"hinh": "mac:co-tich-assets/hinh-the/", "the": "mac:co-tich-assets/the-hoan-chinh/", "the_game": "mac:tram-trung-godot/assets/cards/"}, thieu=[]),
]
kho("dc", "Kho đạo cụ và vũ khí",
    "Đạo cụ di tích, vũ khí riêng từng tướng, đồ gia dụng làng; mỗi món có nguồn tham chiếu nguyên bản.",
    "dc",
    ["Gióng = tre đằng ngà; An Dương Vương = nỏ liên châu", "Đạo cụ di tích: theo nguyên bản Lý, Trần, có ảnh tham chiếu"],
    dc,
    ["Bản chính thức nghê, lư hương, bia rùa theo nguyên bản Lý–Trần", "Model vũ khí rời của 12 tướng (rìu Thạch Sanh, gậy Cuội, đàn...)",
     "Trống đồng Đông Sơn 3D (dùng cho lõi phòng thủ, thẻ, phim)", "Đồ gia dụng làng: niêu, nong, nia, cối, chum, thuyền nan, quang gánh",
     "Đạo cụ truyện: bánh chưng bánh giầy, quả dưa hấu, chiếc hài, gậy Bụt"])

# ---------------- 5. CHUYỂN ĐỘNG ----------------
dt = [
 dict(id="dt-thu-vien-15-clip", ten="Thư viện 15 động tác bộ xương chung", loai="clip",
      clip=["idle","walk","run","turn","bow","jump_high","jump_long","spin","wave","laugh","sit","talk","drum","arms_up","attack"],
      trang_thai="thu-nghiem (dùng cho bộ kit 46 xương)", tep={"script": "mac:xuong-nhan-vat/scripts/dong_tac.py",
      "cuon_xem": "mac:xuong-nhan-vat/scripts/cuon_dong_tac.py"}, thieu=["Chưa chuyển sang model Tripo"]),
 dict(id="dt-rig-hunyuan-4-clip", ten="Clip của 12 tướng trong game (idle, walk, run, attack)", loai="clip",
      trang_thai="chinh-thuc (đang chạy game)", tep={"gan_xuong": "mac:thu-3d/scripts/", "cau_hinh": "mac:thu-3d/rig/cau-hinh/"},
      ghi_chu="Kiểu đánh: đâm (Thạch Sanh, Lang Liêu, Chử Đồng Tử), chém (Cóc, Cuội), nỏ (ADV), đẩy phép (Sơn Tinh, Âu Cơ, Tấm, Mai An Tiêm), quét tre (Anh Khoai), giáo/tre (Gióng)", thieu=[]),
 dict(id="dt-nhep-moi", ten="Nhép môi 10 khẩu hình + chớp mắt + 9 biểu cảm", loai="mặt", trang_thai="thu-nghiem",
      tep={"nhep_moi": "mac:xuong-nhan-vat/scripts/nhep_moi.py", "mat_hoat": "mac:xuong-nhan-vat/scripts/mat_hoat.py"}, thieu=["Chưa áp cho mặt Tripo"]),
 dict(id="dt-tripo-tach-game", ten="Tripo → tách phần → bản game/phim (đợt 2)", loai="quy trình", trang_thai="thu-nghiem",
      tep={"script": "mac:xuong-nhan-vat/scripts/tripo_sang_game.py"}, thieu=[]),
 # --- Thư viện khung xương & clip ngoài (thêm 29/11/2026) ---
 dict(id="dt-ngoai-kaykit-anim", ten="KayKit Character Animations 1.1 (Kay Lousberg)", loai="thư viện clip ngoài",
      giay_phep="CC0 1.0", nguon="https://kaylousberg.itch.io/kaykit-character-animations",
      trang_thai="tham-khao (đã tải, chưa chuyển xương)",
      hop_khung_46="Tốt nhất: 23 xương, tỉ lệ chibi đầu to. Thiếu neck, clavicle, thumb (giữ tư thế nghỉ); handslot → prop_L/prop_R. Ưu tiên 1.",
      so_clip="Rig_Medium 139 + Rig_Large 34 (chung, di chuyển, cận chiến, tầm xa, công cụ, ngồi/nằm/cổ vũ)",
      tep={"thu_muc": "mac:thu-vien-chuyen-dong/KayKit-Character-Animations/", "ban_do_xuong": "mac:thu-vien-chuyen-dong/ban-do-xuong.json"}, thieu=["Chưa chuyển sang bộ 46 xương"]),
 dict(id="dt-ngoai-quaternius-ual", ten="Quaternius Universal Animation Library 1 + 2", loai="thư viện clip ngoài",
      giay_phep="CC0 1.0", nguon="https://quaternius.com/packs/universalanimationlibrary.html ; https://quaternius.itch.io/universal-animation-library-2",
      trang_thai="tham-khao (đã tải bản Standard, chưa chuyển xương)",
      hop_khung_46="Khá: 65 xương kiểu UE mannequin, đủ đòn và ngón; tỉ lệ người lớn nên phải bù mở vai. Hợp clip đời thường, làm ruộng, trèo cho phim. Ưu tiên 2.",
      so_clip="86 (43 + 43), mỗi bộ có bản root motion _RM; UAL2 kèm .blend và ma-nơ-canh nữ",
      tep={"ual1": "mac:thu-vien-chuyen-dong/UAL1-Standard/", "ual2": "mac:thu-vien-chuyen-dong/UAL2-Standard/"}, thieu=["Chưa chuyển sang bộ 46 xương"]),
 dict(id="dt-ngoai-monogon", ten="Free Essential Animation pack (monogon)", loai="thư viện clip ngoài",
      giay_phep="CC0 1.0", nguon="https://maxparata.itch.io/cc0-animations", trang_thai="tham-khao (đã tải)",
      hop_khung_46="Ít giá trị: chỉ 5 clip fbx (Idle, Run, Attack, Hit, Death), dùng dự phòng.",
      tep={"thu_muc": "mac:thu-vien-chuyen-dong/monogon-Essential-CC0/"}, thieu=[]),
 dict(id="dt-ngoai-mixamo", ten="Mixamo (Adobe)", loai="thư viện clip ngoài + gắn xương tự động",
      giay_phep="Miễn phí dùng trong game/phim (kể cả thương mại), cấm bán lại file clip thô; cần tài khoản Adobe",
      nguon="https://www.mixamo.com", trang_thai="de-xuat (chưa tải: người dùng phải tự đăng nhập Adobe)",
      hop_khung_46="Tốt cho clip diễn phim (khóc, sợ, ôm, chỉ tay, cúi lạy). Xương mixamorig ánh xạ đủ 25 xương thân (bảng mixamo trong ban_do_xuong). Tự gắn xương thì tay chibi hay lỗi, nên chỉ lấy clip.",
      tep={"ban_do_xuong": "mac:thu-vien-chuyen-dong/ban-do-xuong.json"},
      thieu=["Người dùng đăng nhập mixamo.com, tải FBX 'Without Skin' 30 fps vào thu-vien-chuyen-dong/mixamo/"]),
 dict(id="dt-ngoai-accurig", ten="ActorCore AccuRIG (Reallusion)", loai="công cụ gắn xương tự động",
      giay_phep="Miễn phí, model xuất ra dùng thương mại được (theo điều khoản ActorCore)", nguon="https://actorcore.reallusion.com/auto-rig",
      trang_thai="de-xuat (chưa cài)",
      hop_khung_46="Gắn xương cho model Tripo không qua bộ kit; ra xương kiểu CC/Mixamo rồi ánh xạ. Chỉ cần nếu bộ gắn xương của mình không đủ.",
      tep={}, thieu=["Cài app trên Mac nếu cần"]),
 dict(id="dt-ngoai-rigify", ten="Rigify (addon có sẵn trong Blender)", loai="công cụ dựng rig",
      giay_phep="GPL (addon); rig và clip tạo ra thuộc mình", nguon="https://docs.blender.org/manual/en/latest/addons/rigging/rigify/",
      trang_thai="tham-khao",
      hop_khung_46="Dùng làm rig điều khiển (IK/FK) cho phim khi diễn tay; xuất game vẫn nướng về 46 xương deform.",
      tep={}, thieu=[]),
 dict(id="dt-ngoai-tripo-autorig", ten="Tripo auto-rig + clip mẫu", loai="gắn xương tự động (dịch vụ)",
      giay_phep="Theo gói Tripo đang dùng (bản trả phí: dùng thương mại)", nguon="https://www.tripo3d.ai",
      trang_thai="de-xuat (tốn credit)",
      hop_khung_46="Ra xương kiểu Mixamo, nhanh cho nhân vật phụ; nhân vật chính vẫn dùng bộ 46 xương.",
      tep={}, thieu=[]),
 dict(id="dt-lop-nguoi-that", ten="Lớp 'người thật' cho động tác (đi/chạy theo số liệu người, ghim chân IK, giới hạn khớp)", loai="quy trình",
      trang_thai="cho-duyet (bật bằng NGUOI_THAT=1; game chưa nướng lại)",
      tep={"lop": "mac:xuong-nhan-vat/scripts/nguoi_that.py", "do": "mac:xuong-nhan-vat/scripts/do_nguoi_that.py",
           "skill": "mac:.claude/skills/nhan-vat-cu-dong-nguoi-that/SKILL.md", "video": "mac:xuong-nhan-vat/thu/nguoi-that/sat-that/so-sanh.mp4",
           "trang": A("3e2UeVLw3ya2ABd3FuJk3d")},
      thieu=["Nướng lại nhân vật game với NGUOI_THAT=1 sau khi duyệt", "Sửa gối nghỉ ưỡn ở Sát Thát, hoàng hậu Lê trung hưng", "Ghim chân cho nhảy, đánh, quay"]),
 dict(id="dt-ke-hoach-chuyen-xuong", ten="Kế hoạch chuyển clip ngoài sang bộ 46 xương", loai="quy trình",
      trang_thai="de-xuat (chưa chạy)",
      tep={"ke_hoach": "mac:thu-vien-chuyen-dong/ke-hoach-chuyen-xuong.md", "readme": "mac:thu-vien-chuyen-dong/README.md",
           "ban_do_xuong": "mac:thu-vien-chuyen-dong/ban-do-xuong.json"},
      thieu=["Viết chuyen_xuong.py", "Thử Út × 6 clip KayKit"]),
]
kho("dt", "Kho chuyển động",
    "Clip dùng chung cho game và phim, đặt tên thống nhất, cùng một bộ xương để đổi nhân vật không phải làm lại.",
    "dt", ["Quy trình: skill dat-co-tich-nhan-vat-3d (bước gắn xương, thư viện động tác)"], dt,
    ["Bộ xương chung cho model Tripo (retarget) + gắn cho 12 tướng (kế hoạch: dt-ke-hoach-chuyen-xuong)", "Clip diễn cho phim: khóc, sợ, ôm, chỉ tay, ngã, cúi lạy, chèo thuyền",
     "Clip đánh theo từng vũ khí (tre, nỏ, rìu, phép) bản Tripo", "Clip cưỡi thú (ngựa sắt, voi chín ngà, Kim Quy)",
     "Bộ emote cho game (chào, ăn mừng, buồn)"])

# ---------------- 6. HIỆU ỨNG + PRESET RENDER ----------------
hu = [
 dict(id="hu-chibi-keo-gom", ten="Hiệu ứng chibi 'kẹo gốm Đông Sơn' (124 hiệu ứng, 232 atlas)", loai="VFX game", trang_thai="chinh-thuc (duyệt 27/11)",
      tep={"game": "mac:tram-trung-godot/assets/fx/chibi/", "cong_cu": "pf:tram-trung-godot/hieu-ung-chibi/cong-cu/",
           "mau": "pf:tram-trung-godot/hieu-ung-chibi/mau/", "trang_luat": A("9KphbuwAuE9qnBcFjs2agw"), "trang_trong_tran": A("6WP5f1ksmYLbK4hqkpa3ck")}, thieu=[]),
 dict(id="hu-shader-game", ten="Shader nhân vật, mặt đất, màn mở đầu", loai="shader", trang_thai="chinh-thuc",
      tep={"thu_muc": "mac:tram-trung-godot/shaders/"}, thieu=[]),
 dict(id="hu-moi-truong-phim", ten="Nước, lửa, môi trường phim (thử cảnh 22)", loai="VFX phim", trang_thai="thu-nghiem",
      tep={"nuoc": "pf:phim-thu/code/nuoc_song.py", "lua": "pf:phim-thu/code/thu_lua.py", "moi_truong": "pf:phim-thu/code/moi_truong.py",
           "anh_sang_theo_gio": "pf:phim-thu/code/thoi_gian.py", "trang": A("7nqDKtWDmRcuJH5jdDDvZv")}, thieu=[]),
 dict(id="hu-preset-render", ten="Preset render chuẩn màu (AgX Punchy, key/fill/rim, +bão hòa, ffmpeg bt709)", loai="preset", trang_thai="chinh-thuc (luật 27/11)",
      tep={"preset_json": "mac:kho-chi-muc/preset-render.json", "script": "mac:xuong-nhan-vat/scripts/mau_render.py"}, thieu=[]),
 dict(id="hu-do-mau-concept", ten="Đo màu so với concept (ΔE, độ bão hòa, tương phản, độ nét)", loai="kiểm tra", trang_thai="chinh-thuc",
      tep={"script": "mac:xuong-nhan-vat/scripts/so_mau_concept.py", "skill_mac": "mac:.claude/skills/nhan-vat-mau-sat-concept/"}, thieu=[]),
]
kho("hu", "Kho hiệu ứng và preset render",
    "Hiệu ứng game, hiệu ứng phim (nước, lửa, mưa, sương), shader, preset ánh sáng và render chuẩn màu.",
    "(mới, ngoài 8 nhóm Bộ gốc)",
    ["Luật hiệu ứng: khối cel đặc, 3 tông + viền cùng màu, không cộng sáng; đồng Đông Sơn chỉ cho tuyệt chiêu/lên cấp/tiến hóa; đỏ tía chỉ cho cảnh báo của quái",
     "Màu: concept là chuẩn; ΔE vùng ≤5 (vùng lớn ≤3), độ bão hòa không giảm quá 8%, tương phản ≥90%"],
    hu,
    ["Thư viện mưa, sương, khói, bụi, lá rơi dùng lại được cho phim", "1 file preset ánh sáng theo giờ (sáng, trưa, chiều, đêm, mưa) + LUT",
     "Hiệu ứng phim đã duyệt (cảnh 22 còn chờ duyệt)"])

# ---------------- 7. ÂM THANH ----------------
SFX = "banh bi_danh cat chim da dan dua gay giao gio hac hoi_mau keo la le_to len_cap lua mua no no_ban no_lon nui nuoc nut phep quet riu roi rui_bay set ten thoc trang tre tre_dam trieu_hoi trong trum_ra trung trung_manh vay_quanh vo_gom".split()
NHAC = "nhac_mini nhac_sanh nhac_thang nhac_thua nhac_tran nhac_trum".split()
am = [
 dict(id="am-sfx-game", ten=f"Tiếng động game ({len(SFX)} tiếng, tự tổng hợp)", loai="SFX", trang_thai="chinh-thuc (duyệt 25/11)",
      danh_sach=SFX, tep={"thu_muc": "mac:tram-trung-godot/assets/am-thanh/", "cong_cu": "mac:tram-trung-godot/cong-cu/tao_am_thanh.py",
      "demo": "pf:tram-trung-godot/am-thanh/demo-am-thanh.mp4"}, thieu=[]),
 dict(id="am-nhac-game", ten="Nhạc game ngũ cung (6 bản: sảnh, trận, trùm, thắng, thua, mini game)", loai="nhạc", trang_thai="chinh-thuc",
      danh_sach=NHAC, tep={"thu_muc": "mac:tram-trung-godot/assets/am-thanh/"}, thieu=[]),
 dict(id="am-tron-phim", ten="Trộn âm phim thử (cảnh 22)", loai="mix", trang_thai="thu-nghiem",
      tep={"script": "pf:phim-thu/code/tron_am2.py", "am": "pf:phim-thu/code/am22c.wav"}, thieu=[]),
 dict(id="am-lo-ren", ten="Âm cảnh lò rèn", loai="ambience", trang_thai="thu-nghiem",
      tep={"thu_muc": "mac:xuong-nhan-vat/thu/giong/lo-ren/", "script": "mac:xuong-nhan-vat/scripts/am_thanh_canh.py"}, thieu=[]),
]
kho("am", "Kho âm thanh",
    "Tiếng động (foley, SFX), âm nền theo nơi chốn, nhạc ngũ cung và chủ đề nhân vật, mẫu trộn âm.",
    "am",
    ["Quy trình: skill dat-co-tich-phim-tieng-dong, dat-co-tich-phim-am-nen, dat-co-tich-phim-am-nhac (chuẩn −14 LUFS)"],
    am,
    ["Âm nền theo nơi chốn (đầm đêm, làng trưa, rừng, mưa, hang yêu, dưới nước): chưa có kho file",
     "Nhạc chủ đề riêng 12 tướng: chưa có", "Foley có giấy phép (nước, tre, gỗ, đồng, bước chân): chưa gom",
     "Mẫu trộn âm chuẩn cho Shorts và phim 5 phút"])

# ---------------- 8. CỐT TRUYỆN & THẾ GIỚI ----------------
ct = [
 dict(id="ct-kinh-thu-the-gioi", ten="Kinh thư thế giới (đa thế giới, dòng thời gian 8 thời kỳ, ~50 truyện chưa dùng)", loai="luật thế giới",
      trang_thai="cho-duyet", tep={"trang": A("U9yagNcCRfAeg6AqBySouh")}, thieu=[]),
 dict(id="ct-tieu-thuyet", ten="Tiểu thuyết Trống Đồng Mẹ: cốt truyện + 9 cảnh giới", loai="tiểu thuyết", trang_thai="cho-duyet (Phần I duyệt, Phần II chờ duyệt)",
      tep={"trang": A("EptjJb41VjMph2XcBp2QJp"), "so_nhat_quan": "pf:dat-co-tich/tieu-thuyet/so-nhat-quan.md",
           "tom_tat_chuong": "pf:dat-co-tich/tieu-thuyet/tom-tat-chuong.md", "tu_dien": "pf:dat-co-tich/tieu-thuyet/tu-dien.md"}, thieu=[]),
 dict(id="ct-tai-lieu-tac-pham", ten="Tài liệu tác phẩm Trăm Trứng (nhân vật, gameplay, cốt truyện)", loai="hồ sơ",
      trang_thai="chinh-thuc", tep={"trang": A("UzsDNvCXg8b4o38g481i39")}, thieu=[]),
 dict(id="ct-the-nhan-vat", ten="Bộ thẻ 12 nhân vật", loai="hồ sơ nhân vật", trang_thai="chinh-thuc", tep={"trang": A("DVQLa1oJPpQhad2cHbgie6")}, thieu=[]),
 dict(id="ct-ky-nang-12-tuong", ten="Bảng kỹ năng 12 tướng", loai="game", trang_thai="chinh-thuc", tep={"trang": A("R9vk9xcDqm9kPcMEJHmwRp")}, thieu=[]),
 dict(id="ct-thiet-ke-nhan-vat-goc", ten="Thiết kế nhân vật 3D gốc Lạc Việt (bảng màu, biểu tượng)", loai="thiết kế", trang_thai="tham-khao",
      tep={"trang": A("6D85EcCX8KLuEfMYm1Zhjt")}, thieu=[]),
 dict(id="ct-cot-truyen-giu-chan", ten="Trăm Trứng 1.0: cốt truyện giữ chân + mini game", loai="game", trang_thai="chinh-thuc",
      tep={"trang": A("D8a2N2BGwmn9Q3SRms7jh7")}, thieu=[]),
 dict(id="ct-lang-co-tich-series", ten="Làng Cổ Tích: series phim 5 phút", loai="phim", trang_thai="chinh-thuc (đã chọn hướng sitcom)",
      tep={"trang": A("PPsCRDB4J7M7Wj6aF9h4LT"), "kich_ban_tap_01": "mac:lang-co-tich/tap-01/ma-nguon/kich_ban.py"}, thieu=[]),
 dict(id="ct-chien-luoc-video", ten="Chiến lược video + kênh @datcotich", loai="kênh", trang_thai="chinh-thuc",
      tep={"trang": A("8VFhUXtuu7VfdYbVWbheno"), "lich_dang": "pf:kenh-youtube/tu-dong/lich-dang.csv",
           "brand": "pf:kenh-youtube/brand/", "caption": "pf:tieu-de-caption-hashtag.md"}, thieu=[]),
 dict(id="ct-ban-quyen", ten="Hồ sơ đăng ký quyền tác giả", loai="pháp lý", trang_thai="chinh-thuc",
      tep={"trang": A("7U6k6Khko4tTpu5pBkJa6r"), "hinh": "pf:ban-quyen/hinh/"}, thieu=[]),
 dict(id="ct-gong-giu-lang", ten="Gióng: Giữ Làng (đóng băng)", loai="game", trang_thai="ngung (đóng băng)",
      tep={"kich_ban": A("K8Bo2KPJKvuTgh6GYbXNub"), "web": "pf:giong-webgame/giong-giu-lang.html"}, thieu=[]),
 dict(id="ct-ho-so-nhan-vat", ten="Hồ sơ nhân vật thống nhất (1 mục/nhân vật: hệ, vai, kỹ năng, ngoại hình, vũ khí, giọng, model chuẩn)",
      loai="hồ sơ nhân vật", trang_thai="chinh-thuc (gom tự động từ nguồn đã chốt)",
      tep={"json": "mac:kho-chi-muc/ho-so-nhan-vat.json", "script": "mac:kho-chi-muc/ho_so_nhan_vat.py"},
      ghi_chu="Sinh lại bằng ho_so_nhan_vat.py sau khi sửa chi-muc.json hoặc hero_data.gd", thieu=["Chưa có tính cách, quan hệ, câu cửa miệng"]),
 dict(id="ct-ban-do-tong-the", ten="Bản đồ tổng thể dự án (5 tuyến, mốc Trung thu 2027)", loai="lộ trình", trang_thai="chinh-thuc",
      tep={"ghi_chu": "xem memory dat-co-tich-ban-do-tong-the"}, thieu=[]),
]
kho("ct", "Kho cốt truyện và thế giới",
    "Luật thế giới, dòng thời gian, hồ sơ nhân vật, kho truyện chưa dùng, kịch bản và mẫu kịch bản.",
    "(mới, ngoài 8 nhóm Bộ gốc)",
    ["Kinh thư thế giới là luật gốc; tiểu thuyết dùng sổ nhất quán", "Đối tượng game: 13+"],
    ct,
    ["Hồ sơ nhân vật: còn thiếu tính cách, quan hệ, câu cửa miệng (phần ngoại hình, hệ, kỹ năng, giọng, model đã gom)",
     "Mẫu kịch bản chuẩn cho Shorts, phim 5 phút, cắt cảnh game", "Bảng luật thế giới dạng máy đọc được để tự kiểm tra kịch bản",
     "Kinh thư thế giới và Phần II tiểu thuyết: chưa duyệt"])

# ---------------- 9. TRANG PHỤC (thêm 28/11) ----------------
_tp = json.load(open("../trang-phuc/tp-bo-suu-tap.json", encoding="utf-8"))
kho("tp", "Kho trang phục Việt cổ",
    "Bộ thay đồ theo thời kỳ (Đông Sơn, Lý, Trần, Lê sơ, Lê trung hưng) × tầng lớp; tách 9 khe bộ phận (mu, toc, than, ngoai, dai, giay, trang_suc, dau_an, dao_cu) dùng chung rig 46 xương.",
    "tp (+ bp bộ phận)",
    ["Danh mục: mac:trang-phuc/tp-bo-suu-tap.json (nguồn sinh: mac:trang-phuc/du-lieu.js)",
     "Trang duyệt: " + A("NTTAZTirKGRsR6izguMQh7"),
     "Luật: dựa hiện vật/sử liệu Việt; mức A hiện vật, B sử liệu, C phục dựng phải ghi rõ"],
    [dict(id=b["id"], ten=b["ten"], loai="bo-trang-phuc/" + b["tang_lop"], thoi_ky=b["thoi_ky"],
          trang_thai="de-xuat", muc_bang_chung=b["muc"],
          tep={"danh_muc": "mac:trang-phuc/tp-bo-suu-tap.json", "trang_duyet": A("NTTAZTirKGRsR6izguMQh7")},
          tag=["trang-phuc", b["thoi_ky"], b["tang_lop"]]) for b in _tp["bo"]],
    ["Chưa có concept 2D trên ma-nơ-canh cho bộ nào",
     "Chưa có thân chuẩn 3 cỡ (trẻ/nữ/nam) và vòng cổ chuẩn để lắp đầu Tripo",
     "Chưa dựng Tripo, chưa tách khe, chưa gắn xương",
     "Mục C (giáp Lý–Trần, hậu phi Lý–Trần, màu phẩm Lê sơ) chờ tài liệu: Đại Việt Cổ Phong 2024, Dệt nên triều đại 2018"])

LUAT = [
 ("Phong cách", "Chibi Pop Mart (đầu to tròn, mắt to long lanh, má phúng phính, khối mềm, mảng màu sạch), chung cho game và phim", "memory 26/11"),
 ("Khóa concept", "3D phải bám concept: bóng dáng IoU ≥0,9 so với concept trước/nghiêng; đường nét mặt đo từ concept", "memory 26/11 22:00"),
 ("Màu", "Concept là chuẩn màu: ΔE vùng ≤5 (vùng lớn ≤3), bão hòa ≥ −8%, tương phản ≥90%, lệch viền ≤2 px", "memory 27/11 12:40"),
 ("Render", "Preset chung AgX Punchy, key/fill/rim, tăng bão hòa, ffmpeg gắn bt709 (chống nhạt màu)", "memory 27/11 01:45"),
 ("Kiến trúc, đạo cụ", "Theo nguyên bản Việt, nhất là thời Lý, Trần; không kiểu Trung Quốc chung chung", "luật 27/11 17:49"),
 ("Vũ khí", "Gióng = tre đằng ngà; An Dương Vương = nỏ liên châu (lẫy vuốt Kim Quy)", "memory 27/11 01:45"),
 ("Thú cưỡi", "Người + thú một khối, chung bộ xương; luôn có 2 bản (có thú / không thú)", "memory dat-co-tich-thu-cuoi"),
 ("Giọng", "Mỗi nhân vật có tên một giọng duy nhất cho mọi kênh; không dùng lại giọng giữa các nhân vật có tên", "quyết định 28/11 10:10"),
 ("Phim", "Mọi hình ảnh phim dựng bằng 3D", "memory dat-co-tich-phim-tu-tieu-thuyet"),
 ("Chim Lạc", "Linh thiêng, chuẩn Đông Sơn, uy nghi; có bản chibi riêng", "memory dat-co-tich-chim-lac"),
 ("Đối tượng", "Trăm Trứng cho 13+; không ảnh hưởng nội dung phim", "quyết định 27/11"),
 ("Trang phục", "Dựa hiện vật, sử liệu Việt từng thời; nam Lý–Trần tóc ngắn/cạo; không mũ miện, long bào kiểu Minh–Thanh; ghi rõ mức A/B/C", "kho tp 28/11"),
 ("Tripo", "Mỗi lần Generate tốn credit phải có câu đồng ý gõ tay trong luồng", "memory 27/11 09:05"),
]

out = dict(
  ten="Chỉ mục kho tài nguyên Đất Cổ Tích", phien_ban="1.1", cap_nhat=datetime.date.today().isoformat(),
  goc_duong_dan={"mac": "~/Downloads/ClaudeCode/", "cit": "~/CitVoiceStudio/", "pf": "/mnt/project-files/ (thư mục chung dự án)"},
  trang_thai_hop_le=["chinh-thuc","thu-nghiem","tam","cho-duyet","de-xuat","tham-khao","ban-cu","ngung"],
  quy_uoc_id="<kho>-<loai>-<ten> (chữ thường, không dấu); kho: nv gi bc dc dt hu am ct tp",
  cach_dung=["Mọi yêu cầu đối chiếu (thiết kế, màu, giọng, luật thế giới) tra file này trước",
             "Thêm tài sản mới: thêm 1 mục vào kho tương ứng, rồi chạy kiem_tra_chi_muc.py",
             "Không di chuyển file gốc; chỉ mục trỏ tới vị trí hiện có"],
  luat_doi_chieu=[dict(chu_de=a, luat=b, nguon=c) for a, b, c in LUAT],
  kho=KHO)
json.dump(out, open("chi-muc.json", "w"), ensure_ascii=False, indent=1)
print(sum(len(k["muc"]) for k in KHO), "mục", sum(len(k["thieu"]) for k in KHO), "nhóm thiếu")
