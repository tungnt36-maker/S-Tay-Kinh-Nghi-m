# -*- coding: utf-8 -*-
# Minh hoạ: Nhóm Địa chính trị, tài nguyên & bàn cờ quyền lực
VIS = {
"Địa lý, tài nguyên, công nghệ": dict(
 bar=dict(t="Những 'điểm nghẽn' của thế giới (%)", u="%",
          d=[("Dầu mỏ thế giới đi qua eo Hormuz", 20, "#e0a100"), ("Dầu nhập khẩu của Trung Quốc đi qua eo Malacca", 80, "#c8102e"),
             ("Chip tiên tiến nhất do Đài Loan (TSMC) sản xuất", 90, "#1d6fb8"), ("Máy quang khắc EUV do ASML (Hà Lan) làm", 100, "#7b2cbf")],
          note="ước tính thường được trích dẫn, làm tròn"),
 ch=[("Lớp 1 – Địa lý", "núi, sông, biển, eo biển: cố định qua nhiều thế kỷ"), ("Lớp 2 – Tài nguyên", "dầu (thế kỷ 20), chip, đất hiếm (thế kỷ 21)"),
     ("Lớp 3 – Luật chơi", "cân bằng quyền lực, chủ quyền, liên minh"), ("Lớp 4 – Cán cân thay đổi", "cường quốc mới lên → rủi ro xung đột"),
     ("Kết quả", "giá dầu, cước tàu, chuỗi cung ứng, dòng vốn thay đổi")]),

"Chip là 'dầu mỏ' của thế kỷ 21": dict(
 tl=[("1947", "Transistor ra đời (Bell Labs)"), ("1958–1959", "Mạch tích hợp (Texas Instruments, Fairchild)"), ("1985", "Intel rút khỏi chip nhớ trước sức ép Nhật"),
     ("1987", "!Morris Chang lập TSMC – mô hình xưởng đúc"), ("2019", "Mỹ đưa Huawei vào danh sách thực thể"), ("2022", "!Đạo luật CHIPS ~52 tỷ USD; lệnh cấm 7/10"),
     ("2023", "Huawei Mate 60 Pro dùng chip 7nm của SMIC; Amkor mở nhà máy ở Bắc Ninh")],
 ch=[("Thiết kế", "Mỹ: Apple, Nvidia, Qualcomm, AMD"), ("Phần mềm & bản quyền", "Mỹ: Synopsys, Cadence; Anh: ARM"),
     ("Máy móc", "Hà Lan: ASML (EUV – độc quyền); Mỹ, Nhật"), ("Sản xuất", "Đài Loan: TSMC; Hàn Quốc: Samsung; Mỹ: Intel"),
     ("Đóng gói – kiểm định", "Đài Loan, Trung Quốc, Malaysia, Việt Nam")],
 bar=dict(t="Trung Quốc nhập khẩu năm 2022 (tỷ USD)", u=" tỷ", d=[("Chip (mạch tích hợp)", 415, "#1d6fb8"), ("Dầu thô", 365, "#e0a100")],
          note="chip còn nhiều hơn dầu – điểm yếu chiến lược của Bắc Kinh; số làm tròn")),

"Mỹ chặn chip với Trung Quốc": dict(
 tl=[("5/2019", "!Huawei vào danh sách thực thể"), ("5 & 8/2020", "Mọi nhà máy dùng công nghệ Mỹ cấm làm chip cho Huawei – TSMC ngừng"),
     ("7/10/2022", "!Cấm chip AI, máy sản xuất chip tiên tiến, cấm kỹ sư Mỹ hỗ trợ"), ("1/2023", "Hà Lan, Nhật đồng ý hạn chế tương tự"),
     ("7/2023", "Trung Quốc hạn chế xuất khẩu gali, germani"), ("8/2023", "!Mate 60 Pro: chip 7nm 'nội địa'"), ("2023–2024", "Mỹ siết thêm các vòng mới")],
 ch=["Mỹ muốn giữ khoảng cách công nghệ quân sự, AI", "Huawei vươn lên dẫn đầu 5G", "Chặn từ điểm nghẽn: thiết kế, máy móc, xưởng đúc",
     "Chuỗi cung ứng phân mảnh; Trung Quốc tăng tốc tự chủ", "Chuỗi cung ứng giờ tính theo an ninh, không chỉ chi phí"],
 wl=(["Nhà sản xuất chip ở Mỹ, Nhật, Hàn (trợ cấp)", "Nước thứ ba nhận đầu tư lắp ráp – kiểm định (Việt Nam, Malaysia, Ấn Độ)", "Ngành chip trưởng thành của Trung Quốc"],
     ["Huawei mảng điện thoại (2020–2022)", "Doanh thu ở Trung Quốc của ASML, Nvidia", "Doanh nghiệp bị kẹt giữa hai bộ luật"])),

"Nhật Bản thập niên 1980": dict(
 tl=[("1980", "HP công bố: chip nhớ Nhật ít lỗi hơn chip Mỹ"), ("1985", "!Intel rút khỏi DRAM, tập trung vi xử lý"), ("9/1985", "Hiệp định Plaza – yên tăng giá"),
     ("1986", "!Thoả thuận bán dẫn Mỹ – Nhật"), ("1987", "Liên minh nghiên cứu Sematech"), ("1990", "Bong bóng Nhật vỡ – mất vốn rẻ"), ("1990s", "!Samsung (Hàn Quốc) vượt Nhật về DRAM")],
 ch=["Nhật: chất lượng cao + vốn rẻ + chiến lược dài hạn", "Mỹ phản công: áp lực thương mại, liên minh, nâng đỡ Hàn Quốc", "Yên tăng giá, bong bóng vỡ",
     "Nhật mất ngôi; chuyển sang thế mạnh vật liệu, thiết bị", "Dẫn đầu công nghệ cần cả vốn, chính sách và đồng minh"]),

"Dầu mỏ đã định hình chiến tranh": dict(
 so=dict(t="Giá dầu thế giới (USD/thùng, trung bình năm, danh nghĩa)", u="USD/thùng",
         x=["1970", "1974", "1980", "1986", "1998", "2008", "2012", "2016", "2020", "2022", "2024"],
         s=[("Giá dầu", [1.8, 11.6, 36.8, 14.4, 12.7, 97, 112, 44, 42, 99, 81])], note="số làm tròn"),
 tl=[("1859", "Giếng dầu đầu tiên ở Pennsylvania"), ("1870", "Rockefeller lập Standard Oil"), ("1911", "Standard Oil bị chia tách"),
     ("1912", "!Churchill chuyển Hải quân Anh sang dầu"), ("1941", "!Mỹ cấm vận dầu với Nhật"), ("1960", "OPEC ra đời"), ("1973 & 1979", "!Hai cú sốc dầu"),
     ("1986", "Giá dầu sụp"), ("2010s", "Dầu đá phiến – Mỹ thành nước sản xuất lớn nhất")]),

"Cấm vận dầu 1973": dict(
 bar=dict(t="Giá dầu (USD/thùng)", u=" USD", d=[("Trước cấm vận (9/1973)", 3, "#1d6fb8"), ("Đầu 1974", 12, "#c8102e"), ("Sau cú sốc thứ hai (1980)", 37, "#7b2cbf")]),
 tl=[("6/10/1973", "!Chiến tranh Yom Kippur"), ("17/10/1973", "!OPEC Ả Rập cắt sản lượng, cấm vận Mỹ và Hà Lan"), ("cuối 1973", "Xếp hàng mua xăng, cấm lái xe Chủ nhật ở châu Âu"),
     ("3/1974", "Kết thúc cấm vận – giá không quay về"), ("1974", "Thành lập IEA, dự trữ dầu chiến lược"), ("1979", "Cú sốc dầu thứ hai (cách mạng Iran)")],
 ch=["Cầu dầu tăng nhanh, Mỹ hết công suất dự phòng (sản lượng đỉnh 1970)", "Chiến tranh Ả Rập – Israel", "Cắt cung nhỏ → giá ×4",
     "Lạm phát đình trệ; đô la dầu mỏ → nợ Mỹ Latinh", "Đa dạng nguồn cung và dự trữ là bảo hiểm"],
 wl=(["Nước xuất khẩu dầu vùng Vịnh", "Ô tô Nhật nhỏ, tiết kiệm xăng", "Ngân hàng nhận tiền gửi đô la dầu mỏ"], ["Người tiêu dùng phương Tây", "Nước nghèo nhập khẩu dầu", "Hãng ô tô Mỹ xe to"])),

"Dầu mỏ và Thế chiến thứ hai": dict(
 bar=dict(t="Dầu – yếu tố quyết định chiến tranh (%)", u="%", d=[("Dầu Nhật nhập từ Mỹ cuối 1930s", 80, "#c8102e"),
          ("Dầu cho phe Đồng minh do Mỹ cung cấp", 86, "#1d6fb8")], note="khoảng 80% và khoảng 6/7"),
 tl=[("9/1940", "Nhật vào miền bắc Đông Dương"), ("7/1941", "Nhật vào miền nam Đông Dương"), ("8/1941", "!Mỹ, Anh, Hà Lan cắt dầu – Nhật chỉ còn ~2 năm dự trữ"),
     ("7/12/1941", "!Trân Châu Cảng – mở đường chiếm dầu Đông Ấn"), ("1942", "Đức tiến về mỏ dầu Kavkaz"), ("2/1943", "!Thất bại ở Stalingrad"),
     ("1944", "Đồng minh ném bom nhà máy nhiên liệu Đức, đánh chìm tàu dầu Nhật")],
 ch=["Đức, Nhật tham vọng đế chế nhưng thiếu dầu", "Cấm vận dầu với Nhật", "Liều lĩnh tấn công để chiếm nguồn dầu",
     "Thiếu nhiên liệu cuối chiến tranh; Đồng minh thắng nhờ ưu thế năng lượng", "Dồn đối thủ vào chân tường có thể khiến họ liều lĩnh"]),

"Những nhà buôn hàng hoá": dict(
 tl=[("1970s", "Marc Rich mở ra thị trường dầu giao ngay"), ("1979–1980s", "Làm ăn với Iran, Nam Phi bị cấm vận"), ("1983", "Rich bị truy tố, trốn sang Thuỵ Sĩ"),
     ("2001", "!Clinton ân xá cho Rich"), ("2011", "Glencore lên sàn; Vitol cấp nhiên liệu cho phe nổi dậy Libya"), ("4/2020", "!Giá dầu âm – nhà buôn có kho thắng lớn"),
     ("2022", "!Lợi nhuận kỷ lục; Glencore nhận tội hối lộ ở Mỹ, Anh")],
 ch=[("Nguồn lợi", "chênh lệch giá theo nơi, theo thời gian"), ("Vũ khí", "thông tin, kho bãi, tàu, tín dụng, quan hệ"),
     ("Nơi khó", "vùng chiến tranh, nước bị cấm vận"), ("Mặt tối", "hối lộ, kéo dài sự sống của chế độ độc tài"),
     ("Cho Việt Nam", "nông sản, phân bón, thép chịu giá do họ chi phối")]),

"Ngày giá dầu âm": dict(
 tl=[("1/2020", "WTI khoảng 60 USD/thùng"), ("3/2020", "Phong toả; Saudi – Nga đánh nhau giá, tăng sản lượng"), ("4/2020", "Kho ở Cushing gần đầy"),
     ("20/4/2020", "!Hợp đồng WTI tháng 5 xuống khoảng âm 37,6 USD/thùng"), ("4/2020", "OPEC+ cắt kỷ lục ~9,7 triệu thùng/ngày"), ("6/2022", "Giá dầu lên trên 110 USD/thùng")],
 ch=["Cầu sụp 20–30% do COVID + cung tăng", "Kho chứa đầy", "Người giữ hợp đồng không có kho phải bán bằng mọi giá",
     "Giá âm; nhà buôn thuê siêu tàu làm kho nổi, bán kỳ hạn giá cao – lãi chắc", "Ràng buộc vật chất có thể đẩy giá tới mức tưởng như vô lý"],
 wl=(["Nhà buôn có tàu, kho (Vitol, Trafigura)", "Người mua dầu giao ngay"], ["Nhà đầu tư cá nhân giữ hợp đồng kỳ hạn", "Công ty dầu đá phiến Mỹ", "Nước xuất khẩu dầu"])),

"Libya 2011 và Kurdistan": dict(
 tl=[("2/2011", "Nội chiến Libya, phe nổi dậy giữ miền đông"), ("2011", "!Vitol chở nhiên liệu cho phe nổi dậy, nhận dầu làm thanh toán"),
     ("8/2011", "Tripoli thất thủ, Gaddafi sụp"), ("2014", "Kurdistan tự bán dầu qua đường ống tới Thổ Nhĩ Kỳ; chiến đấu với IS"),
     ("2014–2017", "Nhà buôn ứng trước hàng tỷ USD cho Kurdistan"), ("3/2023", "!Phán quyết trọng tài – đường ống dầu Kurd bị dừng")],
 ch=["Bên có tài nguyên nhưng không bán được", "Chính phủ phương Tây muốn hỗ trợ mà không can thiệp trực tiếp", "Nhà buôn cấp tiền, nhiên liệu, đổi lấy dầu",
     "Phe được hỗ trợ có nguồn sống; nhà buôn lãi lớn, rủi ro pháp lý", "Ai đưa được tài nguyên ra thị trường có quyền lực như phe tham chiến"]),

"Núi, sông, biển quyết định nỗi sợ": dict(
 tl=[("1812", "!Napoleon tiến vào Nga qua đồng bằng Bắc Âu"), ("1914 & 1941", "!Đức hai lần tấn công Nga theo cùng hướng"), ("1945–1991", "Liên Xô giữ Đông Âu làm vùng đệm"),
     ("1999–2004", "Ba Lan, các nước Baltic vào NATO"), ("2014", "!Nga sáp nhập Crimea (cảng Sevastopol)"), ("2022", "!Chiến sự Nga – Ukraine")],
 ch=[("Nga", "sợ đồng bằng không rào chắn, thiếu cảng nước ấm"), ("Trung Quốc", "giữ vùng đệm Tây Tạng, Tân Cương; lo bị phong toả biển"),
     ("Mỹ", "hai đại dương che chắn, sông Mississippi – 'trời ưu ái'"), ("Trung Đông, châu Phi", "biên giới vẽ bằng thước kẻ → xung đột"),
     ("Việt Nam", "bờ biển dài ~3.260 km, cạnh Biển Đông và Trung Quốc")]),

"Trung Quốc, 'thế lưỡng nan Malacca'": dict(
 tl=[("1/1974", "!Trung Quốc dùng vũ lực chiếm quần đảo Hoàng Sa"), ("1982", "Công ước Luật Biển (UNCLOS) được thông qua"),
     ("3/1988", "!Xung đột Gạc Ma (Trường Sa), 64 quân nhân Việt Nam hy sinh"), ("2003", "Hồ Cẩm Đào nêu 'thế lưỡng nan Malacca'"), ("5/2014", "!Giàn khoan Hải Dương 981 trong vùng biển Việt Nam"),
     ("2014–2016", "Bồi đắp, quân sự hoá các thực thể ở Trường Sa"), ("12/7/2016", "!Toà Trọng tài: 'đường chín đoạn' không có cơ sở pháp lý theo UNCLOS")],
 bar=dict(t="Thế lưỡng nan của Bắc Kinh", u="%", d=[("Dầu nhập khẩu của Trung Quốc đi qua eo Malacca (ước tính)", 80, "#c8102e")]),
 ch=["Trung Quốc phụ thuộc đường biển, bị 'chuỗi đảo thứ nhất' bao quanh", "Lo bị phong toả khi có xung đột", "Mở rộng hiện diện ở Biển Đông; xây tuyến thay thế (Myanmar, Gwadar)",
     "Căng thẳng kéo dài với Việt Nam, Philippines và các nước", "Nước nhỏ dựa vào luật quốc tế, đa dạng đối tác, năng lực tự vệ"]),

"Nước Mỹ – 'được trời ưu ái'": dict(
 tl=[("1783", "Mỹ độc lập, chỉ là dải đất ven Đại Tây Dương"), ("1803", "!Mua Louisiana (~15 triệu USD) – có cả lưu vực Mississippi"),
     ("1848", "Sau chiến tranh với Mexico: có California, Texas – vươn ra Thái Bình Dương"), ("1867", "Mua Alaska từ Nga"),
     ("1898", "Kiểm soát Caribe, Philippines"), ("1945", "!Siêu cường số 1"), ("2010s", "Cách mạng dầu đá phiến – tự chủ năng lượng")],
 ch=[("An ninh", "hai đại dương, láng giềng yếu"), ("Giao thông", "sông Mississippi nối vùng nông nghiệp với biển – vận chuyển rẻ"),
     ("Tài nguyên", "đất màu mỡ, dầu, khí, khoáng sản"), ("Chiến lược", "không để ai thống trị châu Âu hay châu Á"),
     ("Giới hạn", "địa lý không cứu được nếu nợ, phân cực làm thể chế yếu đi")]),

"Trật tự quốc tế cần cả cân bằng": dict(
 tl=[("1648", "!Hoà ước Westphalia – chủ quyền quốc gia"), ("1815", "!Hội nghị Vienna – gần 100 năm không có chiến tranh toàn châu Âu"),
     ("1919", "Versailles – trừng phạt nặng, thiếu cân bằng → 20 năm sau chiến tranh"), ("1945", "Liên Hợp Quốc"), ("1971–1972", "Kissinger mở cửa với Trung Quốc"), ("2014", "Xuất bản 'World Order'")],
 ch=[("Cân bằng quyền lực", "không ai đủ mạnh để áp đặt tất cả"), ("Tính chính danh", "các bên chấp nhận luật chơi chung"),
     ("Có cả hai", "trật tự bền vững (Vienna 1815)"), ("Thiếu một", "trật tự đổ vỡ (Versailles 1919)"), ("Hôm nay", "quyền lực dịch chuyển về châu Á, các nền văn minh hiểu 'trật tự' khác nhau")]),

"Hoà ước Westphalia": dict(
 tl=[("1618", "!Chiến tranh Ba mươi năm bắt đầu (xung đột tôn giáo)"), ("1635", "Pháp Công giáo đứng về phe Tin Lành – 'lý do quốc gia'"),
     ("1644–1648", "Đàm phán ở Münster và Osnabrück"), ("1648", "!Hoà ước: chủ quyền, không can thiệp; Hà Lan, Thuỵ Sĩ độc lập"), ("1945", "Nguyên tắc chủ quyền vào Hiến chương Liên Hợp Quốc")],
 bar=dict(t="Cái giá của 30 năm chiến tranh", u="%", d=[("Dân số vùng nước Đức bị mất (ước tính 1/4 – 1/3)", 30, "#c8102e")]),
 ch=["Xung đột tôn giáo + tranh giành quyền lực triều đại", "Mỗi bên tin mình nắm chân lý", "Kiệt quệ, phải ngồi vào bàn",
     "Chuyển từ trật tự dựa trên chân lý sang trật tự dựa trên thủ tục", "Chủ quyền là lá chắn của nước nhỏ"]),

"Chuyến đi bí mật của Kissinger": dict(
 tl=[("3/1969", "Trung – Xô đụng độ vũ trang ở đảo Trân Bảo"), ("4/1971", "'Ngoại giao bóng bàn'"), ("9/7/1971", "!Kissinger bí mật bay từ Pakistan tới Bắc Kinh"),
     ("15/7/1971", "Nixon tuyên bố sẽ thăm Trung Quốc"), ("10/1971", "Trung Quốc thay Đài Loan ở Liên Hợp Quốc"), ("2/1972", "!Nixon gặp Mao, Thông cáo Thượng Hải"), ("1/1979", "Mỹ – Trung lập quan hệ ngoại giao")],
 ch=[("Bối cảnh", "Trung – Xô thù địch"), ("Tính toán Mỹ", "đứng ở 'đỉnh tam giác' – có quan hệ tốt với cả hai"),
     ("Tính toán Trung Quốc", "đối trọng Liên Xô, thoát cô lập"), ("Kết quả", "cán cân Chiến tranh Lạnh nghiêng về Mỹ; mở đường cải cách Trung Quốc"),
     ("Bài học", "không có bạn – thù vĩnh viễn, chỉ có lợi ích")]),

"Ai làm chủ đại lục Á – Âu": dict(
 ch=[("Bàn cờ", "đại lục Á – Âu: phần lớn dân số, tài nguyên, kinh tế"), ("Người chơi", "Pháp, Đức, Nga, Trung Quốc, Ấn Độ"),
     ("Điểm xoay", "Ukraine, Azerbaijan, Hàn Quốc, Thổ Nhĩ Kỳ, Iran"), ("Mục tiêu Mỹ", "không để ai thống trị bàn cờ"),
     ("Ác mộng", "liên minh Trung Quốc – Nga – Iran")],
 tl=[("1991", "Liên Xô tan rã – Mỹ là siêu cường duy nhất"), ("1997", "!Brzezinski xuất bản 'Bàn cờ lớn'"), ("1999 & 2004", "NATO mở rộng về phía đông"),
     ("2008", "Hội nghị Bucharest: Ukraine, Gruzia 'sẽ là thành viên'"), ("2014", "!Crimea"), ("2022", "!Chiến sự Ukraine; Nga – Trung 'không giới hạn'")]),

"Ukraine – 'điểm xoay'": dict(
 tl=[("1991", "Ukraine độc lập, có kho vũ khí hạt nhân lớn thứ 3 thế giới"), ("1994", "!Bản ghi nhớ Budapest: giao vũ khí hạt nhân, đổi lấy cam kết tôn trọng biên giới"),
     ("2004", "Cách mạng Cam"), ("4/2008", "NATO: Ukraine 'sẽ trở thành thành viên' – không lộ trình"), ("11/2013–2/2014", "!Maidan; Tổng thống Yanukovych rời Kiev"),
     ("3/2014", "!Nga sáp nhập Crimea; xung đột Donbas"), ("2015", "Thoả thuận Minsk II"), ("24/2/2022", "!Nga tấn công quy mô lớn"),
     ("2023–2024", "Phần Lan, Thuỵ Điển vào NATO")],
 ch=["Vùng đệm giữa Nga và châu Âu; cảng Biển Đen", "Ukraine chọn hướng về phương Tây", "Nga coi đó là lằn ranh an ninh; phương Tây coi là quyền tự quyết",
     "Chiến tranh, trừng phạt, giá năng lượng – lương thực tăng vọt", "Cam kết an ninh mập mờ có thể nguy hiểm hơn cả cam kết rõ ràng"]),

"Kịch bản 'liên minh chống bá quyền'": dict(
 tl=[("1997", "Brzezinski cảnh báo kịch bản Trung – Nga – Iran"), ("2001", "Tổ chức Hợp tác Thượng Hải (SCO)"), ("2021", "Trung Quốc – Iran thoả thuận hợp tác 25 năm"),
     ("4/2/2022", "!Nga – Trung tuyên bố đối tác 'không giới hạn'"), ("2022–2024", "Trung Quốc thành khách mua dầu lớn nhất của Nga"), ("1/2024", "Iran gia nhập BRICS"),
     ("1/2025", "Nga – Iran ký hiệp ước đối tác chiến lược toàn diện")],
 ch=[("Chất keo", "cùng chịu áp lực, trừng phạt từ Mỹ"), ("Bổ sung", "Nga, Iran có năng lượng; Trung Quốc có vốn và sản xuất"),
     ("Giới hạn", "chưa có cam kết phòng thủ chung; Trung Quốc vẫn cần thị trường phương Tây"), ("Hệ quả", "thế giới phân mảnh, các xung đột khu vực dễ liên kết"),
     ("Nước trung gian", "nhiều lựa chọn hơn, nhưng dễ bị kẹt giữa")]),

"Bẫy Thucydides": dict(
 bar=dict(t="16 lần cường quốc mới lên thách thức cường quốc đang giữ ngôi (500 năm)", u=" lần",
          d=[("Kết thúc bằng chiến tranh", 12, "#c8102e"), ("Tránh được chiến tranh", 4, "#0f766e")]),
 tl=[("431 TCN", "!Athens – Sparta: chiến tranh Peloponnesus"), ("1914", "!Anh – Đức: Thế chiến I"), ("1941", "Nhật – Mỹ: Trân Châu Cảng"),
     ("1900s", "Anh – Mỹ: chuyển giao hoà bình"), ("1947–1991", "Mỹ – Liên Xô: Chiến tranh Lạnh không thành chiến tranh nóng"), ("Nay", "Mỹ – Trung Quốc")],
 ch=[("Bên đang lên", "thấy mình xứng đáng hơn, bị kìm hãm"), ("Bên giữ ngôi", "sợ mất vị thế, phóng đại mối đe doạ"),
     ("Ngòi nổ", "một sự cố nhỏ (Sarajevo 1914; nay: Đài Loan, Biển Đông)"), ("Leo thang", "liên minh cứng nhắc, hiểu sai ý nhau"),
     ("Lối thoát", "kênh liên lạc, thể chế, răn đe hạt nhân, kiềm chế của lãnh đạo")]),

"Anh – Đức trước 1914": dict(
 tl=[("1871", "Đức thống nhất"), ("1898", "!Tirpitz bắt đầu xây hạm đội thách thức Anh"), ("1904 & 1907", "Anh bắt tay Pháp rồi Nga"),
     ("1906", "Anh hạ thuỷ thiết giáp hạm Dreadnought – chạy đua leo thang"), ("1910", "'Ảo tưởng lớn': phụ thuộc kinh tế làm chiến tranh phi lý"),
     ("28/6/1914", "!Ám sát Thái tử Áo ở Sarajevo"), ("8/1914", "!Thế chiến I"), ("1918", "~20 triệu người chết, 4 đế chế sụp")],
 ch=["Đức công nghiệp vượt Anh, đòi 'chỗ dưới ánh mặt trời'", "Chạy đua hải quân + liên minh cứng nhắc", "Một vụ ám sát ở Balkan kéo cả châu Âu vào cuộc",
     "Thế chiến; Anh thắng nhưng kiệt quệ, mất ngôi cho Mỹ", "Phụ thuộc kinh tế không đủ để ngăn chiến tranh"]),

"Khủng hoảng tên lửa Cuba 1962": dict(
 tl=[("4/1961", "Vụ Vịnh Con Lợn thất bại"), ("mùa hè 1962", "Liên Xô bí mật đưa tên lửa hạt nhân tới Cuba"), ("16/10/1962", "!Kennedy xem ảnh U-2 chụp bệ phóng"),
     ("22/10", "Tuyên bố phong toả ('cách ly') hải quân"), ("27/10", "!'Thứ bảy đen tối': U-2 bị bắn hạ; tàu ngầm mang ngư lôi hạt nhân bị ép nổi"),
     ("28/10", "!Thoả thuận: Liên Xô rút tên lửa; Mỹ cam kết không xâm lược Cuba, bí mật rút tên lửa ở Thổ Nhĩ Kỳ"), ("1963", "Đường dây nóng, Hiệp ước cấm thử hạt nhân một phần")],
 ch=["Chạy đua hạt nhân, cạnh tranh 'sân sau'", "Tên lửa cách Mỹ ~150 km", "Chọn phong toả thay vì tấn công – để lại thời gian",
     "Thoả hiệp có lối thoát giữ thể diện", "Kênh liên lạc + kiềm chế + lối thoát cho đối phương"]),
}
