---
name: "dat-co-tich-dich-tieng-anh"
description: "Dịch tiếng Anh cho game Trăm Trứng Phiêu Lưu và phim, Shorts Đất Cổ Tích, giữ đúng tên riêng, xưng hô, thành ngữ, văn hoá Việt. Dùng khi dịch chuỗi game, thoại, phụ đề, trang Steam."
---

# Dịch tiếng Anh Đất Cổ Tích

Mục tiêu: người chơi nói tiếng Anh hiểu ngay, nhưng vẫn nghe ra đây là truyện Việt, không bị "Trung Hoa hoá" hay "Nhật hoá". Nguồn gốc luôn là bản tiếng Việt; tiếng Anh là bản dịch, không viết lại cốt truyện.

## 0. Trước khi dịch
1. Đọc bảng thuật ngữ mục 2 của skill này và file thuật ngữ gốc `~/Downloads/ClaudeCode/dich-thuat/thuat-ngu-en.csv` (nếu đã có; nếu chưa, tạo từ mục 2). Thuật ngữ trong file thắng skill khi khác nhau.
2. Tra skill `dat-co-tich-chi-muc-kho` (ho-so-nhan-vat.json) cho tên, vai, nội tại, kỹ năng chuẩn của nhân vật.
3. Lấy chuỗi từ code: `scripts/hero_data.gd` (tên, vai, nội tại, 3 kỹ năng), `scripts/game_data.gd` (thẻ bài: ten, mo_ta theo cấp), `scripts/chuong_data.gd` (tên chương, tên màn, su_kien, THOAI), các `.text = "..."` trong `sanh.gd`, `hud.gd`, `ui.gd`, `main.gd`, mini game.
4. Mỗi chuỗi phải biết ngữ cảnh: ai nói, nói với ai, hiện ở đâu (tên thẻ, mô tả, nút, thoại, phụ đề) và giới hạn độ dài.

## 1. Ba tầng xử lý từ ngữ
| Tầng | Cách làm | Áp dụng cho |
|---|---|---|
| A. Giữ nguyên, có dấu | Viết đúng tiếng Việt có dấu, không phiên âm, không bỏ dấu | Tên người, tên thần, tên đất (Thánh Gióng, Âu Cơ, Văn Lang, Tản Viên), câu thần chú (Khắc nhập! Khắc xuất!), món ăn đặc trưng (bánh chưng, bánh giầy) |
| B. Giữ + chú thích | Lần đầu xuất hiện: tên Việt kèm cụm tiếng Anh ngắn. Sau đó chỉ một trong hai | Chim Lạc, trống đồng, Loa Thành, Kim Quy, Ba Tinh, nón lá, đình |
| C. Dịch hẳn | Dịch nghĩa, gọn, dễ hình dung | Quái thường, đồ vật thường, chỉ số, nút bấm, mô tả kỹ năng |

Quy tắc phụ:
- Không bao giờ bỏ dấu tên riêng trong game, phim, phụ đề. Chỉ bỏ dấu ở chỗ máy không cho dấu (tên file, id, URL, thẻ tìm kiếm Steam) và khi đó thêm cả bản có dấu ở nơi hiển thị.
- Font phải hiển thị đủ dấu tiếng Việt cả ở bản EN (Ơ, Ư, Đ, dấu chồng như ữ, ặ). Kiểm tra bằng ảnh chụp.
- "Chú thích" trong UI chật thì đưa vào sổ tay (codex) hoặc tooltip, không nhồi vào tên thẻ.
- Danh hiệu đứng trước tên (Thánh, Chú, Anh, Cô, Mẹ) là một phần của tên: giữ "Thánh Gióng", "Chú Cuội", "Anh Khoai", "Cô Út". Không dịch thành "Saint Gióng", "Uncle Cuội" trong tên; nghĩa đó đi vào danh xưng phụ (epithet).

## 2. Bảng thuật ngữ chuẩn (v1)

