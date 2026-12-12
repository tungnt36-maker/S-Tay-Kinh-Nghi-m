# -*- coding: utf-8 -*-
# Minh hoạ: Bản đồ chung + Nhóm Tiền tệ. Khoá = phần đầu tiêu đề mục. "!" ở đầu = mốc quan trọng (tô đỏ).
VIS = {
"Bức tranh vĩ mô trong 1 trang": dict(map=True,
 tl=[("1929–1933", "!Đại khủng hoảng – bản vị vàng + vỡ ngân hàng"), ("1944", "Bretton Woods: USD thành trung tâm thế giới"),
     ("1971", "Nixon bỏ vàng – thời đại tiền giấy"), ("1973", "!Cấm vận dầu – giá dầu ×4"), ("1985", "Hiệp định Plaza → bong bóng Nhật"),
     ("1997", "!Khủng hoảng châu Á (Thái Lan, Hàn Quốc)"), ("2008", "!Lehman sụp – khủng hoảng toàn cầu, QE"),
     ("2020", "COVID: lãi suất 0%, bơm tiền kỷ lục"), ("2022", "!Lạm phát ~9% ở Mỹ, Fed tăng lãi suất nhanh nhất 40 năm; chiến sự Ukraine")]),

"Đọc nhóm Tiền tệ": dict(
 tl=[("1913", "Fed ra đời sau khủng hoảng ngân hàng 1907"), ("1925", "Anh quay lại bản vị vàng ở giá cao"),
     ("1929–1933", "!Đại khủng hoảng – thắt chặt sai lúc"), ("1944", "Bretton Woods"), ("1971", "USD bỏ vàng"),
     ("1979–1982", "!Volcker dập lạm phát, lãi suất ~20%"), ("2008–2014", "!Lãi suất 0% + QE"), ("2022", "Thắt chặt mạnh trở lại")],
 ch=[("Tiền rẻ", "NHTW hạ lãi suất / bơm tiền"), ("Tín dụng nở", "vay dễ, giá nhà – cổ phiếu tăng"),
     ("Quá nhiệt", "lạm phát hoặc bong bóng"), ("Thắt chặt", "NHTW tăng lãi suất, rút tiền"),
     ("Đổ vỡ → cứu", "hoảng loạn → NHTW hạ lãi suất → vòng mới bắt đầu")]),

"Ngân hàng trung ương học từ sai lầm": dict(
 so=dict(t="Lãi suất Fed qua 60 năm (trung bình năm, %)", u="%/năm",
         x=["1965", "1974", "1981", "1990", "2000", "2003", "2007", "2009", "2015", "2019", "2021", "2023"],
         s=[("Lãi suất liên bang", [4.1, 10.5, 16.4, 8.1, 6.2, 1.1, 5.0, 0.2, 0.1, 2.2, 0.1, 5.0])],
         note="số làm tròn"),
 ch=[("1965–1979", "Fed chiều chính trị → lạm phát vào kỳ vọng"), ("1979–1982", "Volcker: lãi suất ~20%, chấp nhận suy thoái"),
     ("1983–2007", "'Đại ôn hoà': lạm phát thấp, uy tín cao"), ("Sau 2008", "lãi suất trung tính thấp → chạm 0% → QE, định hướng tương lai"),
     ("2021–2022", "chậm nhận ra lạm phát → phải tăng lãi suất rất nhanh")]),

"Cú sốc Volcker": dict(
 so=dict(t="Lạm phát và lãi suất Mỹ 1977–1984 (%, trung bình năm)", u="%",
         x=["1977", "1978", "1979", "1980", "1981", "1982", "1983", "1984"],
         s=[("Lãi suất Fed", [5.5, 7.9, 11.2, 13.4, 16.4, 12.3, 9.1, 10.2]), ("Lạm phát CPI", [6.5, 7.6, 11.3, 13.5, 10.3, 6.2, 3.2, 4.3])],
         note="lãi suất có lúc chạm ~20% trong năm 1980–1981"),
 tl=[("8/1979", "Volcker làm chủ tịch Fed, lạm phát >11%"), ("6/10/1979", "!'Tối thứ Bảy': Fed để lãi suất tự do tăng"),
     ("3/1980", "Lạm phát đỉnh ~14,8%"), ("1980", "Suy thoái lần 1, Fed nới sớm → lạm phát quay lại"),
     ("1981", "!Lãi suất ~20%, suy thoái lần 2"), ("8/1982", "Mexico mất khả năng trả nợ – khủng hoảng nợ Mỹ Latinh"),
     ("12/1982", "Thất nghiệp ~10,8%"), ("1983", "!Lạm phát còn ~3% – thắng")],
 ch=["15 năm Fed chiều chính trị, lãi suất thực âm", "Cú sốc dầu 1979 (cách mạng Iran)", "Lãi suất ~20%, 2 cuộc suy thoái",
     "Lạm phát gãy; USD mạnh → Mỹ Latinh vỡ nợ", "Đừng nới sớm khi lạm phát đã vào kỳ vọng"],
 wl=(["Người gửi tiết kiệm", "Người mua trái phiếu năm 1981–1982 (giá trái phiếu tăng 40 năm sau đó)", "Uy tín Fed, đồng USD"],
     ["Nông dân, xây dựng, công nghiệp nặng Mỹ", "Các nước nợ USD (Mexico, Brazil, Argentina)", "Người lao động mất việc"])),

"QE và định hướng tương lai": dict(
 so=dict(t="Bảng cân đối của Fed (nghìn tỷ USD)", u="nghìn tỷ USD",
         x=["2007", "2009", "2012", "2014", "2019", "2020", "2022", "2024"],
         s=[("Tài sản của Fed", [0.9, 2.2, 2.9, 4.5, 3.8, 7.4, 8.9, 6.9])], note="số làm tròn, cuối năm hoặc đỉnh"),
 tl=[("11/2008", "QE1: mua trái phiếu thế chấp nhà đất"), ("12/2008", "!Lãi suất về 0–0,25%"), ("11/2010", "QE2: 600 tỷ USD"),
     ("9/2012", "QE3: mua không giới hạn thời gian"), ("5/2013", "!'Taper Tantrum' – lợi suất 10 năm 1,6% → ~3%, vốn rút khỏi nước mới nổi"),
     ("3/2020", "!COVID: QE không giới hạn"), ("2022", "Tăng lãi suất + thu hẹp bảng cân đối (QT)")],
 ch=["Lãi suất đã 0% mà kinh tế vẫn yếu", "Khủng hoảng 2008, rồi COVID 2020", "Fed mua trái phiếu → lợi suất dài hạn giảm → tiền đẩy sang cổ phiếu, nhà đất",
     "Kinh tế phục hồi; giá tài sản tăng mạnh; nước mới nổi chịu sóng vốn", "Thị trường phản ứng với 'lời nói' của Fed mạnh như hành động"],
 wl=(["Người có cổ phiếu, nhà đất", "Người đi vay, chính phủ", "Doanh nghiệp vay rẻ"],
     ["Người gửi tiết kiệm, quỹ hưu trí", "Người trẻ chưa có tài sản", "Nước mới nổi khi Fed đảo chiều"])),

"Khủng hoảng thanh khoản phải dập": dict(
 tl=[("2/2006", "Bernanke làm chủ tịch Fed"), ("8/2007", "Thị trường vay ngắn hạn bắt đầu căng"), ("3/2008", "!Bear Stearns được bán cho JPMorgan (Fed gánh ~29 tỷ USD)"),
     ("7/9/2008", "Nhà nước tiếp quản Fannie Mae, Freddie Mac"), ("15/9/2008", "!Lehman phá sản"), ("16/9/2008", "!Cứu AIG 85 tỷ USD"),
     ("3/10/2008", "Gói TARP 700 tỷ USD"), ("5/2009", "Kết quả kiểm tra sức chịu đựng – niềm tin trở lại")],
 ch=[("Gốc rễ", "nợ nhà đất dưới chuẩn + đòn bẩy cao + vốn vay ngắn hạn"), ("Ngòi nổ", "giá nhà giảm, tài sản thế chấp mất giá"),
     ("Tháo chạy", "đối tác ngừng cho vay qua đêm – ngân hàng chết vì thiếu tiền mặt"), ("Ba lớp cứu", "Fed cho vay → Bộ Tài chính bơm vốn → kiểm tra sức chịu đựng"),
     ("Bài học", "nhanh, đủ lớn, rõ ràng – cái giá của không làm gì luôn lớn hơn")]),

"Tuần lễ Lehman – AIG": dict(
 tl=[("Chủ nhật 14/9", "Họp ở Fed New York, không ai mua Lehman; Bank of America chọn Merrill"),
     ("Thứ Hai 15/9", "!Lehman nộp đơn phá sản (~600 tỷ USD tài sản)"), ("Thứ Ba 16/9", "!Fed cho AIG vay 85 tỷ USD, nhận ~80% cổ phần; quỹ Reserve Primary 'vỡ 1 USD'"),
     ("29/9", "Quốc hội bác TARP lần đầu – Dow Jones giảm ~778 điểm"), ("3/10", "TARP được thông qua")],
 bar=dict(t="Quy mô các vụ (tỷ USD)", u=" tỷ",
          d=[("Tài sản Lehman khi phá sản", 600, "#c8102e"), ("Tổng hỗ trợ cho AIG", 180, "#1d6fb8"), ("Fed gánh tài sản xấu Bear Stearns", 29, "#e0a100")]),
 ch=["Cả hai: đòn bẩy cao, ôm tài sản nhà đất, vay ngắn hạn", "Lehman không có người mua, Fed nói thiếu tài sản đảm bảo",
     "AIG có công ty con khoẻ làm đảm bảo, và là 'người bán bảo hiểm' cho cả hệ thống", "Lehman sụp → hoảng loạn toàn cầu; AIG được cứu → chặn dây chuyền",
     "Rủi ro hệ thống đo bằng số mối liên kết, không chỉ quy mô"],
 wl=(["Đối tác của AIG (được trả đủ 100%)", "Nhà nước Mỹ (thu lãi ~23 tỷ từ AIG về sau)"], ["Cổ đông, trái chủ Lehman", "Cổ đông AIG (gần như mất trắng)", "Nhà đầu tư toàn cầu trong cơn hoảng loạn"])),

"Gói TARP và bài kiểm tra": dict(
 tl=[("3/10/2008", "TARP 700 tỷ USD được ký"), ("13/10/2008", "9 ngân hàng lớn nhất được 'mời' nhận vốn cùng lúc"),
     ("2/2009", "Công bố sẽ kiểm tra sức chịu đựng 19 ngân hàng"), ("3/2009", "!Đáy thị trường chứng khoán Mỹ"),
     ("5/2009", "!Kết quả: 10 ngân hàng thiếu tổng ~75 tỷ USD, phải gọi vốn trong 6 tháng"), ("6/2009", "Nhiều ngân hàng lớn trả lại tiền TARP")],
 bar=dict(t="Kiểm tra sức chịu đựng tháng 5/2009", d=[("Ngân hàng được kiểm tra", 19, "#1d6fb8"), ("Ngân hàng cần thêm vốn", 10, "#c8102e"), ("Số vốn thiếu (tỷ USD)", 75, "#e0a100")]),
 ch=["Không ai biết ai ôm bao nhiêu tài sản xấu", "Bơm tiền chưa đủ – cổ phiếu ngân hàng vẫn rơi", "Kiểm tra công khai từng ngân hàng + lưới đỡ của nhà nước",
     "Vốn tư nhân quay lại, ngân hàng phục hồi; châu Âu làm nửa vời nên kéo dài", "Biến nỗi sợ không đo được thành con số giải quyết được"]),

"Bốn ông thống đốc": dict(
 tl=[("1914", "Thế chiến I – các nước tạm bỏ vàng, in tiền đánh trận"), ("1919", "Hoà ước Versailles: Đức phải bồi thường"),
     ("1923", "!Siêu lạm phát Đức"), ("1925", "Anh quay lại vàng ở 4,86 USD/bảng (quá cao)"), ("1927", "Strong hạ lãi suất Mỹ để giúp Anh"),
     ("10/1929", "!Phố Wall sụp đổ"), ("5/1931", "!Creditanstalt (Áo) sụp – dây chuyền châu Âu"), ("9/1931", "Anh bỏ vàng → phục hồi sớm"),
     ("1933", "Mỹ bỏ vàng (Roosevelt)"), ("1936", "Pháp – nước giữ vàng lâu nhất – mới bỏ")],
 ch=[("Gốc rễ", "nợ chiến tranh + bồi thường chảy vòng tròn Mỹ → Đức → Anh/Pháp → Mỹ"), ("Vòng kim cô", "bản vị vàng buộc nước mất vàng phải thắt chặt"),
     ("Ngòi nổ", "Mỹ ngừng cho vay, Phố Wall sụp, ngân hàng đổ"), ("Hậu quả", "thất nghiệp 25–30%, thương mại thế giới mất ~2/3, Hitler lên nắm quyền"),
     ("Bài học", "nước nào bỏ 'vòng kim cô' sớm thì thoát sớm; cần hợp tác quốc tế")]),

"Siêu lạm phát Đức 1923": dict(
 bar=dict(t="Bao nhiêu mark đổi 1 USD?", log=True,
          d=[("1914", 4.2, "#1d6fb8"), ("Cuối 1919", 47, "#1d6fb8"), ("Cuối 1921", 190, "#e0a100"), ("Cuối 1922", 7400, "#e0a100"),
             ("11/1923", 4.2e12, "#c8102e")], note="11/1923: khoảng 4.200 tỷ mark"),
 tl=[("1919", "Versailles – nghĩa vụ bồi thường"), ("1921", "Chốt 132 tỷ mark vàng"), ("1/1923", "!Pháp – Bỉ chiếm vùng Ruhr, Đức in tiền trả lương đình công"),
     ("11/1923", "!Đỉnh siêu lạm phát; Schacht phát hành Rentenmark (1 mới = 1.000 tỷ cũ)"), ("1924", "Kế hoạch Dawes giãn nợ, Mỹ cho vay"), ("1933", "Hitler lên nắm quyền")],
 ch=["Nợ bồi thường vượt khả năng trả", "Pháp chiếm Ruhr", "Chính phủ in tiền → mất niềm tin → tiêu ngay khi có tiền → giá tăng theo giờ",
     "Trung lưu mất trắng tiết kiệm; niềm tin vào dân chủ sụp", "Nợ không trả nổi sẽ không được trả – vấn đề chỉ là bằng cách nào"],
 wl=(["Người đi vay (nợ bốc hơi)", "Tập đoàn công nghiệp nợ nhiều", "Người giữ tài sản thực, ngoại tệ"], ["Trung lưu, người hưu trí", "Người gửi tiết kiệm, giữ trái phiếu", "Người làm công ăn lương"])),

"Năm 1931: dây chuyền": dict(
 tl=[("5/1931", "!Creditanstalt (Vienna) công bố lỗ nặng"), ("6/1931", "Hoover đề xuất hoãn nợ – Pháp chần chừ ~2 tuần"),
     ("7/1931", "Ngân hàng Đức (Danatbank) sụp"), ("21/9/1931", "!Anh bỏ vàng, bảng mất ~25%"), ("10/1931", "Fed TĂNG lãi suất để giữ vàng – sai lầm"),
     ("3/1933", "Roosevelt: nghỉ ngân hàng, bảo hiểm tiền gửi, bỏ vàng")],
 bar=dict(t="Giữ vàng càng lâu, khủng hoảng càng dài",
          d=[("Anh – bỏ năm 1931, phục hồi từ 1932", 2, "#0f766e"), ("Mỹ – bỏ năm 1933", 4, "#e0a100"), ("Pháp – bỏ năm 1936, suy thoái dài nhất", 7, "#c8102e")],
          u=" năm", note="số năm còn giữ vàng sau khi khủng hoảng nổ ra (1929)"),
 ch=["Bản vị vàng + nợ chiến tranh + các nước nghi kỵ nhau", "Một ngân hàng lớn ở Áo sụp", "Vốn tháo chạy qua biên giới; mỗi nước tăng lãi suất giữ vàng",
     "Tổng lượng tiền thế giới co lại → Đại khủng hoảng", "Lấy lại tự chủ tiền tệ sớm; khủng hoảng lan rộng cần hợp tác"]),

"Lãi suất là giá của thời gian": dict(
 so=dict(t="Lợi suất trái phiếu Mỹ 10 năm (%, trung bình năm) – 40 năm giảm rồi đảo chiều", u="%",
         x=["1981", "1990", "2000", "2008", "2012", "2016", "2020", "2023"], s=[("Lợi suất 10 năm", [13.9, 8.6, 6.0, 3.7, 1.8, 1.8, 0.9, 4.0])],
         note="số làm tròn"),
 ch=[("Lãi suất thấp", "tương lai được 'chiết khấu' rất nhẹ"), ("Định giá mất neo", "tài sản nào cũng có vẻ rẻ"),
     ("Hệ quả", "bong bóng, doanh nghiệp xác sống, nợ phình, bất bình đẳng"), ("Đảo chiều", "lạm phát quay lại → lãi suất tăng → tổ chức đặt cược tiền rẻ gãy"),
     ("Bài học", "không có tiền rẻ nào kéo dài mãi")]),

"Bong bóng Mississippi": dict(
 tl=[("1715", "Louis XIV mất, nước Pháp ngập nợ"), ("1716", "John Law lập Banque Générale, phát hành tiền giấy"),
     ("1717–1719", "Công ty Mississippi độc quyền, đổi nợ công lấy cổ phiếu"), ("cuối 1719", "!Cổ phiếu ~10.000 livre, chữ 'millionaire' ra đời"),
     ("đầu 1720", "Người giàu chốt lời, đổi ra vàng; Law cấm giữ vàng"), ("cuối 1720", "!Hệ thống sụp, Law trốn khỏi Pháp; bong bóng South Sea ở Anh cũng vỡ")],
 bar=dict(t="Giá cổ phiếu Công ty Mississippi (livre)", d=[("Đầu đợt tăng (1719)", 500, "#1d6fb8"), ("Đỉnh (cuối 1719)", 10000, "#c8102e")], note="tăng khoảng 20 lần rồi mất gần hết"),
 ch=["Nhà nước ngập nợ", "In tiền giấy cho dân vay mua cổ phiếu", "Giá cổ phiếu tăng → làm thế chấp → in thêm tiền (vòng lặp)",
     "Niềm tin gãy → sụp; Pháp sợ ngân hàng, tiền giấy gần 80 năm", "Giá dựa trên tiền in ra, không dựa trên dòng tiền thật, thì sẽ sụp"]),

"Kỷ nguyên lãi suất 0% và âm": dict(
 so=dict(t="Mỹ 2019–2024: lạm phát quay lại, lãi suất đuổi theo (%)", u="%",
         x=["2019", "2020", "2021", "2022", "2023", "2024"],
         s=[("Lạm phát CPI", [1.8, 1.2, 4.7, 8.0, 4.1, 2.9]), ("Lãi suất Fed", [2.2, 0.4, 0.1, 1.7, 5.0, 5.1])], note="trung bình năm"),
 tl=[("6/2014", "ECB đưa lãi suất tiền gửi xuống âm"), ("1/2016", "Nhật Bản lãi suất âm"), ("12/2020", "!~18.000 tỷ USD trái phiếu có lợi suất âm trên thế giới"),
     ("3/2022", "Fed bắt đầu tăng lãi suất"), ("9/2022", "!Khủng hoảng quỹ hưu trí Anh (LDI)"), ("3/2023", "!Silicon Valley Bank sụp vì lỗ trái phiếu"),
     ("3/2024", "Nhật thoát lãi suất âm")],
 wl=(["Chủ tài sản, người vay lớn", "Chính phủ (vay rẻ)", "Quỹ đầu tư tư nhân dùng đòn bẩy"], ["Người tiết kiệm, quỹ hưu trí", "Người trẻ mua nhà", "Nước mới nổi khi Fed đảo chiều (Sri Lanka, Ai Cập…)"])),

"Vì sao đồng USD vẫn là 'vua'": dict(
 bar=dict(t="Tỷ trọng các đồng tiền trong dự trữ ngoại hối thế giới (~2024)", u="%",
          d=[("Đô la Mỹ", 58, "#1d6fb8"), ("Euro", 20, "#0f766e"), ("Yên Nhật", 6, "#e0a100"), ("Bảng Anh", 5, "#7b2cbf"), ("Nhân dân tệ", 2, "#c8102e")],
          note="số làm tròn, theo dữ liệu IMF (COFER)"),
 so=dict(t="Tỷ trọng USD trong dự trữ thế giới – giảm rất chậm (%)", u="%", x=["2000", "2005", "2010", "2015", "2020", "2024"], s=[("USD", [71, 67, 62, 65, 59, 58])]),
 ch=[("Nền tảng", "thị trường trái phiếu Mỹ lớn, thanh khoản, pháp quyền, vốn tự do"), ("Hiệu ứng mạng", "càng nhiều người dùng càng tiện → càng nhiều người dùng"),
     ("Vũ khí", "kiểm soát hệ thống thanh toán USD → trừng phạt Iran, Nga"), ("Phản ứng", "đối thủ mua vàng, dùng nội tệ, xây hệ thống riêng"),
     ("Rủi ro thật", "sai lầm chính sách của chính nước Mỹ (nợ, áp lực lên Fed)")]),

"Nga bị đóng băng 300 tỷ USD": dict(
 bar=[dict(t="Dự trữ ngoại hối của Nga đầu 2022 (tỷ USD)", d=[("Tổng dự trữ", 630, "#1d6fb8"), ("Bị phương Tây đóng băng", 300, "#c8102e")]),
      dict(t="Ngân hàng trung ương thế giới mua vàng (tấn/năm)", d=[("2021", 450, "#e0a100"), ("2022", 1080, "#c8102e"), ("2023", 1037, "#c8102e"), ("2024", 1045, "#c8102e")], note="số làm tròn, theo Hội đồng Vàng Thế giới")],
 tl=[("2014", "Crimea – trừng phạt lần 1; Nga xây 'pháo đài tài chính'"), ("24/2/2022", "!Nga tấn công Ukraine"), ("26–28/2/2022", "!Đóng băng ~300 tỷ USD dự trữ, cắt một số ngân hàng khỏi SWIFT"),
     ("3/2022", "Nga tăng lãi suất lên 20%, kiểm soát vốn"), ("12/2022", "G7 áp trần giá dầu Nga 60 USD/thùng"), ("2024", "Dùng lợi nhuận từ tài sản bị đóng băng hỗ trợ Ukraine")],
 wl=(["Vàng, các nước bán vàng", "Trung Quốc, Ấn Độ (mua dầu Nga giá rẻ)", "Hệ thống thanh toán thay thế"], ["Ngân hàng trung ương Nga", "Doanh nghiệp làm ăn với Nga (rủi ro trừng phạt thứ cấp)", "Niềm tin tuyệt đối vào dự trữ ở phương Tây"])),

"Từ Bretton Woods (1944)": dict(
 tl=[("7/1944", "Bretton Woods: tiền neo USD, USD neo vàng 35 USD/ounce"), ("1960s", "Mỹ chi lớn cho chiến tranh, USD ở nước ngoài vượt vàng Mỹ có"),
     ("1965", "Pháp (de Gaulle) đổi USD lấy vàng"), ("15/8/1971", "!Nixon 'đóng cửa sổ vàng', thuế nhập khẩu 10%"),
     ("12/1971", "Thoả thuận Smithsonian phá giá USD"), ("1973", "!Các đồng tiền lớn thả nổi"), ("1/1980", "Giá vàng ~850 USD/ounce")],
 bar=dict(t="Giá vàng (USD/ounce)", d=[("1944–1971 (cố định)", 35, "#1d6fb8"), ("Đỉnh 1/1980", 850, "#e0a100"), ("Trung bình 2024", 2400, "#c8102e")], log=True),
 ch=[("Nghịch lý Triffin", "thế giới cần USD → Mỹ phải thâm hụt → niềm tin vào vàng giảm"), ("Ngòi nổ", "chiến tranh, lạm phát, các nước đổi USD lấy vàng"),
     ("Quyết định", "Nixon bỏ vàng"), ("Kết quả", "lạm phát 1970s nhưng USD vẫn làm vua"), ("Bản chất", "thứ giữ ngôi là thị trường tài chính Mỹ, không phải vàng")]),

"Đọc để hiểu một góc nhìn phổ biến": dict(
 tl=[("1815", "Trận Waterloo – nơi sinh ra 'huyền thoại Rothschild'"), ("1846", "Truyền đơn bài Do Thái ở Pháp tạo ra câu chuyện đó"),
     ("1910", "Họp kín ở đảo Jekyll soạn dự thảo Fed"), ("1913", "Quốc hội Mỹ lập Fed"), ("1985", "Hiệp định Plaza"), ("1997", "Khủng hoảng châu Á"), ("2007", "Sách xuất bản, bán rất chạy ở châu Á")],
 ch=[("Sự thật", "tiền tệ là quyền lực; cường quốc gây áp lực tỷ giá (Plaza 1985)"), ("Thổi phồng", "mỗi khủng hoảng đều do 'thế lực' sắp đặt"),
     ("Không có bằng chứng", "vài gia tộc điều khiển thế giới; Fed là công ty tư nhân kiếm lời"), ("Tác hại", "củng cố định kiến sắc tộc, bỏ qua nguyên nhân thật"),
     ("Cách đọc", "đối chiếu từng sự kiện với sách sử chuẩn, nguồn gốc")]),

"Hiệp định Plaza 1985": dict(
 so=[dict(t="Yên Nhật đổi 1 USD (trung bình năm)", u="yên/USD", x=["1984", "1985", "1986", "1987", "1988"], s=[("Yên/USD", [251, 238, 168, 145, 128])], note="yên tăng giá gần gấp đôi"),
     dict(t="Chỉ số Nikkei (cuối năm) – 34 năm để vượt đỉnh", u="điểm", x=["1985", "1987", "1989", "1990", "1992", "2003", "2008", "2012", "2020", "2024"],
          s=[("Nikkei 225", [13113, 21564, 38916, 23849, 16925, 10677, 8860, 10395, 27444, 39895])])],
 tl=[("22/9/1985", "!5 nước ký Plaza: làm USD yếu đi"), ("1987", "Ngân hàng Nhật hạ lãi suất còn 2,5%"), ("29/12/1989", "!Nikkei đỉnh 38.915"),
     ("1989–1990", "Ngân hàng Nhật tăng lãi suất mạnh"), ("1990s", "!Bong bóng vỡ, ngân hàng giấu nợ xấu – 'thập kỷ mất mát'"), ("2024", "Nikkei vượt đỉnh 1989")],
 ch=["Thâm hụt thương mại Mỹ, áp lực bảo hộ", "Plaza: yên tăng giá mạnh", "Nhật bơm tiền rẻ để đỡ kinh tế → bong bóng cổ phiếu, đất",
     "Vỡ 1990, trì trệ 20 năm; doanh nghiệp Nhật đưa nhà máy sang Đông Nam Á", "Sốc từ bên ngoài là mồi lửa; phản ứng chính sách bên trong mới quyết định"]),

"Kiểm chứng tuyên bố 'Fed là công ty tư nhân'": dict(
 tl=[("1907", "Khủng hoảng ngân hàng, J.P. Morgan đích thân cứu"), ("1910", "Họp kín ở đảo Jekyll (chi tiết có thật)"), ("1913", "!Quốc hội thông qua Đạo luật Dự trữ Liên bang"),
     ("Hằng năm", "Fed nộp phần lớn lợi nhuận về Bộ Tài chính (có năm >100 tỷ USD)"), ("Từ cuối 2022", "Fed bị lỗ hoạt động vì lãi suất cao")],
 ch=[("Tuyên bố", "Fed là công ty tư nhân in tiền cho chính phủ vay lấy lãi"), ("Chi tiết thật", "ngân hàng thành viên nắm 'cổ phần' bắt buộc của Fed khu vực"),
     ("Thực tế", "cổ phần không bán được, không cho quyền kiểm soát; lãnh đạo do Tổng thống bổ nhiệm, Thượng viện phê chuẩn"),
     ("Bằng chứng", "lợi nhuận nộp ngân sách; Fed còn có lúc lỗ"), ("Kỹ năng", "kiểm tra kết luận, không chỉ kiểm tra từng chi tiết")]),

"Tài chính là hệ tuần hoàn": dict(
 tl=[("thế kỷ 15", "Nhà Medici ở Florence – ngân hàng xuyên châu Âu"), ("1602", "Công ty Đông Ấn Hà Lan – công ty cổ phần đầu tiên"),
     ("1694", "Ngân hàng Anh ra đời – Anh vay rẻ, thắng nhiều cuộc chiến"), ("1720", "!Bong bóng Mississippi, South Sea"),
     ("1998", "!LTCM sụp"), ("2007", "'Chimerica'"), ("2008", "!Khủng hoảng toàn cầu")],
 ch=[("Phát minh", "tín dụng, trái phiếu, cổ phiếu, bảo hiểm"), ("Hưng phấn", "ai cũng muốn dùng, tín dụng dễ"), ("Đổ vỡ", "bong bóng vỡ, người cuối cùng chịu lỗ"),
     ("Siết luật", "quy định mới ra đời"), ("Trưởng thành", "công cụ trở nên an toàn hơn – cho tới phát minh tiếp theo")]),

"'Chimerica'": dict(
 so=dict(t="Dự trữ ngoại hối của Trung Quốc (nghìn tỷ USD)", u="nghìn tỷ USD", x=["2001", "2004", "2006", "2008", "2011", "2014", "2016", "2024"],
         s=[("Dự trữ", [0.2, 0.6, 1.07, 1.95, 3.18, 3.84, 3.01, 3.2])], note="số làm tròn"),
 tl=[("1997", "Khủng hoảng châu Á → châu Á quyết tích trữ ngoại hối"), ("2001", "!Trung Quốc vào WTO"), ("2004–2005", "Fed tăng lãi suất mà lãi suất dài hạn không tăng – 'điều bí ẩn'"),
     ("2007", "Ferguson & Schularick đặt tên 'Chimerica'"), ("2008", "!Khủng hoảng; Trung Quốc kích thích ~4.000 tỷ NDT"), ("2018", "!Chiến tranh thương mại Mỹ – Trung"), ("2022", "Mỹ chặn chip – cộng sinh thành cạnh tranh")],
 ch=["Trung Quốc tiết kiệm, xuất khẩu; Mỹ tiêu dùng, vay", "Thặng dư Trung Quốc mua trái phiếu Mỹ", "Lãi suất Mỹ thấp → tiền rẻ chảy vào nhà đất",
     "Bong bóng nhà đất Mỹ vỡ 2008; công nhân Mỹ mất việc → bảo hộ", "Mất cân bằng lớn không kéo dài mãi"],
 wl=(["Người tiêu dùng Mỹ (hàng rẻ)", "Công nhân Trung Quốc", "Việt Nam khi chuỗi cung ứng dịch chuyển"], ["Công nhân chế tạo Mỹ", "Người mua nhà Mỹ ở đỉnh bong bóng", "Người gửi tiết kiệm Trung Quốc (lãi thấp)"])),

"LTCM 1998": dict(
 bar=dict(t="Đầu 1998: vốn nhỏ, vị thế khổng lồ (tỷ USD)", log=True,
          d=[("Vốn tự có", 4.7, "#0f766e"), ("Vị thế trên bảng cân đối", 125, "#e0a100"), ("Phái sinh (giá trị danh nghĩa)", 1000, "#c8102e")],
          note="đòn bẩy khoảng 25 lần trên bảng cân đối"),
 tl=[("1994", "LTCM thành lập"), ("1995–1996", "Lãi ~40%/năm"), ("10/1997", "Merton và Scholes nhận Nobel"), ("17/8/1998", "!Nga vỡ nợ, phá giá rúp"),
     ("8–9/1998", "!LTCM mất ~4,6 tỷ USD trong vài tháng"), ("23/9/1998", "Fed New York tổ chức 14 ngân hàng góp ~3,6 tỷ USD"), ("2000", "Thanh lý xong")],
 ch=["Đòn bẩy cực cao + mô hình dựa trên quá khứ", "Nga vỡ nợ", "Mọi chênh lệch giãn ra cùng lúc, thanh khoản biến mất",
     "Mất gần hết vốn; Fed phải đứng ra tổ chức cứu", "Thị trường có thể phi lý lâu hơn khả năng trụ của bạn"]),
}
