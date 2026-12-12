# -*- coding: utf-8 -*-
# Minh hoạ: Nhóm Quốc gia & Việt Nam + Nhóm Tư duy
VIS = {
# =============================================================== NHÓM 4
"Vì sao có nước hoá rồng": dict(
 bar=dict(t="GDP bình quân đầu người năm 2023 (USD, làm tròn)", u=" USD",
          d=[("Singapore", 84700, "#0f766e"), ("Hàn Quốc", 33100, "#1d6fb8"), ("Malaysia", 11600, "#e0a100"), ("Thái Lan", 7200, "#e0a100"),
             ("Việt Nam", 4300, "#c8102e"), ("Philippines", 3700, "#7b2cbf")], note="nguồn: Ngân hàng Thế giới, làm tròn"),
 ch=[("Thể chế", "bảo vệ quyền tài sản, cạnh tranh công bằng"), ("Ruộng đất", "nông dân sở hữu, thâm canh"), ("Xuất khẩu có kỷ luật", "doanh nghiệp được hỗ trợ phải cạnh tranh thế giới"),
     ("Vốn đúng chỗ", "tín dụng vào sản xuất, không vào đầu cơ"), ("Kết quả", "năng suất tăng liên tục → thu nhập cao")]),

"Chu kỳ lớn của đế chế": dict(
 tl=[("1600s", "!Hà Lan đỉnh cao: VOC, Sở giao dịch Amsterdam, đồng guilder"), ("1780–1784", "Hà Lan thua Anh, VOC kiệt quệ"), ("1799", "VOC phá sản"),
     ("1815–1914", "!Anh đỉnh cao: hải quân, công nghiệp, đồng bảng"), ("1914–1956", "Hai thế chiến, nợ nần; Suez 1956"), ("1945–nay", "!Mỹ: đồng USD, phố Wall"),
     ("1978–nay", "Trung Quốc trỗi dậy")],
 ch=[("1. Giáo dục", "nền móng đầu tiên"), ("2. Đổi mới & cạnh tranh", "công nghệ, năng suất"), ("3. Thương mại & sản lượng", "chiếm thị phần thế giới"),
     ("4. Quân sự & tài chính", "bảo vệ tuyến thương mại, trung tâm tài chính"), ("5. Đồng tiền dự trữ", "đến sau cùng và mất đi sau cùng")]),

"Đồng bảng Anh mất ngôi": dict(
 so=dict(t="Một bảng Anh đổi bao nhiêu USD", u="USD/bảng", x=["1945", "1949", "1967", "1976"], s=[("Bảng/USD", [4.03, 2.80, 2.40, 1.70])], note="các lần phá giá 1949, 1967; khủng hoảng 1976"),
 tl=[("1945", "Anh thắng trận, nợ công ~250% GDP"), ("1946", "Vay Mỹ khoản lớn"), ("1949", "Phá giá bảng"), ("7/1956", "!Nasser quốc hữu hoá kênh Suez"),
     ("10–11/1956", "!Anh – Pháp – Israel tấn công; Mỹ chặn hỗ trợ tài chính cho bảng"), ("1/1957", "Thủ tướng Eden từ chức"), ("1967", "Phá giá lần nữa"), ("1976", "Anh phải vay IMF")],
 ch=["Nợ chiến tranh khổng lồ, đế chế tan rã", "Anh hành động quân sự không có sự đồng ý của Mỹ", "Bảng bị bán tháo, cần vay IMF – Mỹ chặn",
     "Rút quân; quyền lực chuyển hẳn sang Washington", "Ai cần tiền của người khác thì mất tự chủ"]),

"Khi bất bình đẳng và phân cực": dict(
 bar=dict(t="Nước Mỹ: ai nắm bao nhiêu tài sản (~2024, %)", u="%", d=[("10% giàu nhất", 67, "#c8102e"), ("50% nghèo hơn", 2.5, "#1d6fb8")],
          note="ước tính từ dữ liệu phân phối tài sản của Fed, làm tròn"),
 ch=[("1. Trật tự mới", "sau chiến tranh/cách mạng"), ("2. Xây thể chế", "phân chia quyền lực, luật chơi"), ("3. Hoà bình thịnh vượng", "tăng trưởng, tin tưởng"),
     ("4. Bong bóng & bất bình đẳng", "nợ cao, tài sản tăng nhanh hơn lương"), ("5. Căng thẳng", "phân cực, coi nhau là kẻ thù, luật chơi bị thách thức"),
     ("6. Đổ vỡ", "xung đột, thay đổi trật tự")]),

"Một hòn đảo không tài nguyên": dict(
 so=dict(t="GDP bình quân đầu người Singapore (USD)", u="USD", x=["1965", "1980", "1990", "2000", "2010", "2023"],
         s=[("Singapore", [516, 4928, 12766, 23853, 47237, 84734])], note="nguồn: Ngân hàng Thế giới, làm tròn"),
 tl=[("1959", "Lý Quang Diệu làm Thủ tướng (tự trị)"), ("1963", "Gia nhập Liên bang Malaysia"), ("9/8/1965", "!Bị tách khỏi Malaysia – ông khóc trên truyền hình"),
     ("1968", "!Texas Instruments mở nhà máy chỉ ~50 ngày sau quyết định"), ("1971", "Quân Anh rút"), ("1990", "Thôi chức Thủ tướng"), ("2015", "Qua đời")],
 ch=[("Điểm xuất phát", "không tài nguyên, không nước ngọt, láng giềng nghi kỵ"), ("Chiến lược", "tốt hơn xung quanh ở mọi thứ: an ninh, sạch, hiệu quả, trong sạch"),
     ("Công cụ", "đón tập đoàn đa quốc gia, nhà ở HDB, tiếng Anh, trọng dụng nhân tài"), ("Kết quả", "từ ~500 lên ~85.000 USD/người"), ("Cái giá", "hạn chế tự do báo chí, đối lập")]),

"Chống tham nhũng kiểu Singapore": dict(
 bar=dict(t="Chỉ số cảm nhận tham nhũng 2023 (điểm/100, cao = trong sạch)", d=[("Singapore", 83, "#0f766e"), ("Việt Nam", 41, "#c8102e")],
          note="Transparency International"),
 tl=[("1952", "Thành lập CPIB"), ("1959", "Lý Quang Diệu củng cố CPIB, sửa luật"), ("1986", "!Bộ trưởng Teh Cheang Wan bị điều tra, tự sát"),
     ("1994", "Gắn lương bộ trưởng với thu nhập khu vực tư"), ("2012", "Cắt lương bộ trưởng ~1/3 sau phản ứng dân"), ("2023–2024", "Bộ trưởng S. Iswaran bị điều tra, kết án")],
 ch=[("Giảm động cơ", "lương cao, cạnh tranh tư nhân"), ("Giảm cơ hội", "thủ tục minh bạch, số hoá, bớt quyền tuỳ tiện"),
     ("Tăng rủi ro", "cơ quan độc lập mạnh, tài sản bất minh là bằng chứng"), ("Làm gương", "không ai được miễn trừ"), ("Kết quả", "niềm tin nhà đầu tư → trung tâm tài chính")]),

"Nhà ở HDB và Quỹ tiết kiệm CPF": dict(
 bar=dict(t="Singapore hôm nay (%)", u="%", d=[("Hộ gia đình sở hữu nhà", 90, "#0f766e"), ("Dân số sống trong nhà HDB", 80, "#1d6fb8")], note="khoảng, làm tròn"),
 tl=[("1960", "Lập Ban Phát triển nhà ở (HDB)"), ("1961", "!Cháy Bukit Ho Swee, ~16.000 người mất nhà"), ("1964", "Chương trình 'sở hữu nhà'"),
     ("1968", "!Cho dùng tiền CPF để mua nhà"), ("1980s", "Tỷ lệ đóng CPF có lúc ~40–50% lương"), ("Nay", "Tranh luận về căn hộ thuê đất 99 năm gần hết hạn")],
 ch=["Khu ổ chuột, cháy nổ, bất ổn", "Nhà nước kiểm soát đất, xây nhà quy mô lớn", "Tiết kiệm bắt buộc CPF dùng mua nhà",
     "~90% hộ có nhà → gắn bó, ổn định", "Nhà ở là vấn đề ổn định xã hội, không chỉ kinh tế"]),

"Đổi mới bắt đầu từ 'phá rào'": dict(
 tl=[("1966–1968", "Kim Ngọc thí điểm khoán hộ ở Vĩnh Phú (bị dừng)"), ("1975–1980", "Kế hoạch hoá tập trung, hợp tác hoá cả nước, ngăn sông cấm chợ"),
     ("8/1979", "Hội nghị Trung ương 6: 'làm cho sản xuất bung ra'"), ("1980", "!Long An 'mua cao bán cao', bù giá vào lương"),
     ("1/1981", "!Chỉ thị 100: khoán sản phẩm đến nhóm và người lao động"), ("1985", "Giá – Lương – Tiền thất bại"), ("12/1986", "!Đại hội VI: Đổi mới"),
     ("4/1988", "Nghị quyết 10: khoán hộ"), ("1989", "!Xuất khẩu ~1,4 triệu tấn gạo, lạm phát giảm mạnh")],
 ch=[("Khủng hoảng", "thiếu ăn, thiếu hàng, sản xuất đình trệ"), ("Phá rào", "cơ sở, địa phương làm theo quy luật thị trường để sống"),
     ("Tổng kết", "lãnh đạo xuống khảo sát, thấy hiệu quả"), ("Hợp thức hoá", "Chỉ thị 100, Đại hội VI, Nghị quyết 10"), ("Nhân rộng", "kinh tế thị trường nhiều thành phần")]),

"Giá – Lương – Tiền 1985": dict(
 so=dict(t="Lạm phát ở Việt Nam 1985–1993 (%/năm)", u="%/năm", x=["1985", "1986", "1987", "1988", "1989", "1990", "1991", "1992", "1993"],
         s=[("Lạm phát", [91.6, 774.7, 223.1, 393.8, 34.7, 67.1, 67.5, 17.5, 5.2])], note="số liệu thường được trích dẫn, làm tròn"),
 tl=[("6/1985", "Hội nghị Trung ương 8: xoá bao cấp, cải cách giá – lương – tiền"), ("9/1985", "!Đổi tiền: 1 mới = 10 cũ, hạn chế lượng tiền mặt được đổi"),
     ("cuối 1985", "Tăng lương phải in thêm tiền → giá tăng vọt"), ("1986", "!Lạm phát ~775%"), ("12/1986", "Đại hội VI – Đổi mới"),
     ("3/1989", "!Lãi suất tiết kiệm cao hơn lạm phát (có lúc 12%/tháng), xoá bao cấp giá, thống nhất tỷ giá"), ("1989", "Lạm phát còn ~35%")],
 ch=["Hai hệ thống giá; ngân sách bù lỗ, thâm hụt", "Cải cách giá + tăng lương mà không có nguồn", "In tiền → mất niềm tin vào tiền mới → tích trữ hàng",
     "Lạm phát 3 chữ số; buộc đổi mới tư duy", "Không giải quyết thâm hụt bằng in tiền; lãi suất thực dương trị lạm phát"],
 wl=(["Người giữ hàng hoá, vàng, USD", "Người đi vay"], ["Người hưởng lương, công chức", "Người giữ tiền mặt, tiết kiệm", "Niềm tin vào đồng tiền"])),

"Khoán 10 (1988)": dict(
 bar=[dict(t="Sản lượng lương thực quy thóc (triệu tấn)", u=" triệu tấn", d=[("1987", 17.5, "#e0a100"), ("1988", 19.5, "#1d6fb8"), ("1989", 21.5, "#0f766e")], note="làm tròn"),
      dict(t="Việt Nam xuất khẩu gạo (triệu tấn)", u=" triệu tấn", d=[("1989", 1.4, "#e0a100"), ("1995", 2.0, "#e0a100"), ("2000", 3.5, "#1d6fb8"), ("2010", 6.9, "#0f766e"), ("2023", 8.1, "#0f766e")], note="làm tròn")],
 tl=[("1/1981", "Khoán 100 – sản lượng tăng rồi chững lại"), ("1987–1988", "Nhiều vùng thiếu đói, nông dân trả ruộng khoán"),
     ("5/4/1988", "!Nghị quyết 10: giao ruộng cho hộ 15 năm, hộ tự chủ"), ("1989", "!Từ thiếu ăn thành nước xuất khẩu gạo lớn thứ 3 thế giới"), ("1993", "Luật Đất đai: quyền chuyển nhượng, thừa kế, thế chấp")],
 ch=["Làm chung, chia đều → không ai muốn cố", "Thiếu đói lan rộng", "Giao đất, giao quyền cho hộ – được hưởng phần vượt",
     "Sản lượng vọt lên chỉ sau 1 năm", "Người làm được hưởng thành quả thì năng suất bùng nổ"]),

"Thể chế dung hợp làm nước giàu": dict(
 bar=dict(t="Thành phố Nogales chia đôi bởi hàng rào biên giới", d=[("Thu nhập hộ – phía Arizona (Mỹ)", 3, "#0f766e"), ("Thu nhập hộ – phía Sonora (Mexico)", 1, "#c8102e")],
          u=" phần", note="phía Mỹ cao gấp khoảng 3 lần dù cùng địa lý, văn hoá"),
 ch=[("Thể chế dung hợp", "quyền tài sản, luật công bằng, ai cũng được tham gia"), ("→ Động lực", "đầu tư, sáng tạo, 'phá huỷ sáng tạo'"),
     ("Thể chế khai thác", "quyền lực và của cải dồn vào nhóm nhỏ"), ("→ Giới hạn", "có thể tăng trưởng một thời gian rồi chững"),
     ("Thời điểm bước ngoặt", "cú sốc lớn đẩy các xã hội đi theo hướng khác nhau")]),

"Hai miền Triều Tiên": dict(
 bar=dict(t="GDP/thu nhập bình quân đầu người (USD, ước tính)", u=" USD", d=[("Hàn Quốc (2023)", 33100, "#0f766e"), ("Triều Tiên (ước tính)", 1200, "#c8102e")], log=True,
          note="số liệu Triều Tiên là ước tính bên ngoài"),
 tl=[("1945", "Chia đôi ở vĩ tuyến 38"), ("1948", "Hai nhà nước ra đời"), ("1950", "Hàn Quốc cải cách ruộng đất"), ("1950–1953", "!Chiến tranh Triều Tiên"),
     ("1961", "!Park Chung-hee – công nghiệp hoá hướng xuất khẩu"), ("1987", "Hàn Quốc dân chủ hoá"), ("1994–1998", "!Nạn đói ở Triều Tiên")],
 ch=["Cùng dân tộc, văn hoá, xuất phát điểm", "Hai thể chế khác nhau", "Nam: thị trường, xuất khẩu, giáo dục; Bắc: kế hoạch hoá, tự lực, ưu tiên quân sự",
     "Chênh lệch thu nhập hàng chục lần sau 70 năm", "Luật chơi quyết định số phận"]),

"Cách mạng Vinh quang 1688": dict(
 bar=dict(t="Lãi suất nhà nước Anh phải trả khi vay (%, ước tính)", u="%", d=[("Thập niên 1690", 14, "#c8102e"), ("Thập niên 1750", 3, "#0f766e")],
          note="theo North & Weingast: vua bị giới hạn → chủ nợ tin → vay rẻ"),
 tl=[("1642–1651", "Nội chiến Anh"), ("1688", "!Cách mạng Vinh quang: James II bỏ chạy, William lên ngôi"), ("1689", "!Đạo luật Quyền lợi giới hạn quyền vua"),
     ("1694", "Ngân hàng Anh ra đời"), ("1700s", "Anh vay rẻ, thắng Pháp nhiều cuộc chiến"), ("~1760–1840", "!Cách mạng Công nghiệp")],
 ch=["Vua muốn quyền tuyệt đối, đánh thuế tuỳ tiện", "Liên minh quý tộc, thương nhân, Quốc hội nổi lên", "Giới hạn quyền vua, bảo vệ tài sản, bãi độc quyền",
     "Vay rẻ, đầu tư, phát minh → Cách mạng Công nghiệp", "Không ai bị tuỳ tiện lấy tài sản thì người ta dám nghĩ dài hạn"]),

"Các 'bố già' châu Á": dict(
 tl=[("1940s", "Liem Sioe Liong cung cấp hàng cho quân đội, quen Suharto"), ("1965–1967", "!Suharto lên nắm quyền"), ("1970s", "Độc quyền bột mì (Bogasari), đinh hương, xi măng, ngân hàng BCA"),
     ("1997", "!Khủng hoảng châu Á"), ("5/1998", "!Bạo loạn, nhà Liem bị đốt; Suharto từ chức"), ("1998–2000s", "BCA bị tiếp quản; tập đoàn Salim vẫn tồn tại (Indofood)")],
 ch=[("Quan hệ", "gần người nắm quyền"), ("Đặc quyền", "giấy phép, độc quyền, đất, ngân hàng riêng"), ("Lợi nhuận", "đến từ đặc quyền, không từ cạnh tranh"),
     ("Rủi ro", "khủng hoảng/đổi quyền lực → mất đặc quyền"), ("Hệ quả quốc gia", "năng suất thấp, không có thương hiệu toàn cầu")]),

"Công thức Đông Á của Studwell": dict(
 bar=dict(t="GDP bình quân đầu người: Hàn Quốc vượt xa Philippines (USD)", u=" USD", log=True,
          d=[("Hàn Quốc 1960", 158, "#1d6fb8"), ("Philippines 1960", 254, "#e0a100"), ("Hàn Quốc 2023", 33100, "#1d6fb8"), ("Philippines 2023", 3700, "#e0a100")],
          note="Ngân hàng Thế giới, làm tròn"),
 ch=[("Bước 1 – Ruộng đất", "chia đất cho nông dân, nông nghiệp thâm canh"), ("Bước 2 – Xuất khẩu có kỷ luật", "hỗ trợ đổi lấy chỉ tiêu xuất khẩu, không đạt thì cắt"),
     ("Bước 3 – Tài chính", "ngân hàng dẫn vốn vào công nghiệp"), ("Kết quả", "Samsung, Hyundai, TSMC…"), ("Cảnh báo", "chaebol quá lớn, nợ cao → khủng hoảng 1997")]),

"Việt Nam có thể thành 'con rồng'": dict(
 bar=dict(t="GDP bình quân đầu người Việt Nam và ngưỡng thu nhập cao (USD)", u=" USD",
          d=[("2000", 400, "#e0a100"), ("2010", 1700, "#e0a100"), ("2020", 3600, "#1d6fb8"), ("2024", 4700, "#1d6fb8"), ("Ngưỡng thu nhập cao (Ngân hàng Thế giới)", 14000, "#0f766e")],
          note="làm tròn; cần tăng ~6–7%/năm liên tục 20 năm để đạt mục tiêu 2045"),
 tl=[("1986", "Đổi mới"), ("1995", "Vào ASEAN, bình thường hoá quan hệ với Mỹ"), ("2007", "!Gia nhập WTO"), ("2008", "Samsung đầu tư Bắc Ninh"),
     ("2019–2022", "CPTPP, EVFTA, RCEP có hiệu lực"), ("2023", "Đối tác chiến lược toàn diện với Mỹ; sách xuất bản"), ("2045", "!Mục tiêu nước phát triển, thu nhập cao")],
 ch=[("Động lực", "dân số trẻ, giáo dục khá, ổn định, mở cửa, FDI"), ("Thách thức", "năng suất thấp, doanh nghiệp nội yếu, thể chế, già hoá"),
     ("Điều kiện", "cải cách thể chế + nâng năng suất + leo chuỗi giá trị"), ("Rủi ro", "bảo hộ, thuế quan, cạnh tranh Ấn Độ – Indonesia"), ("Kịch bản", "thu nhập cao ~2045–2050 nếu đi đúng hướng")]),

"Samsung ở Việt Nam": dict(
 bar=dict(t="Xuất khẩu của Samsung từ Việt Nam (tỷ USD, làm tròn)", u=" tỷ", d=[("2013", 24, "#1d6fb8"), ("2017", 54, "#1d6fb8"), ("2021", 65, "#0f766e"), ("2023", 55, "#e0a100")],
          note="có năm chiếm ~1/5 tổng xuất khẩu Việt Nam"),
 tl=[("2008", "!Nhà máy điện thoại Yên Phong, Bắc Ninh"), ("2013", "Tổ hợp Thái Nguyên"), ("2014–2016", "Tổ hợp điện tử tiêu dùng TP.HCM"),
     ("~2020", "Tổng vốn ~20 tỷ USD, >100.000 lao động trực tiếp"), ("12/2022", "!Trung tâm nghiên cứu phát triển ở Hà Nội")],
 ch=["Lao động trẻ, ưu đãi, ổn định, gần chuỗi cung ứng", "Samsung chọn Việt Nam", "Lắp ráp – kiểm định ở VN; linh kiện giá trị cao nhập khẩu",
     "Xuất khẩu bùng nổ; giá trị gia tăng nội địa thấp", "FDI là bước đầu – phải leo chuỗi giá trị"]),

"Bẫy thu nhập trung bình": dict(
 bar=[dict(t="Bao nhiêu nền kinh tế thu nhập trung bình năm 1960 lên được thu nhập cao vào 2008?", d=[("Thu nhập trung bình năm 1960", 101, "#e0a100"), ("Lên thu nhập cao năm 2008", 13, "#0f766e")], u=" nền kinh tế", note="nghiên cứu của Ngân hàng Thế giới"),
      dict(t="Chi cho nghiên cứu phát triển (% GDP, ước tính gần đây)", u="%", d=[("Hàn Quốc", 4.9, "#0f766e"), ("Trung Quốc", 2.6, "#1d6fb8"), ("Thái Lan", 1.2, "#e0a100"), ("Malaysia", 1.0, "#e0a100"), ("Việt Nam", 0.4, "#c8102e")])],
 ch=[("Giai đoạn dễ", "lao động rẻ, chuyển từ nông nghiệp sang nhà máy"), ("Chạm trần", "lương tăng, hết lợi thế giá rẻ"),
     ("Bẫy", "chưa đủ công nghệ, đổi mới để cạnh tranh bằng chất lượng"), ("Lối thoát '3i'", "đầu tư → tiếp thu công nghệ → đổi mới"),
     ("Việt Nam", "tận dụng dân số vàng còn lại – tránh 'già trước khi giàu'")]),

# =============================================================== NHÓM 5
"Bộ não là công cụ phân tích yếu nhất": dict(
 ch=[("Tin tức / giá biến động", "Hệ 1 phản ứng ngay: tham hoặc sợ"), ("Dừng lại", "viết ra lý do, con số, điều kiện sai"),
     ("Kiểm tra bẫy", "mỏ neo? dễ nhớ? sợ mất? tự tin thái quá?"), ("Quy tắc", "tỷ trọng, cắt lỗ, chốt lời đặt từ trước"),
     ("Xem lại", "chấm điểm quyết định sau 3–6 tháng → nguyên tắc mới")]),

"Hai hệ thống trong đầu": dict(
 bar=dict(t="Thí nghiệm mỏ neo: % các nước châu Phi trong Liên Hợp Quốc người ta đoán", u="%",
          d=[("Nhóm quay trúng số 10", 25, "#1d6fb8"), ("Nhóm quay trúng số 65", 45, "#c8102e")], note="một con số ngẫu nhiên kéo lệch câu trả lời"),
 ch=[("Hệ 1 – nhanh", "tự động, cảm xúc, lối tắt"), ("Lỗi thường gặp", "sợ mất, mỏ neo, dễ nhớ, tự tin thái quá"),
     ("Hệ 2 – chậm", "phân tích, tốn sức, hay lười"), ("Trong đầu tư", "gồng lỗ, mua đuổi, margin tối đa"), ("Cách khắc phục", "checklist, quy tắc từ trước, người phản biện")],
 tl=[("1969", "Kahneman và Tversky bắt đầu cộng tác"), ("1974", "Bài báo về các lối tắt và thiên kiến"), ("1979", "Thuyết triển vọng"),
     ("1996", "Tversky qua đời"), ("2002", "!Kahneman nhận Nobel Kinh tế"), ("2011", "'Tư duy nhanh và chậm' xuất bản")]),

"Ác cảm mất mát và 'gồng lỗ'": dict(
 bar=[dict(t="Tung đồng xu: nếu thua mất 100, phải được bao nhiêu thì người ta mới chơi?", u=" nghìn", d=[("Số tiền thua", 100, "#c8102e"), ("Số tiền thắng cần có", 200, "#0f766e")],
           note="nỗi đau mất mát ≈ gấp đôi niềm vui được lợi"),
      dict(t="Nghiên cứu ~10.000 tài khoản (Odean 1998): khả năng bán", d=[("Cổ phiếu đang lãi", 1.5, "#0f766e"), ("Cổ phiếu đang lỗ", 1.0, "#c8102e")], u=" lần",
           note="bán mã lãi nhiều hơn ~50% – và mã lãi bán đi lại tăng tốt hơn mã lỗ giữ lại")],
 ch=["Đau khi mất > vui khi được", "Mỗi mã là một 'tài khoản tâm lý'", "Bán mã lãi để 'chắc ăn', ôm mã lỗ để khỏi nhận sai",
     "Danh mục toàn mã xấu, bỏ lỡ mã tốt", "Giá mua là quá khứ – quyết định theo triển vọng"]),

"Ảo tưởng kỹ năng": dict(
 bar=dict(t="Thứ hạng của 25 cố vấn đầu tư năm này so với năm khác (8 năm)", d=[("Nếu hoàn toàn do kỹ năng", 1.0, "#0f766e"), ("Thực tế đo được", 0.01, "#c8102e")],
          note="hệ số tương quan: 1 = luôn giữ thứ hạng; ~0 = như tung xúc xắc"),
 ch=["Thị trường nhiều nhiễu", "Kết quả tốt → gán cho tài năng", "Văn hoá nghề và tiền thưởng củng cố niềm tin",
     "Phần lớn quỹ chủ động thua chỉ số sau 10–15 năm", "Chấm điểm quy trình và kết quả dài hạn, không theo 1–2 năm"]),

"Đau + suy ngẫm = tiến bộ": dict(
 tl=[("1975", "Dalio lập Bridgewater trong căn hộ"), ("1982", "!Dự đoán sai, mất gần hết – vay bố 4.000 USD"), ("1980s–2000s", "Hệ thống hoá quyết định thành quy tắc kiểm thử được"),
     ("2007–2008", "Nhìn ra khủng hoảng từ sớm"), ("2011", "Đưa 'Nguyên tắc' lên mạng miễn phí"), ("2017", "Xuất bản sách")],
 ch=[("Sai lầm", "đau"), ("Suy ngẫm", "vì sao sai? nguyên nhân gốc?"), ("Nguyên tắc", "viết thành quy tắc dùng lại được"),
     ("Kiểm thử", "nhờ người bất đồng có năng lực phản biện"), ("Tiến bộ", "không trả giá hai lần cho một lỗi")]),

"Quy trình 5 bước": dict(
 ch=[("1. Mục tiêu", "ví dụ: tích luỹ 500 triệu trong 5 năm"), ("2. Vấn đề", "cuối tháng hết tiền, không tiết kiệm được"),
     ("3. Chẩn đoán", "hỏi 'vì sao' nhiều lần → thiếu hệ thống, không phải thiếu ý chí"), ("4. Thiết kế", "tự động chuyển 20% lương sang tài khoản tiết kiệm ngày nhận lương"),
     ("5. Thực hiện", "đo hằng tháng, gặp vấn đề mới thì quay lại bước 2")]),

"Jim Simons": dict(
 bar=dict(t="Lợi nhuận trung bình mỗi năm, 1988–2018 (%)", u="%", d=[("Quỹ Medallion – trước phí", 66, "#0f766e"), ("Quỹ Medallion – sau phí", 39, "#1d6fb8"),
          ("Chỉ số S&P 500 (khoảng)", 10, "#e0a100")]),
 tl=[("1964–1968", "Giải mã mật mã cho IDA"), ("1968", "!Bị sa thải vì phản đối chiến tranh Việt Nam"), ("1968–1976", "Trưởng khoa toán Stony Brook; lý thuyết Chern–Simons"),
     ("1978", "Rời học thuật, giao dịch tiền tệ"), ("1988", "Quỹ Medallion ra đời"), ("1990", "!Lãi >50% sau khi sửa mô hình"), ("1993", "Mercer, Brown từ IBM gia nhập"),
     ("2005", "Medallion chỉ còn cho nhân viên"), ("2024", "Simons qua đời")],
 ch=[("Dữ liệu sạch", "nhiều năm thu thập, làm sạch giá lịch sử"), ("Mô thức nhỏ", "lặp lại, ngắn hạn"), ("Lợi thế mỏng", "đúng hơn 50% một chút"),
     ("Lặp lại rất nhiều lần", "lợi thế nhỏ cộng dồn thành lợi nhuận lớn"), ("Kỷ luật", "không để cảm tính phá mô hình")]),

"Năm 1989–1990 của Medallion": dict(
 tl=[("1988", "Medallion ra đời với mô hình theo xu hướng"), ("1989", "!Thua lỗ, Ax và Simons bất đồng, Ax rời đi"), ("1989–1990", "Berlekamp tiếp quản, chuyển sang giao dịch ngắn hạn, nhiều lần hơn"),
     ("1990", "!Lãi >50% sau phí"), ("cuối 1990", "Berlekamp bán lại phần của mình cho Simons")],
 bar=dict(t="Đồng xu lệch 51% – tung càng nhiều, kết quả càng chắc", d=[("Tung 10 lần", 10, "#e0a100"), ("Tung 10.000 lần", 10000, "#0f766e")], u=" lần", log=True,
          note="lợi thế nhỏ chỉ 'chắc thắng' khi lặp lại đủ nhiều với quản lý rủi ro"),
 ch=["Mô hình dài hạn – ít giao dịch, rủi ro dồn", "Thua lỗ 1989", "Phân tích lại dữ liệu khách quan, không bảo vệ mô hình cũ",
     "Giao dịch ngắn hạn, tần suất cao → ổn định", "Thua lỗ là lúc xem lại giả định, không nhất thiết là bỏ cuộc"]),

"Thế giới 'phẳng'": dict(
 tl=[("9/11/1989", "!Bức tường Berlin sụp"), ("8/9/1995", "Netscape lên sàn – thời đại internet"), ("1999–2000", "Sự cố Y2K – công ty Ấn Độ nhận sửa phần mềm, mở đường thuê ngoài"),
     ("12/2001", "!Trung Quốc vào WTO"), ("2004", "Friedman thăm Infosys ở Bangalore"), ("2005", "Sách xuất bản"), ("1/2007", "!Việt Nam vào WTO"),
     ("2018–2022", "Chiến tranh thương mại, COVID, xung đột – thế giới 'gồ ghề' trở lại")],
 ch=[("Lực làm phẳng", "internet, phần mềm, mở cửa Trung Quốc – Ấn Độ – Đông Âu"), ("Kết quả", "công việc chảy tới nơi làm hiệu quả nhất"),
     ("Người thắng", "nước đang phát triển, người có kỹ năng khó thay thế"), ("Người thua", "công nhân chế tạo ở nước giàu"), ("Phản ứng", "bảo hộ, 'gồ ghề' hoá")]),

"'Thuyết Dell'": dict(
 tl=[("1914", "Anh – Đức là bạn hàng lớn vẫn đánh nhau"), ("2005", "Friedman nêu 'thuyết Dell'"), ("2014", "Crimea"), ("2018", "Chiến tranh thương mại Mỹ – Trung"),
     ("2/2022", "!Nga – Ukraine: phụ thuộc năng lượng, lương thực không ngăn được chiến tranh"), ("2022–nay", "Chuỗi cung ứng 'an ninh trước, chi phí sau'")],
 ch=[("Giả thuyết", "cùng trong chuỗi cung ứng thì không đánh nhau"), ("Logic", "chiến tranh mất lợi ích kinh tế quá lớn"),
     ("Thực tế", "lãnh đạo có thể đặt an ninh, lãnh thổ, bản sắc lên trên"), ("Biến tướng", "phụ thuộc lẫn nhau bị 'vũ khí hoá' (khí đốt, chip, USD)"),
     ("Bài học", "phụ thuộc kinh tế là lực cản, không phải lá chắn tuyệt đối")]),

"Thế kỷ 21 là sự trở lại của châu Á": dict(
 bar=dict(t="Châu Á (theo nghĩa rộng của Khanna) trong thế giới (%)", u="%", d=[("Dân số", 60, "#1d6fb8"), ("GDP tính theo sức mua (khoảng)", 50, "#0f766e")],
          note="ước tính, làm tròn"),
 tl=[("trước 1800", "!Châu Á chiếm phần lớn sản lượng thế giới"), ("1800–1950", "Phương Tây công nghiệp hoá, thực dân – châu Á tụt lại"),
     ("1950s–1980s", "Nhật, Hàn, Đài Loan, Singapore cất cánh"), ("1978", "!Trung Quốc cải cách"), ("1986 & 1991", "Việt Nam Đổi mới; Ấn Độ cải cách"), ("2019", "Sách xuất bản")],
 ch=[("Định nghĩa rộng", "từ Thổ Nhĩ Kỳ, vùng Vịnh đến Nhật, Úc"), ("Đa cực", "Trung Quốc lớn nhưng không thống trị được"), ("Kết nối", "thương mại nội khối, hạ tầng, du học, du lịch"),
     ("Mâu thuẫn", "tranh chấp lãnh thổ, cạnh tranh Trung – Ấn, già hoá"), ("Việt Nam", "ở trung tâm: ASEAN, RCEP, CPTPP, FDI châu Á")]),

"Sáng kiến Vành đai và Con đường": dict(
 tl=[("9 & 10/2013", "!Đề xuất Vành đai (Kazakhstan) và Con đường trên biển (Indonesia)"), ("2017", "Sri Lanka cho thuê cảng Hambantota 99 năm"),
     ("2019", "Malaysia đàm phán lại đường sắt bờ đông, giảm chi phí đáng kể"), ("12/2021", "!Đường sắt Trung Quốc – Lào khánh thành"), ("10/2023", "Đường sắt cao tốc Jakarta – Bandung"),
     ("2020s", "Quy mô cho vay giảm, chuyển sang dự án 'nhỏ mà đẹp'")],
 ch=[("Nhu cầu", "nước đang phát triển thiếu hạ tầng"), ("Trung Quốc", "xuất khẩu năng lực dư thừa, né Malacca, tăng ảnh hưởng"),
     ("Dự án", "cảng, đường sắt, điện bằng vốn vay"), ("Kết quả", "có hạ tầng mới; một số nước khó khăn nợ"), ("Then chốt", "năng lực thẩm định, đàm phán của nước nhận vốn")]),

"RCEP và ASEAN": dict(
 bar=dict(t="RCEP – hiệp định thương mại tự do lớn nhất thế giới (% thế giới)", u="%", d=[("Dân số", 30, "#1d6fb8"), ("GDP", 30, "#0f766e")], note="khoảng, 15 nước thành viên"),
 tl=[("2012", "ASEAN khởi xướng đàm phán"), ("2017", "Mỹ rút khỏi TPP"), ("11/2019", "Ấn Độ rút khỏi đàm phán"), ("15/11/2020", "!Ký kết trực tuyến – Việt Nam (Chủ tịch ASEAN) chủ trì"),
     ("1/1/2022", "!Có hiệu lực"), ("Nay", "Việt Nam cùng lúc ở RCEP, CPTPP, EVFTA")],
 ch=[("Trước", "nhiều hiệp định ASEAN+1 chồng chéo"), ("RCEP", "một quy tắc xuất xứ chung cho 15 nước"), ("Lợi ích", "nguyên liệu từ bất kỳ thành viên nào cũng tính 'nội khối'"),
     ("Mặt trái", "cạnh tranh nội địa tăng; rủi ro bị coi là kênh trung chuyển"), ("Việt Nam", "đa phương hoá: vừa RCEP vừa CPTPP, EVFTA")]),
}