### 2a. Tên game, thế giới
| Tiếng Việt | Tiếng Anh | Ghi chú |
|---|---|---|
| Trăm Trứng Phiêu Lưu | Trăm Trứng: The Hundred Eggs | Đã chốt 29/11. Logo giữ tên Việt, phụ đề tiếng Anh |
| Đất Cổ Tích | Đất Cổ Tích, the Land of Fairy Tales | Tên kênh, thế giới |
| Văn Lang | Văn Lang | Lần đầu: "the kingdom of Văn Lang" |
| Trống Đồng Mẹ | the Mother Drum (Trống Đồng Mẹ) | Tiểu thuyết, phim |
| trống đồng | bronze drum | Thuật ngữ bảo tàng chuẩn: "Đông Sơn bronze drum" |
| trứng tiên / bọc trăm trứng | fairy eggs / the sac of a hundred eggs | |
| con Lạc (con nở từ trứng) | Lạc chick | |
| chim Lạc | Lạc bird | Chim thiêng Đông Sơn. KHÔNG dịch phoenix, crane, heron |
| hệ Kim Mộc Thủy Hỏa Thổ | Metal, Wood, Water, Fire, Earth | |
| thóc (tiền, kinh nghiệm) | rice grains / Grain | Nút và số: "Grain" |
| hội làng | village festival | |
| đình | communal house (đình) | Không dịch temple, pagoda |
| chùa | pagoda | Phật giáo |
| đền | temple / shrine | Thờ thần, anh hùng |
| Ông Trời | the Sky Lord | Không dịch God |
| Ngọc Hoàng | the Jade Emperor | |
| Tết | Tết (Lunar New Year) | Không viết Chinese New Year |
| Trung thu | Mid-Autumn Festival (Tết Trung thu) | |

### 2b. 12 anh hùng v1.0 (tên giữ nguyên, danh xưng phụ để giới thiệu)
| Tên | Danh xưng phụ (epithet) | Vai (role) |
|---|---|---|
| Thánh Gióng | the Boy Who Grew into a Giant | Frontline Fighter |
| Âu Cơ | Mother of the Hundred Eggs | Summoner |
| Thạch Sanh | the Woodcutter Hero | Boss Hunter |
| Sơn Tinh | Lord of the Mountains | Builder, Tank |
| An Dương Vương | King of Cổ Loa | Tower Archer |
| Cóc | the Toad Who Sued the Sky | Caller, Rainmaker |
| Tấm | the Golden Oriole Girl | Healer |
| Chú Cuội | the Man on the Moon | Healer, Mobile |
| Mai An Tiêm | the Watermelon Castaway | Economy, Traps |
| Lang Liêu | the Rice-Cake Prince | Economy, Buffer |
| Anh Khoai | the Hundred-Knot Farmhand | Crowd Control |
| Chử Đồng Tử | the Fisherman Saint | Shapeshifter, Defender |
Đợt 2: Cô Út, Đam San, Liễu Hạnh, Pháp Vân, Sọ Dừa, Thiên Y A Na: giữ tên có dấu; danh xưng phụ làm khi có hồ sơ. Đam San (Ê Đê), Thiên Y A Na (gốc Chăm Po Nagar): cần người am hiểu văn hoá đó duyệt.

### 2c. Thần, quái, trùm
| Tiếng Việt | Tiếng Anh |
|---|---|
| Lạc Long Quân | Lạc Long Quân, the Dragon Lord (không viết Dragon King) |
| Ba Tinh | the Three Fiends (Ba Tinh) |
| Ngư Tinh / Mộc Tinh / Hồ Tinh | Ngư Tinh, the Fish Fiend / Mộc Tinh, the Tree Fiend / Hồ Tinh, the Fox Fiend |
| Kim Quy | Kim Quy, the Golden Turtle |
| Tôm Yêu, Cua Gốm, Nấm Độc, Dây Leo, Dơi Đá, Cáo Đất | Imp Shrimp, Clay Crab, Toxic Shroom, Snare Vine, Stone Bat, Dust Fox |
| quái tinh anh / trùm | Elite / BOSS |

