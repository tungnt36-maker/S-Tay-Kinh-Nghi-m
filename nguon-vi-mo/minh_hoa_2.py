# -*- coding: utf-8 -*-
# Minh hoạ: Nhóm Chu kỳ nợ & khủng hoảng
VIS = {
"Một cuộc khủng hoảng đi qua những giai đoạn nào": dict(
 so=dict(t="VN-Index qua các chu kỳ hưng phấn – đổ vỡ (điểm)", u="điểm",
         x=["cuối 2006", "3/2007", "2/2009", "4/2018", "3/2020", "1/2022", "11/2022", "cuối 2024"],
         s=[("VN-Index", [752, 1170, 235, 1204, 660, 1528, 873, 1267])], note="số làm tròn"),
 ch=[("1. Thay đổi lớn", "cơ hội mới: mở cửa, công nghệ, tiền rẻ"), ("2. Bùng nổ", "tín dụng mở rộng, người đi trước lãi thật"),
     ("3. Hưng phấn", "ai cũng lao vào, 'lần này khác'"), ("4. Căng thẳng", "người trong cuộc rút, lộ lừa đảo"),
     ("5. Hoảng loạn", "bán tháo, nhà nước cứu, người ta ghét tài sản đó nhiều năm")]),

"Nợ có chu kỳ": dict(
 ch=[("Khởi đầu lành mạnh", "nợ thấp, nợ tăng cùng thu nhập"), ("Bong bóng", "nợ tăng nhanh hơn thu nhập, giá tài sản vọt lên"),
     ("Đỉnh", "ngân hàng trung ương thắt chặt, người vay hết sức trả"), ("Suy thoái sâu", "vỡ nợ, giảm phát, thất nghiệp"),
     ("Giảm nợ đẹp", "cân bằng 4 cần gạt: thắt lưng + cơ cấu nợ (giảm phát) với in tiền + chuyển giao (lạm phát)"),
     ("Bình thường hoá", "tăng trưởng danh nghĩa > lãi suất → nợ/GDP giảm dần")],
 tl=[("1982", "!Dalio dự đoán sai khủng hoảng, Bridgewater gần phá sản, vay bố 4.000 USD"), ("1980s–2000s", "Nghiên cứu hệ thống các cuộc khủng hoảng nợ"),
     ("2007", "Bridgewater nhìn ra khủng hoảng 2008 từ sớm"), ("2018", "Xuất bản sách – 48 cuộc khủng hoảng nợ trong ~100 năm")]),

"Mỹ 1929–1937": dict(
 so=dict(t="Tỷ lệ thất nghiệp Mỹ 1929–1938 (%)", u="%", x=["1929", "1930", "1931", "1932", "1933", "1934", "1935", "1936", "1937", "1938"],
         s=[("Thất nghiệp", [3.2, 8.7, 15.9, 23.6, 24.9, 21.7, 20.1, 16.9, 14.3, 19.0])], note="1938 tăng lại vì thắt chặt quá sớm năm 1936–1937"),
 tl=[("10/1929", "!Phố Wall sụp đổ"), ("1930–1932", "Để thị trường 'tự thanh lọc': hàng nghìn ngân hàng phá sản"), ("3/1933", "!Roosevelt: nghỉ ngân hàng, bảo hiểm tiền gửi, bỏ vàng"),
     ("1934", "Phá giá USD: vàng từ 20,67 lên 35 USD/ounce"), ("1933–1936", "Phục hồi mạnh – 'giảm nợ đẹp'"), ("1936–1937", "!Tăng dự trữ bắt buộc gấp đôi, cắt chi tiêu"),
     ("1937–1938", "!Suy thoái lần hai, chứng khoán mất ~một nửa")],
 ch=["Nợ thập niên 1920 (vay ký quỹ, trả góp, nông nghiệp)", "Sụp đổ 1929", "Giảm phát làm gánh nợ thực tế nặng thêm → 1933 đổi hướng, bơm tiền",
     "Phục hồi → rút thuốc sớm năm 1937 → tái suy thoái", "Thời điểm rút hỗ trợ quan trọng như liều thuốc"]),

"Mỹ 2008–2014": dict(
 so=dict(t="Tỷ lệ thất nghiệp: Mỹ phục hồi nhanh, khu vực euro chậm (%)", u="%", x=["2008", "2009", "2010", "2011", "2012", "2013", "2014", "2015"],
         s=[("Mỹ", [5.8, 9.3, 9.6, 8.9, 8.1, 7.4, 6.2, 5.3]), ("Khu vực euro", [7.6, 9.6, 10.2, 10.2, 11.4, 12.0, 11.6, 10.9])], note="trung bình năm, làm tròn"),
 tl=[("2008–2009", "Mỹ: TARP, QE, kích thích ~800 tỷ USD"), ("5/2010", "!Gói cứu trợ đầu tiên cho Hy Lạp, châu Âu thắt lưng buộc bụng"),
     ("2011", "ECB tăng lãi suất (sai thời điểm)"), ("2012", "Cơ cấu nợ tư nhân của Hy Lạp"), ("7/2012", "!Draghi: 'làm bất cứ điều gì cần thiết'"), ("2015", "ECB bắt đầu QE")],
 ch=["Nợ hộ gia đình Mỹ ~100% thu nhập; nợ công Nam Âu", "Vỡ bong bóng nhà đất, khủng hoảng nợ công châu Âu",
     "Mỹ dùng đủ 4 cần gạt nhanh; châu Âu thiếu cần gạt 'in tiền'", "Mỹ hồi phục sớm; châu Âu suy thoái kép, thất nghiệp trẻ rất cao",
     "Nước tự in được đồng tiền mình vay giảm nợ êm hơn"]),

"Hệ thống tài chính liên thông": dict(
 tl=[("16/3/2008", "Bear Stearns bán cho JPMorgan"), ("13–14/9/2008", "Cuối tuần định mệnh ở Fed New York"), ("15/9/2008", "!Lehman phá sản, Merrill bán mình"),
     ("16/9/2008", "!AIG được cứu"), ("21/9/2008", "Goldman, Morgan Stanley thành tập đoàn ngân hàng"), ("23/9/2008", "Buffett rót 5 tỷ USD vào Goldman"),
     ("13/10/2008", "!Séc giấy 9 tỷ USD của Mitsubishi UFJ cho Morgan Stanley; 9 ngân hàng nhận vốn TARP")],
 ch=[("Mạng lưới", "ngân hàng vay mượn, bảo hiểm cho nhau chằng chịt"), ("Ngòi nổ", "một mắt xích (Lehman) đứt"),
     ("Tháo chạy", "đối tác rút vốn qua đêm, bán khống cổ phiếu"), ("Phản ứng", "bán mình, đổi mô hình, gọi vốn, nhà nước cứu"),
     ("Kết quả", "ngân hàng đầu tư độc lập biến mất; ngân hàng lớn càng lớn")]),

"Merrill Lynch bán mình": dict(
 bar=dict(t="Giá mỗi cổ phiếu (USD) – bán sớm hay chờ?", d=[("Merrill – giá thị trường thứ Sáu 12/9/2008", 17, "#e0a100"),
          ("Merrill – giá Bank of America trả", 29, "#0f766e"), ("Lehman – cổ đông nhận được", 0.0001, "#c8102e")], u=" USD",
          note="cổ đông Lehman gần như mất trắng"),
 tl=[("Thứ Bảy 13/9/2008", "Thain nhận ra Merrill có thể là người tiếp theo, gọi Ken Lewis"), ("Chủ nhật 14/9", "Chốt bán ~50 tỷ USD trong ~36 giờ"),
     ("Thứ Hai 15/9", "!Công bố thoả thuận – cùng ngày Lehman phá sản"), ("Quý 4/2008", "Merrill lỗ >15 tỷ USD, Lewis muốn rút"),
     ("12/2008–1/2009", "Nhà nước ép hoàn tất, Bank of America nhận thêm 20 tỷ vốn + bảo lãnh"), ("2009", "Thain, rồi Lewis rời ghế")],
 wl=(["Cổ đông Merrill (giá cao gần gấp đôi)", "Hệ thống tài chính (bớt một vụ đổ vỡ)"], ["Cổ đông Bank of America (gánh lỗ ẩn)", "Người đóng thuế (cứu trợ thêm)"])),

"Goldman, Morgan Stanley và Buffett": dict(
 bar=dict(t="Tiền 'kiên nhẫn' giữa khủng hoảng (tỷ USD)", u=" tỷ", d=[("Buffett → Goldman (cổ tức 10%/năm)", 5, "#0f766e"),
          ("Mitsubishi UFJ → Morgan Stanley", 9, "#1d6fb8"), ("TARP → mỗi ngân hàng", 10, "#e0a100")]),
 tl=[("Tuần 15–19/9/2008", "Cổ phiếu Goldman, Morgan Stanley bị bán khống, khách rút tiền"), ("21/9", "Fed cho chuyển thành tập đoàn ngân hàng"),
     ("23/9", "!Buffett đầu tư 5 tỷ USD vào Goldman"), ("29/9", "Mitsubishi UFJ cam kết 9 tỷ USD cho Morgan Stanley"),
     ("13/10", "!Séc giấy 9 tỷ USD được trao"), ("16/10/2008", "Buffett viết 'Buy American. I Am.'"), ("2009", "Hai ngân hàng trả lại tiền TARP")],
 ch=["Mô hình vay ngắn hạn để đầu tư rủi ro", "Lehman sụp → 'ai tiếp theo?'", "Đổi mô hình + gọi vốn từ nhà đầu tư uy tín",
     "Sống sót; người bỏ tiền lúc sợ hãi lãi lớn", "Có tiền mặt trong khủng hoảng là quyền lực"]),

"Khi cả hệ thống tin một điều sai": dict(
 tl=[("2003–2005", "Cho vay dưới chuẩn bùng nổ, lãi suất 'mồi'"), ("2005", "!Burry đọc bản cáo bạch, mua CDS đặt cược ngược"),
     ("2006", "Giá nhà Mỹ đạt đỉnh, nhà đầu tư của Burry nổi giận"), ("1/2007", "Eisman ở hội nghị Las Vegas: cả ngành vẫn tin mọi thứ ổn"),
     ("4/2007", "New Century – hãng cho vay dưới chuẩn lớn – phá sản"), ("cuối 2007", "!Làn sóng vỡ nợ, các cược ngược lãi khổng lồ"), ("9/2008", "Lehman sụp")],
 ch=[("Người vay", "không thu nhập ổn định vẫn được vay"), ("Người cho vay", "bán ngay khoản vay để lấy phí"), ("Ngân hàng", "đóng gói thành MBS, CDO"),
     ("Xếp hạng", "chấm AAA vì được bên phát hành trả tiền"), ("Nhà đầu tư", "mua vì tin AAA → rủi ro dồn ở cuối chuỗi")],
 wl=(["Burry, Eisman, Cornwall (đặt cược ngược)", "Ngân hàng thu phí trước khi vỡ"], ["~10 triệu gia đình Mỹ mất nhà (ước tính)", "Nhà đầu tư mua CDO 'AAA'", "Người đóng thuế"])),

"Cỗ máy CDO": dict(
 ch=[("1. Khoản vay", "hàng nghìn khoản vay nhà dưới chuẩn"), ("2. MBS", "gom lại, chia lớp: AAA ở trên, BBB ở dưới"),
     ("3. CDO", "lấy các lớp BBB khó bán gom thành sản phẩm mới, chia lớp lần nữa"), ("4. Phù phép", "phần lớn CDO được chấm AAA vì 'các vùng không vỡ cùng lúc'"),
     ("5. Sự thật", "giá nhà giảm toàn quốc ~30% → tất cả vỡ cùng lúc")]),

"Cornwall Capital": dict(
 bar=dict(t="Cược bất đối xứng: lỗ ít, thắng nhiều", log=True, d=[("Vốn khởi đầu 2003 (USD)", 110000, "#1d6fb8"), ("Vài năm sau (USD)", 30000000, "#0f766e")],
          note="khoản cược vào lớp AA của CDO thắng khoảng 80 lần số tiền bỏ ra"),
 ch=[("Ý tưởng", "thị trường định giá quá rẻ các biến cố hiếm"), ("Cách làm", "mua quyền chọn/CDS rẻ – nếu sai chỉ mất phí"),
     ("2006", "CDS trên lớp AA của CDO được bán như 'gần như không thể vỡ'"), ("2007–2008", "vỡ cùng lúc → lãi gấp hàng chục lần"),
     ("Bài học", "hỏi thị trường đang định giá xác suất bao nhiêu, mình nghĩ bao nhiêu")]),

"Bong bóng nào cũng đi qua 5 cảnh": dict(
 tl=[("1636–1637", "!Hoa tulip ở Hà Lan"), ("1720", "Mississippi (Pháp), South Sea (Anh)"), ("1840s", "Cơn sốt đường sắt ở Anh"), ("1929", "!Phố Wall"),
     ("1989", "Nhật Bản: cổ phiếu và đất"), ("2000", "!Dot-com"), ("2006–2007", "Nhà đất Mỹ"), ("2007 & 2021", "Việt Nam: chứng khoán, đất nền, trái phiếu doanh nghiệp")],
 ch=[("1. Thay đổi lớn", "hoa quý hiếm, đường sắt, internet, mở cửa"), ("2. Bùng nổ", "tín dụng mở rộng, giá tăng"),
     ("3. Hưng phấn", "người ngoài ngành lao vào, 'thời đại mới'"), ("4. Căng thẳng", "người trong cuộc chốt lời, lừa đảo bị lộ"),
     ("5. Hoảng loạn – ghê sợ", "bán tháo, nhiều năm không ai muốn nhắc tới")]),

"Bong bóng dot-com": dict(
 so=dict(t="Chỉ số Nasdaq (điểm) – 15 năm để quay lại đỉnh", u="điểm", x=["1995", "1997", "1998", "1999", "3/2000", "2001", "10/2002", "2007", "2015"],
         s=[("Nasdaq", [1052, 1570, 2193, 4069, 5048, 1950, 1114, 2652, 5007])], note="số làm tròn"),
 tl=[("8/1995", "Netscape lên sàn – mở màn"), ("12/1996", "Greenspan cảnh báo 'hưng phấn phi lý' – thị trường tăng thêm 3 năm"), ("1998", "Fed hạ lãi suất sau LTCM"),
     ("1999", "Hàng trăm công ty '.com' lên sàn"), ("10/3/2000", "!Nasdaq đỉnh ~5.048"), ("11/2000", "Pets.com phá sản"), ("10/2002", "!Nasdaq đáy ~1.114 (–78%)")],
 wl=(["Người dùng (hạ tầng internet rẻ về sau)", "Công ty sống sót: Amazon, eBay", "Ngân hàng thu phí IPO"], ["Người mua ở đỉnh", "Nhân viên giữ cổ phiếu công ty", "Công ty không lợi nhuận"])),

"Mô hình Minsky": dict(
 ch=[("Người vay 'phòng ngừa'", "thu nhập trả được cả gốc lẫn lãi – an toàn"), ("Người vay 'đầu cơ'", "thu nhập chỉ đủ trả lãi, phải đảo nợ gốc"),
     ("Người vay 'Ponzi'", "không đủ trả lãi – sống nhờ giá tài sản tăng hoặc vay mới"), ("Khoảnh khắc Minsky", "giá ngừng tăng / lãi suất tăng → bán tháo"),
     ("Bài học", "thời gian ổn định càng dài, đòn bẩy càng tích tụ")],
 tl=[("1986", "Minsky xuất bản 'Stabilizing an Unstable Economy'"), ("1996", "Minsky mất, ít được biết đến"), ("2007", "!Cụm từ 'khoảnh khắc Minsky' phổ biến khi nhà đất Mỹ vỡ"),
     ("2021–2022", "Doanh nghiệp bất động sản Trung Quốc, Việt Nam phát hành trái phiếu mới trả trái phiếu cũ")]),

"Khủng hoảng không 'bất ngờ'": dict(
 bar=dict(t="Sau một khủng hoảng ngân hàng lớn, trung bình… (Reinhart & Rogoff)",
          d=[("Giá nhà giảm (%) – kéo dài ~6 năm", 35, "#c8102e"), ("Giá cổ phiếu giảm (%)", 55, "#c8102e"),
             ("Thất nghiệp tăng (điểm %)", 7, "#e0a100"), ("Nợ chính phủ tăng sau 3 năm (%)", 86, "#7b2cbf")]),
 ch=[("Đèn 1", "tín dụng tăng nhanh hơn GDP nhiều năm"), ("Đèn 2", "giá nhà tăng mạnh"), ("Đèn 3", "vốn ngoại đổ vào + thâm hụt vãng lai lớn"),
     ("Đèn 4", "nợ ngắn hạn ngoại tệ lớn hơn dự trữ"), ("Đèn 5", "'lần này khác' lan khắp nơi")]),

"Thái Lan 1997": dict(
 so=dict(t="Baht đổi 1 USD – mất hơn nửa giá trị", u="baht/USD", x=["1996", "6/1997", "7/1997", "10/1997", "1/1998", "12/1998"],
         s=[("Baht/USD", [25, 25, 30, 40, 56, 37])], note="số làm tròn"),
 tl=[("1993", "Lập BIBF – doanh nghiệp vay USD dễ dàng"), ("1996", "Thâm hụt vãng lai ~8% GDP, Bangkok thừa văn phòng"), ("đầu 1997", "Quỹ đầu cơ bán khống baht, NHTW đốt dự trữ"),
     ("2/7/1997", "!Thả nổi baht"), ("8/1997", "Gói IMF ~17 tỷ USD"), ("12/1997", "Đóng cửa vĩnh viễn 56 công ty tài chính"), ("5/1998", "!Khủng hoảng lan, Suharto (Indonesia) từ chức")],
 ch=["Neo tỷ giá + mở cửa vốn + tín dụng nóng", "Vay ngắn hạn USD đầu tư bất động sản baht", "Vốn ngoại quay lưng, dự trữ cạn",
     "Baht sụp, GDP 1998 giảm ~10%, lan khắp châu Á", "Tránh 'lệch kép': lệch kỳ hạn và lệch đồng tiền"]),

"Đường cong lợi suất đảo ngược": dict(
 tl=[("1978–1980", "Đảo ngược → suy thoái 1980"), ("1989", "Đảo ngược → suy thoái 1990"), ("2000", "Đảo ngược → suy thoái 2001"),
     ("2006–2007", "!Đảo ngược → suy thoái 2008"), ("2019", "Đảo ngược → suy thoái 2020 (do COVID)"), ("2022–2024", "!Đảo ngược sâu và lâu kỷ lục – chưa suy thoái tới 2024")],
 ch=[("Bình thường", "vay dài hạn lãi cao hơn ngắn hạn"), ("Đảo ngược", "NHTW đẩy lãi suất ngắn hạn rất cao; thị trường tin tương lai phải hạ"),
     ("Cơ chế", "ngân hàng vay ngắn cho vay dài kém lãi → siết tín dụng"), ("Thường gặp", "suy thoái 6–24 tháng sau"),
     ("Thận trọng", "nguy hiểm nhất khi đường cong dốc trở lại vì NHTW cắt lãi suất gấp")]),

"Dập lửa khủng hoảng": dict(
 ch=[("1. Chặn tháo chạy", "bơm thanh khoản, bảo đảm tiền gửi"), ("2. Nói rõ", "một thông điệp, một người có thẩm quyền"),
     ("3. Tách nợ xấu", "lập 'ngân hàng xấu' xử lý riêng"), ("4. Tái cấp vốn", "ngân hàng còn sống được bơm vốn, ngân hàng chết thì đóng/sáp nhập"),
     ("5. Chia thiệt hại", "cổ đông mất trước, rồi trái chủ, cuối cùng mới đến người đóng thuế")],
 tl=[("1990–1991", "Thuỵ Điển: bong bóng bất động sản – tín dụng vỡ"), ("9/1992", "!Lãi suất qua đêm có lúc 500% để giữ đồng krona"),
     ("9/1992", "!Nhà nước bảo đảm toàn bộ nghĩa vụ ngân hàng"), ("11/1992", "Thả nổi krona"), ("1993", "Ngân hàng xấu Securum, Retriva tiếp nhận nợ xấu"),
     ("cuối 1990s", "Bán dần tài sản, cổ phần hoá – chi phí ròng thấp hơn dự kiến")]),

"Hàn Quốc 1997–1998": dict(
 so=[dict(t="Won đổi 1 USD", u="won/USD", x=["10/1997", "11/1997", "12/1997", "12/1998", "2000"], s=[("Won/USD", [915, 1163, 1960, 1200, 1130])], note="số làm tròn"),
     dict(t="Tăng trưởng GDP Hàn Quốc (%)", u="%/năm", x=["1996", "1997", "1998", "1999", "2000"], s=[("GDP", [7.6, 6.2, -5.1, 11.5, 9.1])])],
 tl=[("10–11/1997", "Ngân hàng nước ngoài ngừng gia hạn nợ ngắn hạn"), ("12/1997", "!Gói hỗ trợ ~57–58 tỷ USD (IMF dẫn đầu)"),
     ("cuối 12/1997", "!Các ngân hàng quốc tế đồng loạt gia hạn nợ"), ("1/1998", "~3,5 triệu người góp ~227 tấn vàng"), ("1999", "Daewoo sụp đổ"), ("8/2001", "Trả hết nợ IMF trước hạn")],
 wl=(["Doanh nghiệp sống sót mạnh hơn (Samsung, Hyundai, LG)", "Nhà đầu tư mua tài sản giá rẻ 1998"], ["Người lao động mất việc", "Chaebol nợ cao (Daewoo)", "Cổ đông ngân hàng yếu"])),

"Bảo hiểm tiền gửi và cuộc tháo chạy": dict(
 bar=dict(t="Silicon Valley Bank (tỷ USD)", u=" tỷ", d=[("Tiền gửi cuối 2019", 62, "#1d6fb8"), ("Tiền gửi cuối 2021", 189, "#e0a100"),
          ("Rút trong 1 ngày (9/3/2023)", 42, "#c8102e")], note="khoảng 90% tiền gửi vượt hạn mức bảo hiểm 250.000 USD"),
 tl=[("2020–2021", "Tiền gửi tăng ~3 lần, mua trái phiếu dài hạn lãi thấp"), ("2022", "Fed tăng lãi suất nhanh, trái phiếu lỗ"),
     ("8/3/2023", "SVB báo lỗ 1,8 tỷ USD, cần gọi vốn"), ("9/3/2023", "!Khách rút ~42 tỷ USD trong một ngày"), ("10/3/2023", "!Đóng cửa"),
     ("12/3/2023", "Bảo đảm toàn bộ tiền gửi; Fed lập chương trình cho vay BTFP"), ("19/3 & 1/5/2023", "Credit Suisse sáp nhập UBS; First Republic bán cho JPMorgan")],
 ch=["Vốn ngắn (tiền gửi) đặt vào tài sản dài hạn lãi thấp", "Lãi suất tăng nhanh + tin trên mạng xã hội", "Rút tiền bằng điện thoại trong vài giờ",
     "3 ngân hàng Mỹ sụp trong 2 tháng; nhà nước bảo đảm toàn bộ", "Rủi ro cổ điển, tốc độ thời đại số"]),
}
