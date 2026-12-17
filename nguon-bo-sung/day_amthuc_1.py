# -*- coding: utf-8 -*-
# Làm dày mục Nấu ăn (amthuc) – phần 1. Khoá = tên mẹo giữ nguyên (để không mất mục đã lưu).
B = "Bếp cơ bản & kỹ thuật · "
G = "Gia vị, nước chấm, nước sốt · "
C = "Cơm, cháo, xôi, bún, phở · "

D = {
B + "Bố trí bếp gọn: vùng chuẩn bị – nấu – rửa": dict(
 c="Bếp gọn không cần rộng, cần đúng luồng: lấy đồ ở tủ lạnh → rửa ở bồn → sơ chế ở mặt bàn → nấu ở bếp → bày ra đĩa. Đồ dùng đặt ngay tại vùng nó được dùng thì nấu nhanh hơn, ít đi lại, ít bừa và an toàn hơn.",
 ad=["Vùng rửa (cạnh bồn): rổ, chậu, bàn chải, nước rửa rau.", "Vùng chuẩn bị (giữa bồn và bếp, rộng ít nhất 60 cm): dao, thớt, bát nhỏ, gia vị khô.", "Vùng nấu (cạnh bếp): dầu, nước mắm, muối, đường, muôi, xẻng, khăn lau – với tay là tới.", "Đồ ít dùng (nồi to, khuôn bánh) cất lên cao hoặc tủ dưới sâu.", "Dọn trong lúc chờ: nồi đang sôi thì rửa luôn dao thớt, lau mặt bàn.", "Để riêng dao thớt đồ sống và đồ chín."],
 vs="Khoảng cách giữa tủ lạnh – bồn rửa – bếp càng ngắn và hợp lý (tam giác bếp) thì càng ít bước chân, ít va chạm, ít rơi vãi.",
 sl="để gia vị trên kệ cao xa bếp; mặt bàn chất đầy đồ không dùng; dùng chung thớt sống và chín."),
B + "Gia vị nên có sẵn trong bếp Việt": dict(
 c="Có sẵn khoảng 15 thứ gia vị cơ bản là nấu được gần hết món Việt hằng ngày. Chọn ít mà ngon (nước mắm ngon, tiêu mới xay) quan trọng hơn mua nhiều loại.",
 ad=["Nền tảng: nước mắm ngon (độ đạm cao, không phụ gia), muối, đường, tiêu hạt (xay khi dùng).", "Tươi: hành tím, tỏi, gừng, sả, ớt, chanh – mua đủ dùng 1 tuần.", "Lọ chai: dầu hào, xì dầu, giấm gạo, dầu mè, tương ớt.", "Khô: hoa hồi, quế, thảo quả, hạt mùi (phở, bò kho), lá nguyệt quế.", "Đặc sản: me chua, mắm tôm, mắm ruốc, nước cốt dừa hộp, bột cà ri.", "Ghi ngày mở nắp; đồ đã mở như dầu hào, tương cất tủ lạnh."],
 vs="Mỗi gia vị đóng một vai: mặn (nước mắm), ngọt (đường), chua (chanh, giấm, me), thơm (hành, tỏi, sả), cay (ớt, tiêu). Đủ bộ thì tự cân được vị mà không phụ thuộc gói gia vị pha sẵn.",
 sl="mua nhiều loại hạt nêm, gói gia vị pha sẵn rồi mặn quá; để tiêu xay sẵn lâu mất mùi; gia vị mở nắp để cạnh bếp nóng."),
B + "Thứ tự nêm nấu: đường – muối – nước mắm – bột ngọt": dict(
 c="Nêm theo thứ tự giúp vị cân và giữ được mùi thơm: đường trước (cần thời gian tan, thấm), rồi muối/hạt nêm, nước mắm gần cuối (đun lâu mất mùi thơm, dễ hắc), bột ngọt (nếu dùng) sau cùng khi đã hạ lửa.",
 ad=["Đường và muối cho sớm để tan, thấm vào nguyên liệu.", "Nếm, rồi mới cho nước mắm vào khi món gần xong (canh: 1–2 phút cuối; kho: lúc bắt đầu kho vẫn cho một ít để thấm, thêm chút cuối để thơm).", "Bột ngọt dùng lượng nhỏ, cho khi đã tắt bếp hoặc lửa nhỏ.", "Món kho, rim sẽ cô cạn: nêm nhạt hơn ý muốn.", "Cuối cùng nếm lại; thiếu chua thì thêm chanh, giấm – thường hay hơn thêm muối."],
 vs="Mỗi gia vị có nhiệt độ và thời gian 'đẹp' của nó: hương thơm của nước mắm dễ bay hơi khi sôi lâu, còn đường, muối cần thời gian mới thấm vào thịt cá.",
 sl="đổ nước mắm từ đầu rồi đun lâu khiến canh hắc mùi; nêm một lần cho đủ mà không nếm lại."),
B + "Cứu món quá cay, quá ngọt, quá chua, quá nhạt": dict(
 c="Nêm lỡ tay hầu như luôn cứu được, vì các vị cân nhau: béo và ngọt làm dịu cay; chua và mặn kéo lại ngọt; ngọt làm dịu chua; muối và chua đánh thức vị nhạt. Mỗi lần chỉnh thêm một ít rồi nếm.",
 ad=["Quá cay: thêm chất béo (nước cốt dừa, sữa, bơ đậu phộng), chút đường, hoặc tăng phần nguyên liệu, ăn kèm cơm, dưa leo.", "Quá ngọt: thêm một nhúm muối, vài giọt chanh hoặc giấm.", "Quá chua: thêm chút đường; canh chua quá thì thêm nước dùng; một nhúm nhỏ baking soda trung hoà bớt axit (cho ít, nếm lại).", "Quá nhạt: thêm muối/nước mắm từng chút, kèm vài giọt chanh để vị 'bật' lên.", "Quá mặn: pha loãng bằng nước dùng không muối hoặc thêm nguyên liệu (xem mẹo riêng)."],
 vs="Lưỡi cảm nhận các vị cùng lúc và chúng át nhau, nên thêm vị đối nghịch sẽ cân lại cảm nhận mà không phải bỏ món.",
 sl="cho một lượng lớn để sửa rồi lệch sang phía ngược lại; sửa cay bằng nước lọc (chất cay tan trong béo, không tan trong nước)."),
B + "Nấu canh không bị mặn: cứu món quá mặn": dict(
 c="Cách duy nhất thật sự giảm mặn là pha loãng: thêm nước dùng không muối, thêm rau, đậu phụ, nguyên liệu. Mẹo thả khoai tây chỉ hút được chút ít. Muốn không bị mặn từ đầu, nêm nhạt và nêm cuối khi canh đã cạn bớt.",
 ad=["Múc bớt nước canh mặn ra, thêm nước dùng hoặc nước sôi không muối.", "Thêm nguyên liệu không nêm: rau, đậu phụ, bí, mướp.", "Một chút đường và vài giọt chanh giúp vị mặn bớt gắt.", "Món kho mặn: thêm nước, củ cải, trứng luộc, đậu phụ để chia bớt vị mặn.", "Lần sau: nêm 70% lượng muối, nếm ở cuối rồi mới thêm."],
 vs="Độ mặn là nồng độ muối; chỉ tăng lượng nước, lượng nguyên liệu mới giảm được nồng độ. Vị chua ngọt chỉ làm cảm nhận mặn dịu đi.",
 sl="tin mẹo khoai tây rồi vẫn mặn; nêm đủ muối từ lúc nước còn nhiều rồi để canh cạn."),
B + "Mài dao bếp đúng cách": dict(
 c="Dao sắc cắt nhẹ, an toàn hơn dao cùn. Mài bằng đá mài 1–2 tháng/lần với góc 15–20 độ, giữ góc đều, mài cả hai mặt; giữa các lần mài dùng thanh liếc để nắn lại lưỡi.",
 ad=["Ngâm đá mài nước 10–15 phút (loại đá nước) đến khi hết sủi bọt; đặt trên khăn ẩm cho khỏi trượt.", "Mặt thô (khoảng #400–1000) trước nếu dao rất cùn, mặt mịn (#3000–6000) sau.", "Giữ góc 15–20 độ (khoảng hai đồng xu kê dưới sống dao), đẩy lưỡi dao trên đá từ gót đến mũi, 10–15 lần mỗi mặt.", "Sờ thấy ba-via (gờ mỏng) dọc lưỡi thì chuyển mặt; kết thúc ở đá mịn với lực nhẹ.", "Rửa sạch, lau khô; thử cắt tờ giấy – lưỡi đi êm là đạt.", "Mỗi tuần liếc nhẹ vài lần trên thanh liếc."],
 vs="Góc mài đều tạo lưỡi thẳng và mỏng; dao sắc cần ít lực nên ít trượt, ít đứt tay hơn dao cùn.",
 sl="mài nghiêng lung tung mỗi lần một góc; dùng đá khô; rửa dao tốt trong máy rửa bát hoặc ngâm bồn."),
B + "Dầu chiên: nhận biết nhiệt độ và khi nào phải bỏ": dict(
 c="Dầu đủ nóng (khoảng 170–180°C) thì đồ chiên giòn, ít ngấm dầu; dầu nguội làm đồ ăn ngậm dầu, dầu quá nóng cháy ngoài sống trong. Dầu đã chiên nhiều lần sinh chất có hại – thấy dấu hiệu là bỏ.",
 ad=["Thử bằng đũa gỗ: bọt nhỏ sủi đều quanh đũa là khoảng 170–180°C; bọt to, mạnh là quá nóng.", "Thử bằng mẩu bánh mì: vàng trong khoảng 60 giây là vừa.", "Có nhiệt kế thì tốt nhất: chiên ngập dầu thường 160–190°C tuỳ món.", "Chiên từng mẻ nhỏ để nhiệt không tụt.", "Bỏ dầu khi: sẫm màu, đặc sánh, bốc khói ở nhiệt thấp, có mùi hôi, nhiều bọt không tan.", "Dầu dùng lại (nếu dùng): lọc cặn, đậy kín, tối đa 1–2 lần cho món cùng loại."],
 vs="Ở nhiệt đủ cao, nước trong bề mặt hoá hơi tạo lớp vỏ ngăn dầu thấm vào; dầu đun lại nhiều lần bị oxy hoá, tạo hợp chất có hại cho sức khoẻ.",
 sl="cho đồ chiên vào khi dầu chưa nóng; đổ đầy chảo một lúc; dùng lại dầu đen nhiều lần."),
B + "Nồi áp suất: hầm nhanh mà vẫn ngon": dict(
 c="Nồi áp suất làm nước sôi ở khoảng 115–120°C nên rút thời gian hầm còn khoảng 1/3: xương ống 40–45 phút thay cho 4–5 giờ, bò kho 25–30 phút, chân giò, đậu 20–25 phút. Dùng đúng cách thì vừa nhanh vừa an toàn.",
 ad=["Chần xương, thịt trước để nước dùng trong.", "Lượng nước không quá 2/3 nồi (đồ nở như đậu, cháo không quá 1/2).", "Tính giờ từ lúc van bắt đầu xì đều; hạ lửa giữ áp.", "Hết giờ, để xả van tự nhiên khoảng 10 phút rồi mới mở; không cạy nắp khi còn áp.", "Kiểm tra gioăng cao su, van thoát hơi trước mỗi lần dùng; vệ sinh sau khi nấu.", "Món cần nêm nếm, cô sánh: mở nắp đun thêm vài phút sau khi xả áp."],
 vs="Áp suất cao nâng nhiệt độ sôi, collagen trong gân, sụn chuyển thành gelatin nhanh hơn nhiều nên thịt mềm trong thời gian ngắn.",
 sl="đổ nước quá đầy; mở nắp khi còn áp; quên chần xương rồi nước dùng đục."),
B + "Nấu cho người bận: 15 phút một mâm cơm": dict(
 c="Mâm cơm 3 món trong 15 phút nhờ làm song song: nồi cơm chạy trước, một nồi nước sôi vừa luộc rau vừa nấu canh, một chảo áp chảo đạm đã ướp sẵn, pha nước chấm trong lúc chờ.",
 ad=["Phút 0: bật nồi cơm (hoặc dùng cơm nấu sẵn hâm lại), đun nồi nước sôi.", "Phút 2: chảo nóng, áp chảo cá/thịt đã ướp từ tối hôm trước.", "Phút 5: nước sôi luộc rau 1–2 phút, vớt ra; dùng chính nước đó nấu canh trứng cà chua hoặc canh rau.", "Phút 10: lật đạm, pha nước chấm, thái dưa leo.", "Phút 13–15: nêm canh, bày ra mâm.", "Cuối tuần chuẩn bị sẵn: thịt ướp chia hộp, rau rửa sẵn, nước dùng cấp đông."],
 vs="Mỗi món có thời gian chờ (nước sôi, đạm chín); sắp xếp để các khoảng chờ chồng lên nhau là cách rút ngắn thời gian mà không cần nấu vội.",
 sl="nấu xong từng món mới bắt đầu món sau; ngày bận mới bắt đầu ướp thịt."),
B + "Rán cá không bắn dầu, không vỡ: lau khô và đủ nóng": dict(
 ad=["Lau cá thật khô bằng giấy, có thể xoa ít muối để 10 phút rồi lau lại.", "Có thể lăn một lớp mỏng bột năng hoặc bột mì, rũ bớt bột thừa.", "Đun dầu đến khi thả đũa vào có bọt nhỏ quanh đũa (khoảng 170°C); dầu ngập khoảng 1/3 thân cá.", "Thả cá nhẹ nhàng, hướng ra xa người; để yên 3–4 phút đến khi mặt dưới vàng tự tách khỏi chảo mới lật.", "Lật một lần bằng hai xẻng; dùng nắp chống bắn dầu dạng lưới.", "Vớt ra giá lưới cho ráo, không để chồng lên nhau."],
 sl="cá còn ướt hoặc vừa rã đông; lật khi cá còn dính chảo; dầu chưa nóng đã thả cá."),
B + "Chiên giòn lâu: chiên hai lần": dict(
 ad=["Lần 1: dầu khoảng 160°C, chiên đến khi chín bên trong (chưa cần vàng).", "Vớt ra giá lưới, để ráo và nghỉ 5–10 phút (có thể làm trước vài giờ).", "Lần 2: dầu khoảng 180–190°C, chiên 1–2 phút đến vàng giòn.", "Để trên giá lưới, không đặt trên giấy thấm rồi chồng lên nhau (hơi nước làm ỉu).", "Rắc muối, gia vị ngay khi vừa vớt ra."],
 sl="chiên một lần lửa to cho nhanh (ngoài cháy, trong sống); đậy kín đồ chiên khi còn nóng."),
B + "Muối thịt khô ráo trước khi nướng, áp chảo": dict(
 ad=["Rắc khoảng 1% muối (10 g/kg) đều thịt bò, thịt lợn ít nhất 40 phút trước khi nấu, tốt nhất qua đêm trong ngăn mát.", "Nếu không kịp: rắc muối ngay trước khi cho vào chảo – tránh khoảng 5–30 phút.", "Lau khô mặt thịt bằng giấy trước khi nấu.", "Chảo gang hoặc chảo dày đun nóng già, thêm ít dầu.", "Không lật liên tục, không xếp chật chảo; nghỉ thịt vài phút trước khi cắt."],
 sl="ướp muối 15–20 phút đúng lúc thịt đang ra nước; cho thịt ướt vào chảo chưa đủ nóng."),
B + "Luộc thịt ngon: chần qua rồi luộc lửa nhỏ": dict(
 ad=["Chần thịt trong nước sôi 2–3 phút, đổ nước, rửa sạch bọt bẩn.", "Đun nước mới với chút muối, hành khô nướng, vài lát gừng.", "Cho thịt vào khi nước sôi, giữ lửa nhỏ sôi lăn tăn khoảng 20–30 phút tuỳ độ dày miếng.", "Thử bằng que xiên: không chảy nước hồng là chín.", "Tắt bếp ngâm thêm 5–10 phút, vớt ra ngâm nước đá cho bì giòn, thịt săn.", "Thái mỏng ngang thớ; giữ nước luộc nấu canh."],
 sl="luộc sôi sùng sục làm thịt co, khô, dai; vớt ra thái ngay khi còn nóng (thịt vụn)."),
B + "Làm thịt luộc trắng, mềm, không thâm": dict(
 ad=["Rửa thịt bằng nước muối loãng, chần nhanh 2 phút, đổ nước.", "Đun nước mới sôi, thêm hành khô, chút muối; thả thịt vào.", "Hạ lửa liu riu 15–20 phút (miếng 500 g), không đậy kín nắp.", "Tắt bếp, ngâm thêm 10 phút trong nồi.", "Vớt ra ngâm nước đá 5 phút rồi mới thái."],
 sl="đậy kín nắp luộc lửa to; để thịt nguội ngoài không khí lâu làm mặt thịt thâm."),
B + "Chần rau xanh giữ màu, giữ giòn": dict(
 c="Rau chần xanh mướt, giòn ngọt nhờ ba điều: nước thật nhiều và sôi mạnh, thời gian ngắn, rồi ngâm nước đá ngay để dừng chín.",
 ad=["Nước nhiều (gấp khoảng 5 lần lượng rau), sôi mạnh, thêm 1 thìa muối.", "Cho rau vào từng mẻ nhỏ, không đậy nắp.", "Rau ăn lá 30–60 giây; bông cải, đậu que 1,5–2 phút.", "Vớt ngay vào bát nước đá 1–2 phút.", "Để thật ráo rồi mới trộn, xào hoặc chấm."],
 sl="đậy nắp khi luộc (axit bay hơi đọng lại làm rau ngả vàng); luộc quá lâu; để rau nguội tự nhiên trong rổ (tiếp tục chín, mềm nhũn)."),
B + "Rau xào xanh giòn": dict(
 ad=["Rửa sạch, để thật ráo (quay rau hoặc thấm khăn).", "Rau cứng (súp lơ, cải làn, đậu que): chần nhanh qua nước sôi có chút muối, vớt ngâm nước lạnh.", "Chảo nóng già, dầu nóng, phi tỏi vừa vàng.", "Xào lượng nhỏ (chảo nhà chỉ nên 300–400 g một mẻ), đảo nhanh 1–2 phút lửa lớn.", "Nêm cuối, tắt bếp ngay, bày ra đĩa không để trong chảo."],
 sl="cho cả rổ rau ướt vào một lúc (rau bị hầm, ra nước); nêm muối từ đầu; để rau trong chảo nóng sau khi tắt bếp."),
B + "Rau muống xào tỏi xanh giòn": dict(
 ad=["Nhặt rau, bỏ lá già, rửa sạch, để ráo.", "Chần 30 giây trong nước sôi có chút muối, vớt ra ngâm nước lạnh, vắt ráo.", "Phi tỏi đập dập đến khi thơm, vàng nhạt.", "Cho rau vào đảo nhanh lửa lớn khoảng 1 phút.", "Nêm nước mắm/hạt nêm, tắt bếp ngay, rắc thêm tỏi phi."],
 sl="xào rau sống lâu trên lửa nhỏ làm rau thâm, dai; quên vắt ráo sau khi chần (rau ra nhiều nước)."),
B + "Luộc trứng dễ bóc vỏ": dict(
 ad=["Dùng trứng để vài ngày (trứng quá tươi khó bóc hơn).", "Đun sôi nước trước, thả trứng nhẹ nhàng bằng thìa.", "Lòng đào 6–7 phút, chín vừa 8–10 phút, chín kỹ 11–12 phút.", "Vớt ngay vào bát nước đá 5 phút.", "Gõ nhẹ quanh trứng, bóc từ đầu to (có buồng khí) dưới vòi nước."],
 sl="thả trứng vào nước lạnh rồi đun (màng dính vào lòng trắng); luộc quá lâu làm lòng đỏ có viền xanh."),
B + "Rửa gạo: vo nhẹ 2–3 lần": dict(
 c="Vo gạo nhẹ tay 2–3 lần là đủ để bỏ bụi, trấu, cám bẩn. Vo quá kỹ, chà xát mạnh làm mất phần vitamin nhóm B nằm ở lớp ngoài hạt gạo.",
 ad=["Cho gạo vào nồi, đổ nước ngập, khuấy nhẹ bằng tay rồi đổ ngay nước đầu (nước đầu bẩn nhất, gạo hút nhanh).", "Vo nhẹ thêm 1–2 lần, đến khi nước chỉ còn hơi đục.", "Không chà xát mạnh, không vo đến khi nước trong hẳn.", "Gạo có sạn, mọt: nhặt trước khi vo, hoặc thay gạo.", "Gạo đã được ghi 'không cần vo' thì chỉ cần tráng nhanh."],
 vs="Lớp ngoài của hạt gạo chứa phần lớn vitamin B1 và khoáng chất; vo nhẹ vừa sạch vừa giữ được dinh dưỡng.",
 sl="vo nhiều lần, chà mạnh cho 'thật trắng'; ngâm gạo lâu trong nước vo đầu tiên."),
B + "Ngâm đỗ, ngũ cốc trước khi nấu": dict(
 c="Ngâm đỗ (đậu đen, đậu đỏ, đậu xanh nguyên vỏ) và gạo lứt 6–12 giờ giúp hạt hút nước đều, nhanh chín hơn, mềm hơn, dễ tiêu và bớt đầy hơi.",
 ad=["Nhặt sạn, rửa sạch hạt.", "Ngâm ngập nước gấp 3 lần thể tích hạt (hạt nở to): đậu to 8–12 giờ, đậu xanh, gạo lứt 4–8 giờ.", "Trời nóng ngâm trong tủ lạnh hoặc thay nước giữa chừng để khỏi chua.", "Đổ nước ngâm, rửa lại, nấu với nước mới.", "Vội: đun sôi đậu 2 phút, tắt bếp ngâm nóng 1 giờ thay cho ngâm qua đêm."],
 vs="Hạt hút nước trước nên nhiệt vào lõi nhanh hơn; một phần đường khó tiêu (gây đầy hơi) tan vào nước ngâm và bị đổ đi.",
 sl="nấu đậu khô không ngâm (lâu chín, sượng); để nước ngâm qua đêm nơi nóng bị chua."),
G + "Pha nước mắm chấm gỏi cuốn, chả giò": dict(
 c="Nước chấm cho gỏi cuốn, chả giò pha loãng và chua ngọt hơn nước chấm thường, kèm đồ chua cà rốt – đu đủ để cân vị béo của đồ chiên.",
 ad=["Hoà 3 thìa đường với 6 thìa nước ấm cho tan.", "Thêm 2 thìa nước mắm ngon, 2 thìa nước cốt chanh hoặc giấm (tỷ lệ gợi ý 1 mắm : 1 chanh : 1,5 đường : 3 nước).", "Nếm, chỉnh theo khẩu vị: đúng là chua – ngọt – mặn đều nhau, không vị nào át.", "Thêm tỏi, ớt băm (cho sau cùng để nổi trên mặt).", "Thêm đồ chua cà rốt, đu đủ thái sợi khi ăn."],
 vs="Đồ chiên, đồ cuốn béo và nhiều rau nên cần nước chấm nhẹ, có vị chua để 'cắt' béo và làm tươi miệng.",
 sl="cho tỏi ớt khi đường chưa tan (tỏi ớt chìm); pha đậm như nước mắm chấm thịt luộc."),
G + "Làm nước mắm gừng chấm vịt, gà": dict(
 c="Nước mắm gừng hợp thịt vịt, gà luộc: gừng nhiều để át mùi và làm ấm, đường cho dịu, chanh cho tươi.",
 ad=["Giã nhuyễn 1 củ gừng khoảng 30 g (gọt vỏ), 2 tép tỏi, 1–2 quả ớt.", "Thêm 1,5 thìa đường, giã tiếp cho gừng ra nước.", "Cho 3 thìa nước mắm, 1 thìa nước cốt chanh, 1–2 thìa nước lọc.", "Khuấy đều, để 10 phút cho gừng ngấm.", "Nếm, chỉnh cay – mặn – ngọt tuỳ khẩu vị."],
 vs="Gừng cay ấm, có tinh dầu khử mùi đặc trưng của vịt; giã với đường giúp tinh dầu gừng thoát ra tốt hơn băm.",
 sl="dùng gừng băm thô (không ra vị); cho ít gừng nên vẫn tanh."),
G + "Làm nước chấm hải sản": dict(
 ad=["Xay hoặc giã nhuyễn 5–6 quả ớt xanh, 3–4 lá chanh non (bỏ gân).", "Thêm 1 thìa muối, 2 thìa đường, 1–2 thìa sữa đặc.", "Vắt 3–4 thìa nước cốt chanh, xay hoặc khuấy đến mịn.", "Nếm: chua – cay – mặn – ngọt cân bằng, hơi sánh.", "Để ngăn mát, dùng trong ngày."],
 vs="Vị chua cay mặn ngọt cân bằng làm nổi vị ngọt tự nhiên của tôm, mực, ốc; sữa đặc giúp sánh và dịu cay.",
 sl="để qua ngày làm mất màu xanh, đắng lá chanh; xay cả gân lá chanh (đắng)."),
G + "Pha nước chấm bánh cuốn, bún chả loãng": dict(
 ad=["Hoà 1 phần đường với 5 phần nước ấm (ví dụ 2 thìa đường, 10 thìa nước).", "Thêm 1 phần nước mắm ngon, 1 phần giấm (khoảng 1:1:1:5).", "Đun ấm hoặc để nguội tuỳ món (bún chả Hà Nội thường dùng ấm).", "Nếm, chỉnh chua ngọt; thêm tỏi, ớt băm, vài lát đu đủ xanh, cà rốt.", "Vắt chút chanh khi ăn cho thơm."],
 vs="Bún, bánh cuốn chấm ngập nên nước chấm cần loãng, nhẹ; đậm quá sẽ át vị thịt nướng, chả.",
 sl="dùng nước mắm kém chất lượng (hắc, gắt); pha đặc như nước chấm cơm."),
G + "Làm nước mắm tỏi ớt để dành": dict(
 ad=["Tỏi bóc vỏ, ớt rửa sạch, phơi hoặc lau thật khô (ẩm là dễ mốc).", "Tỏi đập dập hoặc thái lát, ớt cắt khúc, cho vào hũ thuỷ tinh sạch, khô.", "Đổ ngập nước mắm ngon, thêm 1–2 thìa đường cho 500 ml (tuỳ khẩu vị).", "Đậy kín, để 2–3 ngày cho tỏi ớt ngấm.", "Bảo quản ngăn mát, dùng trong 1–2 tháng; múc bằng thìa khô."],
 vs="Nước mắm mặn có tác dụng bảo quản, tỏi ớt khô ngâm vào sẽ ngấm vị và giữ được lâu.",
 sl="dùng hũ, tỏi ớt còn ướt (mốc, có váng); dùng thìa ướt múc."),
G + "Mỡ hành rưới bún, cơm tấm, bánh hỏi": dict(
 ad=["Thái nhỏ 1 bó hành lá (100 g), cho vào bát chịu nhiệt, rắc 1 nhúm muối, chút đường.", "Đun 80–100 ml dầu (hoặc mỡ nước) thật nóng (thả cọng hành thấy sủi mạnh).", "Rưới dầu nóng lên hành, đảo đều ngay.", "Để nguội bớt rồi rưới lên bún, cơm tấm, bánh hỏi, cá nướng.", "Dùng trong ngày; để lâu hành thâm, mất mùi."],
 vs="Dầu nóng làm hành chín tới và giải phóng mùi thơm; chút muối giúp hành giữ màu xanh.",
 sl="cho hành vào chảo đảo (hành nát, thâm); dầu chưa đủ nóng (hành hăng sống)."),
G + "Làm sốt cà chua cho món chiên": dict(
 ad=["Cà chua chín đỏ 4–5 quả, bỏ hạt, băm nhỏ (hoặc chần lột vỏ).", "Phi thơm tỏi, hành tím với 2 thìa dầu.", "Cho cà chua, đảo lửa vừa 3–5 phút đến khi cà nhừ, ra màu đỏ dầu.", "Nêm 1 thìa đường, 1 thìa nước mắm, chút muối; thêm vài thìa nước nếu khô.", "Đun lửa nhỏ đến sánh, rưới lên đậu rán, cá rán, trứng."],
 vs="Cà chua chín nấu với dầu tăng vị ngọt và giúp cơ thể hấp thu lycopene tốt hơn.",
 sl="dùng cà chua xanh, chua gắt; đun lửa to làm sốt cháy đáy, đắng."),
C + "Cơm ngon: vo nhẹ, đúng tỉ lệ nước, ủ sau khi chín": dict(
 ad=["Vo nhẹ 2–3 lần, để ráo.", "Tỷ lệ nước khoảng 1 : 1,1–1,3 (gạo mới ít nước hơn gạo cũ; gạo dẻo ít nước hơn gạo khô).", "Có thể ngâm gạo 20–30 phút để hạt mềm đều.", "Nồi nhảy nút, để ủ thêm 10–15 phút rồi mới mở.", "Xới tơi từ dưới lên ngay khi mở nắp để hơi nước thoát."],
 sl="mở nắp ngay khi vừa nhảy nút; không xới khiến cơm dưới nhão, trên khô."),
C + "Nấu cơm gạo lứt mềm": dict(
 ad=["Vo nhẹ, ngâm 4–8 giờ (hoặc qua đêm trong tủ lạnh).", "Tỷ lệ nước khoảng 1 : 1,5–2 (gạo lứt ngâm lâu thì ít nước hơn).", "Dùng chế độ gạo lứt nếu nồi có; không thì nấu 2 lần: nhảy nút, ủ 10 phút, bật lại.", "Ủ 15 phút sau khi chín rồi mới xới.", "Mới ăn: trộn 1/3 gạo lứt với gạo trắng, tăng dần."],
 sl="nấu như gạo trắng không ngâm (hạt cứng, sượng); bỏ ngay vì 'khó ăn' khi chưa quen."),
C + "Rang cơm ngon: cơm nguội, chảo nóng": dict(
 ad=["Dùng cơm nguội để ngăn mát qua đêm, bóp tơi trước khi rang.", "Chảo nóng già, ít dầu; trứng xào riêng hoặc trộn trứng vào cơm trước khi rang (cơm vàng đều).", "Cho cơm vào dàn mỏng, để yên vài giây rồi đảo – lặp lại để hạt hơi se mặt.", "Nêm nước mắm, xì dầu men theo thành chảo (thơm hơn), đảo đều.", "Cho hành lá, tiêu cuối cùng, tắt bếp."],
 sl="dùng cơm mới nấu (dính bết); rang lượng lớn trong chảo nhỏ; nêm đổ thẳng lên cơm làm cơm ướt, loang."),
C + "Làm cơm chiên dương châu": dict(
 ad=["Chuẩn bị: 2 bát cơm nguội, 2 trứng, 100 g tôm, 1 lạp xưởng, 50 g đậu Hà Lan, cà rốt hạt lựu, hành lá.", "Xào trứng chín tới, xắn nhỏ, để riêng; xào tôm, lạp xưởng, rau củ, để riêng.", "Chảo nóng già, dầu, cho cơm đảo lửa lớn đến khi hạt tơi, nóng đều.", "Cho tất cả trở lại chảo, nêm muối, xì dầu, chút tiêu.", "Rắc hành lá, đảo 30 giây rồi tắt bếp."],
 sl="xào chung tất cả một lúc (tôm dai, trứng nát); dùng cơm nóng."),
C + "Nấu cơm niêu": dict(
 ad=["Nồi đất mới: ngâm nước, đun nước vo gạo trong nồi một lần trước khi dùng.", "Ngâm gạo 20 phút, nước xấp hơn nấu nồi cơm điện một chút.", "Lửa vừa đến khi sôi cạn nước bề mặt.", "Hạ lửa nhỏ 15–20 phút, xoay niêu đều để lớp cháy vàng đều.", "Tắt bếp ủ 5 phút; cạy cháy ăn kèm mỡ hành, chà bông."],
 sl="đặt nồi đất nóng lên mặt lạnh, ướt (dễ nứt); để lửa to khi đã cạn nước (cháy đen)."),
C + "Nấu cơm cho người tiểu đường": dict(
 c="Cơm nấu xong để nguội trong tủ lạnh 12–24 giờ rồi hâm lại có nhiều tinh bột kháng hơn, đường huyết tăng chậm hơn so với cơm nóng mới nấu. Kết hợp thêm gạo lứt và ăn rau trước cơm sẽ hiệu quả hơn.",
 ad=["Trộn 1/3–1/2 gạo lứt hoặc gạo ít tinh chế với gạo trắng.", "Nấu, để nguội nhanh rồi cất ngăn mát 12–24 giờ (đậy kín).", "Hâm lại kỹ khi ăn.", "Ăn rau và đạm trước, cơm sau; giữ lượng cơm khoảng 1 bát nhỏ mỗi bữa theo hướng dẫn của bác sĩ.", "Không để cơm ngoài nhiệt độ phòng quá 2 giờ."],
 vs="Khi cơm nguội, một phần tinh bột kết tinh lại thành tinh bột kháng – tiêu hoá chậm như chất xơ – nên làm đường huyết sau ăn tăng ít hơn.",
 sl="để cơm nguội ngoài bếp cả ngày (vi khuẩn Bacillus cereus); nghĩ cơm nguội 'ăn bao nhiêu cũng được'."),
C + "Gạo nấu cháo nhừ nhanh: ngâm hoặc cấp đông": dict(
 ad=["Vo gạo, để thật ráo.", "Cho vào túi, để ngăn đá qua đêm (hoặc ngâm nước 2–3 giờ).", "Có thể rang gạo sơ cho thơm trước khi nấu (cháo thơm, đỡ nồng).", "Nấu với nước gấp 8–10 lần gạo (cháo loãng) hoặc 6 lần (cháo đặc), lửa vừa, khuấy thỉnh thoảng.", "Khoảng 20–30 phút là hạt nở bung, nhừ."],
 sl="cho gạo vào nước lạnh rồi bỏ quên (dính đáy, khê); nấu lửa to không khuấy."),
C + "Nấu cháo sườn sụn": dict(
 ad=["Chần 500 g sườn sụn, rửa sạch.", "Ninh với 2 lít nước, 1 củ hành khô nướng, lửa nhỏ 1,5–2 giờ (nồi áp suất 30 phút) đến khi sụn mềm.", "Gạo tẻ trộn ít nếp, rang vàng thơm, xay vỡ.", "Nấu gạo với nước ninh sườn đến nhừ, khuấy đều, nêm nước mắm, muối.", "Ăn kèm ruốc, quẩy, hành lá, tiêu."],
 sl="ninh lửa to (nước đục, sụn chưa mềm đã cạn); không chần sườn trước."),
C + "Nấu cháo yến mạch mặn": dict(
 c="Cháo yến mạch nấu với nước dùng, thịt băm hoặc trứng và rau chỉ mất khoảng 10 phút, nhiều chất xơ hoà tan (beta-glucan) giúp no lâu và tăng đường huyết chậm hơn cháo gạo trắng.",
 ad=["Đun 400 ml nước dùng hoặc nước lọc.", "Cho 40–50 g yến mạch cán (rolled oats), nấu 5 phút, khuấy đều.", "Thêm 50 g thịt băm đã ướp hoặc đập 1 quả trứng vào, khuấy nhanh.", "Thêm rau cải, cà rốt băm, nấm; nêm nhạt.", "Rắc hành, tiêu, chút dầu mè."],
 vs="Beta-glucan trong yến mạch tạo gel trong ruột, làm chậm hấp thu đường và giúp hạ cholesterol.",
 sl="dùng yến mạch ăn liền có đường; nêm mặn như cháo thường."),
C + "Nấu xôi dẻo không cần chõ": dict(
 ad=["Ngâm nếp 6–8 tiếng (qua đêm) với chút muối, vo lại, để ráo.", "Nồi cơm điện: nước chỉ xấp mặt gạo (hoặc thấp hơn mặt gạo 0,5 cm).", "Khi nồi nhảy, xới đều, rưới thêm vài thìa nước (hoặc nước cốt dừa), bật nấu lại.", "Ủ 10 phút rồi xới tơi.", "Thêm đậu xanh, lạc đã ngâm trộn từ đầu nếu muốn xôi đậu."],
 sl="cho nước như nấu cơm (xôi nhão); không ngâm nếp (hạt sượng lõi)."),
C + "Nấu xôi gấc": dict(
 ad=["Ngâm 1 kg nếp 6–8 giờ, để ráo.", "Lấy thịt 1 quả gấc chín (bỏ hạt), trộn với 1–2 thìa rượu trắng, 1 thìa muối, bóp đều.", "Trộn gấc với nếp cho đỏ đều từng hạt.", "Đồ (hấp) 25–30 phút, đảo đều giữa chừng.", "Trộn 3–4 thìa đường, 2 thìa mỡ gà hoặc nước cốt dừa, đồ thêm 10 phút cho bóng dẻo."],
 sl="dùng gấc chưa chín (nhạt màu); cho đường từ đầu khiến xôi khó chín, nhão."),
C + "Nước dùng phở, bún trong và ngọt": dict(
 ad=["Chần xương sôi 5 phút, đổ nước, rửa sạch từng khúc.", "Ninh nước mới, lửa nhỏ liu riu, không đậy kín nắp.", "Hớt bọt kỹ trong 30 phút đầu; tuyệt đối không khuấy.", "Hành, gừng nướng thơm cho vào; gia vị khô (hồi, quế, thảo quả) rang thơm, bỏ túi vải, chỉ cho vào 1 giờ cuối.", "Nêm muối, đường phèn, nước mắm ở cuối; lọc qua rây mịn."],
 sl="ninh lửa to sôi sùng sục (nước đục); cho gia vị khô từ đầu (đắng, nồng)."),
}