### 2d. Vũ khí, đồ vật, phép
| Tiếng Việt | Tiếng Anh | Ghi chú |
|---|---|---|
| tre đằng ngà | Ivory Bamboo | Vũ khí CHÍNH của Gióng (luật 27/11) |
| roi sắt | Iron Rod | Vũ khí phụ của Gióng (chốt 29/11), có thể phát triển ở bản sau; tre đằng ngà vẫn là vũ khí chính |
| ngựa sắt | Iron Horse | |
| nỏ thần | Divine Crossbow (Nỏ Thần) | |
| nỏ liên châu | Chain-Shot Crossbow (Nỏ Liên Châu) | Bắn nhiều mũi một lúc, lẫy móng Kim Quy (Golden Turtle claw trigger) |
| Loa Thành / Cổ Loa | Cổ Loa Citadel (spiral citadel) | |
| niêu cơm Thạch Sanh | Thạch Sanh's Endless Rice Pot | |
| bọc điều | red silk bundle | |
| nón lá / nón thần | conical hat (nón lá) / Magic Nón | |
| Voi Chín Ngà, Gà Chín Cựa | Nine-Tusk Elephant, Nine-Spur Rooster | Lễ vật cầu hôn Mị Nương |
| lá đa cải tử | Life-Giving Banyan Leaf | |
| cây tre trăm đốt | Hundred-Knot Bamboo | |
| Khắc nhập! / Khắc xuất! | giữ nguyên; mô tả: "Join up!" / "Fall apart!" | Thần chú, như "Abracadabra" |
| đầm Nhất Dạ | One-Night Marsh (Nhất Dạ) | |
| bánh chưng / bánh giầy | bánh chưng (square rice cake) / bánh giầy (round rice cake) | Tên thẻ: Bánh Chưng, Bánh Giầy |
| dưa đỏ | watermelon | |
| quả thị | thị fruit (golden persimmon) | |
| chim vàng anh | golden oriole | |

### 2e. Từ hệ thống UI
| Việt | Anh | | Việt | Anh |
|---|---|---|---|---|
| máu | HP | | sát thương | damage |
| hồi máu | heal | | khiên | shield |
| choáng | stun | | làm chậm | slow |
| chí mạng | critical hit | | xuyên | pierce |
| hồi chiêu | cooldown | | cấp | Level / Lv |
| nội tại | Passive | | chiêu cuối | Ultimate |
| thẻ thường / hiếm / thần | Common / Rare / Mythic | | dân quân / công trình | Militia / Structure |
| tướng | Hero | | chương / màn | Chapter / Stage |
| hạ (số quái hạ) | Kills | | kỷ lục | Best |
| bỏ qua | Skip | | hồi sinh | Revive |

## 3. Xưng hô Việt sang tiếng Anh
Tiếng Anh chỉ có I/you, nên quan hệ phải chuyển sang cách gọi, giọng điệu và từ ngữ.
| Cặp xưng hô | Cách chuyển |
|---|---|
| mẹ / con (Âu Cơ với các anh hùng) | "Mother" / "my child", "little one"; Âu Cơ gọi tên kèm "my dear" |
| con / mẹ | "Mother", không dùng "Mom" (trang trọng cổ tích) |
| anh / em, chị / em | gọi tên hoặc "brother", "sister" khi cần nhấn tình thân; không dịch máy móc mọi câu |
| tôi / cậu (bạn đồng hành) | thân, đời thường: contractions (I'm, don't), gọi tên |
| ta / ngươi (yêu quái, vua) | trang trọng, cổ: "I" nhưng câu kẻ cả, "mortal", "you fools"; không dùng thee/thou |
| chú / cháu, ông / cháu | "Uncle", "Grandpa" khi là cách gọi; "kid" khi thân |
| thần / bệ hạ | "Your Majesty" |
Tiếng gọi "ơi" ("Gióng ơi"): "Gióng!" hoặc đặt tên đầu câu, không viết "Oi".

## 4. Giọng từng nhân vật (khớp giọng đọc trong skill dat-co-tich-giong-noi)
| Nhân vật | Giọng tiếng Anh |
|---|---|
| Thánh Gióng | Cậu bé gan dạ: câu ngắn, hô hào, dấu chấm than vừa phải |
| Âu Cơ | Mẹ hiền, ấm: câu dịu, mệnh lệnh nhẹ ("Stay close, my child.") |
| Thạch Sanh | Hiền, chất phác, che chở: từ đơn giản, không khoe |
| Sơn Tinh | Chúa núi tự hào: mệnh lệnh ngắn, âm nặng |
| An Dương Vương | Vua trẻ: trang trọng, tự tin, nói "we" khi là vua ra lệnh |
| Cóc | Lém lỉnh, liều: câu nhanh, đùa, hơi tếu (giọng miền Nam) |
| Tấm | Hiền, chân thành, nhỏ nhẹ |
| Chú Cuội | Nói nhiều, hay chống chế: "Well... mostly true." |
| Mai An Tiêm | Tự lực, thực tế, kiệm lời |
| Lang Liêu | Hiếu thảo, trầm, khiêm tốn |
| Anh Khoai | Thật thà, ít chữ, thôn quê |
| Chử Đồng Tử | Điềm tĩnh, hiền, hơi huyền bí |
| Ngư Tinh / Mộc Tinh / Hồ Tinh | Khoác lác ầm ĩ / chậm, kẽo kẹt / ngọt ngào, xảo trá |
| Người kể (ke) | Giọng sách truyện: câu gọn, thì hiện tại hoặc quá khứ thống nhất theo cảnh |
| Con Lạc / Út | Hồn nhiên, tò mò, trẻ |
Đối tượng 13+: không chửi thề, không tiếng lóng mạng (lol, bro), không meme.

## 5. Thành ngữ, ca dao, chơi chữ
1. Thành ngữ có tương đương tiếng Anh tự nhiên thì dùng ("biết như lòng bàn tay" → "know it like the back of my hand").
2. Thành ngữ gắn với chính truyện Việt thì giữ hình ảnh gốc ("nói dối như Cuội" → "lies like Cuội", vì Cuội đang đứng đó, chơi chữ còn nguyên).
3. Ca dao, câu đố, câu hát: dịch nghĩa trước, giữ nhịp ngắn; chỉ gieo vần khi không phải đổi nghĩa. Bản phụ đề phim có thể hiện câu Việt gốc in nghiêng phía trên.
4. Không thay bằng thành ngữ phương Tây có hình ảnh lạ văn hoá (Bible, Halloween, cowboy).
5. Ghi mọi chơi chữ khó vào cột `_ghi_chu` để người soát biết.

## 6. Tránh "Trung hoá", "Nhật hoá"
- Không dùng: qi, chi, kung fu, ninja, samurai, dojo, sensei, yokai, xianxia, dao (đạo) như từ thường, "Dragon King" cho Lạc Long Quân, "Chinese" cho đồ Việt.
- Kiến trúc, đồ vật lấy tên Việt hoặc mô tả trung tính (communal house, Lý-dynasty lion-dog "nghê", không viết "Chinese lion", "foo dog").
- Cảnh giới tu luyện trong tiểu thuyết: dịch theo nghĩa Việt của từng cảnh giới, không mượn bộ từ tiên hiệp Trung Quốc.

## 7. Độ dài chuỗi UI
| Chỗ hiển thị | Giới hạn EN (ký tự, tham khảo) |
|---|---|
| Nút | ≤ 12 |
| Tên kỹ năng | ≤ 18 |
| Tên thẻ bài | ≤ 20 |
| Mô tả thẻ theo cấp | ≤ 48 (một dòng) |
| Mô tả thẻ chính | ≤ 80 (tối đa 2 dòng) |
| Nội tại | ≤ 110 |
| Thoại một khung | ≤ 140 (tối đa 3 dòng) |
| Bảng tên trùm | ≤ 24 |
Đo bằng độ rộng điểm ảnh ở cỡ font thật khi có thể, ký tự chỉ là ước lượng. Quá giới hạn thì rút câu, không thu nhỏ font. Số thập phân đổi dấu phẩy thành dấu chấm (0,6 → 0.6). Giữ nguyên mọi biến `%d`, `%s`, `%02d`, `%%`, `\n` đúng số lượng và thứ tự.

## 8. Hệ ngôn ngữ trong game (đã dựng 29/11, đa ngữ)
Game có bộ quản lý ngôn ngữ riêng; thêm ngôn ngữ KHÔNG sửa code. Đọc `ngon_ngu/README.md` trong game trước khi làm.
- Autoload `NgonNgu` (`scripts/ngon_ngu.gd`, đứng TRƯỚC `Luu` trong project.godot): đọc `ngon_ngu/ngon_ngu.cfg` (danh sách ngôn ngữ: `thu_tu`, mỗi mục `ten`, `bat`, `font`), tự nạp mọi `ngon_ngu/*.csv` lúc chạy thành Translation. Chọn ban đầu: `-- --ngon-ngu=en` > `user://cai_dat.cfg [ngon_ngu] ma` > ngôn ngữ máy > en. `NgonNgu.doi(ma)` lưu lựa chọn rồi dựng lại màn. Nút chọn ở Cài đặt > Ngôn ngữ.
- Khoá = chữ tiếng Việt gốc trong code (kiểu gettext). Ô chưa dịch tự hiện tiếng Việt. Cột `vi` là khoá, KHÔNG sửa trong CSV; đổi câu Việt thì sửa code rồi chạy trích lại.
- 6 file theo nhóm: `giao_dien`, `tuong`, `the_bai` (cả quái), `cot_truyen` (chương, màn, thoại, trang truyện, nhiệm vụ, quà), `mini_game`, `thanh_tuu` (chữ khai Steamworks, game không hiện). Cột: `vi,en,<mã khác>...,_nguon,_ghi_chu`; cột `_` là ghi chú, game bỏ qua. Xuống dòng viết `\n`. UTF-8.
- CSV có file `.csv.import` nội dung `importer="keep"` để Godot không biến thành .translation (game tự đọc, bản xuất vẫn có file).
- project.godot phải có `[internationalization] locale/fallback="vi"`, và NgonNgu nạp cả bảng vi (chữ -> chính nó). Thiếu thì locale vi vẫn hiện tiếng Anh vì Godot lấy en làm dự phòng.
- Trong code: Label/Button nhận chữ khớp khoá thì Godot tự dịch. Chữ ghép số phải `tr("Cấp %d") % n`; tên trong dữ liệu chèn vào câu phải `tr(d["ten"])`; `.to_upper()` làm SAU `tr()`. Hàm tĩnh không có `tr()`: dùng `GameData._t()` (bọc `String(TranslationServer.translate(s))`; không bọc String thì lỗi "inferred from Variant"). Câu ghép bằng `+` nên đổi thành một khoá có `%s` để tiếng khác đổi được trật tự.
- Công cụ: `python3 cong-cu/trich_chuoi.py [--them]` tìm chữ mới trong code, tự thêm dòng vào đúng CSV; `python3 cong-cu/kiem_tra_ngon_ngu.py [--ma en]` báo thiếu dịch, biến `%` lệch, số dòng lệch, từ cấm, tên mất dấu, chữ quá dài, chữ code chưa có trong CSV.
- Thêm ngôn ngữ: thêm mã vào `thu_tu` + mục `[ma]` (`bat=false`) trong cfg, thêm cột vào 6 CSV, kiểm tra hết lỗi thì `bat=true`. Tiếng Trung, Nhật, Hàn, Thái cần font riêng ở `font=`.
- Chạy thử, chụp màn: `-- --ngon-ngu=en --moi --mo-het --chup-sanh=<tiền tố>`; trận `--tu-choi --man=1-10 --chup=<tiền tố>`; mini `--mini=<id> --chup-mini=<tiền tố>`. Trên cloud: tải Godot 4.7.2 linux + `xvfb-run`.
- Phim, Shorts: phụ đề SRT, xem dưới.
- Phụ đề phim, Shorts: SRT UTF-8, ≤ 42 ký tự mỗi dòng, ≤ 2 dòng, ≤ 17 ký tự mỗi giây.

## 9. Quy trình dịch một đợt
1. Trích chuỗi: `cong-cu/trich_chuoi.py --them` (chỉ đọc code, chạy nhẹ). Dịch thẳng vào cột ngôn ngữ trong `ngon_ngu/*.csv`; cột `_nguon` cho biết chữ nằm ở đâu.
2. Dịch theo cụm: một nhân vật, một chương, một loại thẻ cùng lúc để giữ giọng.
3. Tự kiểm tra bằng script: thiếu chuỗi, biến `%` lệch, vượt giới hạn, thuật ngữ sai so với bảng mục 2, từ cấm mục 6, tên riêng mất dấu, dấu gạch ngang dài.
4. Dịch ngược ngẫu nhiên 10% chuỗi sang tiếng Việt để bắt lệch nghĩa.
5. Làm trang Artifact duyệt: bảng Việt | Anh | ngữ cảnh, kèm ảnh chụp game bản EN. Người dùng duyệt trong chat dự án.
6. Soát bản ngữ: người nói tiếng Anh bản ngữ (playtester hoặc thuê) đọc trong ngữ cảnh ảnh chụp, đánh dấu câu gượng. Ghi tên người soát và ngày vào cột ghi chú.
7. Soát văn hoá: người Việt am hiểu văn hoá đọc bản EN, kiểm tra mục 6 và tên riêng; nội dung Chăm, Ê Đê cần người của cộng đồng đó.
8. Nhập Godot, chụp mọi màn hình ở locale en, kiểm tra tràn chữ và font dấu.
9. Cập nhật file thuật ngữ; thuật ngữ mới chốt thì đề xuất thêm vào mục 2 của skill này bằng propose_skills (kind=improvement).

## 10. Trang Steam và kênh
- Tên game trên Steam giữ tên Việt có dấu + phụ đề tiếng Anh; thêm bản không dấu vào thẻ tìm kiếm.
- Mô tả ngắn tiếng Anh ≤ 300 ký tự, nêu "Vietnamese folk tales" ngay câu đầu.
- Tiêu đề YouTube, Shorts song ngữ: tiếng Việt trước, " | " rồi tiếng Anh.

## 11. Mẫu đã duyệt (cập nhật khi người dùng chốt)
| Việt | Anh |
|---|---|
| Gióng ơi, trứng là con của cả làng. Con giúp mẹ mang các em về nhé. | Gióng, these eggs are children of the whole village. Help me bring your little siblings home. |
| Mẹ cứ yên tâm. Một quả cũng không để lại cho yêu quái! | Don't worry, Mother. Not a single egg stays with those fiends! |
| Cả làng bảo chú nói dối như Cuội đấy. | The whole village says you lie like Cuội. |
| Lần này tôi nói thật mà. À... gần như thật. | I'm telling the truth this time! Well... mostly. |

## 12. Lỗi đã gặp và cách xử lý
(Thêm dòng "vấn đề → cách xử lý" mỗi khi gặp, theo luật dự án.)
- Chọn tiếng Việt mà game vẫn hiện tiếng Anh → Godot lấy fallback en; đặt `locale/fallback="vi"` và nạp bảng vi tự ánh xạ.
- `var x := TranslationServer.translate(...) if ... else ""` lỗi Variant → bọc `String(...)` (dùng `GameData._t`).
- Bộ kiểm tra báo nhầm "biến lệch" ở "+20% sát thương" (đọc thành `% s`) → regex biến không nhận cờ khoảng trắng.
- Sửa code game trên Mac khi luồng khác cũng sửa → đối md5 bản Mac với bản gốc đã chép trước khi ghi, sao lưu vào `sao-luu-truoc-ngon-ngu/`, ghi xong đối md5 lại.