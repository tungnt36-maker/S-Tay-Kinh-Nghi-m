# -*- coding: utf-8 -*-
K = "Canh, lẩu, rau, trứng, đậu · "
B = "Bánh, chè, đồ uống · "
Q = "Bảo quản & an toàn · "
G = "Gia vị, nước chấm, nước sốt · "
T = "Thịt · "
F = "Cá & hải sản · "

D = {
K + "Trứng chiên mềm, không khô": dict(
 ad=["Đánh 3 trứng với 1 thìa nước (hoặc sữa), một nhúm muối, chút nước mắm.", "Chảo chống dính lửa vừa, 1 thìa dầu vừa nóng (không bốc khói).", "Đổ trứng, để 20–30 giây cho viền đông rồi kéo nhẹ từ ngoài vào giữa.", "Gấp đôi hoặc lật khi mặt trên còn hơi ướt, tắt bếp.", "Nhiệt dư làm trứng chín nốt khi bày ra đĩa."],
 sl="chiên lửa to đến khi khô cong viền; đánh trứng quá lâu làm nhiều bọt, trứng xốp khô."),
K + "Làm trứng hấp mềm mịn": dict(
 ad=["Đánh nhẹ 2 trứng (tránh tạo bọt) với muối, chút nước mắm.", "Thêm nước dùng ấm gấp 1,5 lần lượng trứng, khuấy đều.", "Lọc qua rây vào bát, hớt bọt trên mặt.", "Đậy bát bằng đĩa hoặc màng bọc; bọc nắp nồi bằng khăn để hơi nước không nhỏ xuống.", "Hấp lửa nhỏ 10–12 phút đến khi lắc nhẹ thấy mặt rung đều, không lỏng."],
 sl="hấp lửa to (mặt rỗ tổ ong, nước tách ra); không lọc (lợn cợn)."),
K + "Làm chả trứng hấp": dict(
 ad=["Ngâm 20 g miến, 3 tai mộc nhĩ, thái nhỏ.", "Trộn 300 g thịt băm với miến, mộc nhĩ, hành, 4 trứng (giữ lại 1 lòng đỏ), nước mắm, tiêu.", "Cho vào bát/khuôn phết dầu, dàn phẳng.", "Hấp lửa vừa 30 phút.", "Phết lòng đỏ lên mặt, hấp tiếp 5 phút; xiên tăm không chảy nước hồng là chín."],
 sl="hấp lửa to làm chả xốp rỗ, nứt mặt; phết lòng đỏ ngay từ đầu (mặt nứt, xỉn màu)."),
K + "Rán đậu giòn": dict(
 ad=["Cắt đậu miếng vừa, đặt lên khăn giấy thấm 10 phút, lật một lần.", "Dầu ngập nửa miếng đậu, nóng khoảng 180°C (thả đũa sủi bọt nhỏ đều).", "Cho đậu vào từng mẻ, để yên 3–4 phút.", "Lật khi mặt dưới vàng đều; rán tiếp mặt còn lại.", "Vớt ra giá lưới hoặc giấy thấm dầu; ăn nóng chấm nước mắm hành."],
 sl="đậu còn ướt (bắn dầu, không giòn); lật sớm làm đậu dính chảo, vỡ."),
K + "Làm đậu sốt cà chua": dict(
 ad=["Đậu 4 bìa cắt miếng, thấm khô, rán vàng mặt (hoặc hấp nếu muốn ít dầu).", "Phi hành tím, xào 3 quả cà chua chín đến nhừ, ra màu.", "Thêm 100 ml nước, nêm 1 thìa nước mắm, 1 thìa đường, chút muối.", "Cho đậu vào, rim lửa nhỏ 5 phút, rưới sốt lên mặt đậu.", "Rắc hành lá, tiêu."],
 sl="cà chua chưa nhừ đã cho đậu (sốt loãng, chua); rim quá lâu làm đậu bở."),
K + "Làm nộm": dict(
 ad=["Thái sợi đu đủ xanh, cà rốt, dưa chuột (bỏ ruột).", "Bóp 1 thìa muối 10 phút, rửa nhanh, vắt thật ráo.", "Pha nước trộn: 2 thìa nước mắm, 2 thìa đường, 2 thìa chanh/giấm, tỏi ớt băm – nếm chua ngọt đậm hơn nước chấm.", "Trộn rau với nước trộn, thịt/tôm/bò khô tuỳ thích; để 15 phút cho ngấm.", "Rắc lạc rang, rau thơm (rau răm, kinh giới) ngay trước khi ăn."],
 sl="không vắt ráo (nộm nhiều nước, nhạt); trộn quá sớm làm rau mềm, lạc ỉu."),
K + "Làm gỏi gà bắp cải": dict(
 ad=["Luộc gà, xé phay; ướp nhẹ với chút muối tiêu, chanh.", "Bắp cải thái chỉ thật mỏng, ngâm nước đá 10 phút, vớt để ráo.", "Hành tây thái mỏng, ngâm giấm đường 15 phút.", "Pha nước trộn chua ngọt (nước mắm, đường, chanh, tỏi ớt).", "Trộn tất cả ngay trước khi ăn, rắc rau răm, lạc rang, hành phi."],
 sl="trộn sớm để lâu (bắp cải ra nước, nhũn); quên rau răm (gà dễ ngấy)."),
K + "Làm gỏi cuốn đẹp, không rách": dict(
 c="Gỏi cuốn đẹp nhờ nhúng bánh tráng thật nhanh (bánh mềm dần khi cuốn), xếp nhân gọn theo thứ tự và cuốn chặt tay. Tôm xếp mặt đỏ ra ngoài để nhìn thấy qua lớp bánh.",
 ad=["Chuẩn bị: bún, rau sống, tôm luộc bổ đôi, thịt ba chỉ luộc thái mỏng, hẹ.", "Nhúng bánh tráng qua nước ấm 1–2 giây rồi đặt lên thớt (bánh tiếp tục mềm).", "Xếp rau, bún, thịt ở 1/3 dưới; tôm đặt mặt cắt lên trên, gần giữa bánh.", "Gấp mép dưới, gập hai mép bên, cuốn chặt; đặt cọng hẹ thò ra một đầu.", "Đậy khăn ẩm nếu chưa ăn ngay; chấm tương đen hoặc nước mắm chua ngọt."],
 vs="Bánh tráng hút nước tiếp sau khi nhúng; nhúng lâu thì bánh nhão, dính tay và rách khi cuốn.",
 sl="ngâm bánh tráng lâu trong nước; nhân quá nhiều không cuốn được."),
K + "Làm bánh cuốn tại nhà bằng chảo chống dính": dict(
 ad=["Pha 200 g bột gạo + 30 g bột năng + 600 ml nước, 1 nhúm muối, 1 thìa dầu; để nghỉ 1 giờ.", "Nhân: thịt băm xào mộc nhĩ, hành tím.", "Chảo chống dính lửa vừa, phết rất ít dầu; múc 1 vá bột, láng mỏng, đậy nắp 30–40 giây.", "Bánh trong, phồng nhẹ là chín; úp ra đĩa phết dầu, cho nhân, cuốn lại.", "Khuấy đều bột trước mỗi lần tráng; ăn với chả lụa, hành phi, nước chấm loãng."],
 sl="không khuấy bột trước mỗi lần (bột lắng, bánh lúc dày lúc mỏng); láng bột dày."),
K + "Bánh xèo giòn": dict(
 ad=["Pha 200 g bột gạo, 30 g bột năng, 1 thìa bột nghệ, 200 ml nước cốt dừa, 300 ml nước, muối, hành lá; để nghỉ 30 phút–1 giờ.", "Chảo gang hoặc chống dính thật nóng, 1 thìa dầu; xào tôm, thịt, hành tây.", "Múc bột láng mỏng quanh chảo (nghe xèo), cho giá, đậy nắp 1–2 phút.", "Mở nắp, hạ lửa vừa, chiên tiếp 2–3 phút đến khi đáy giòn vàng, tự tách khỏi chảo.", "Gập đôi, ăn với rau sống, cải xanh, nước mắm chua ngọt."],
 sl="chảo chưa nóng (bánh mềm, dính); bột đặc, láng dày; đậy nắp suốt (bánh ỉu)."),
K + "Rau sống an toàn: rửa dưới vòi nước chảy": dict(
 ad=["Nhặt bỏ lá úa, rễ, phần dập.", "Rửa sạch đất cát bằng cách ngâm qua nước sạch, đổ đi.", "Rửa từng lá dưới vòi nước chảy, lật mặt dưới lá (nơi trứng giun sán bám).", "Để ráo trong rổ sạch, không dùng chung rổ đựng đồ sống.", "Người có hệ miễn dịch yếu, phụ nữ có thai, trẻ nhỏ: hạn chế rau sống, ưu tiên rau chín."],
 sl="chỉ ngâm nước muối loãng rồi ăn; ngâm thuốc tím, nước rửa rau rồi không xả kỹ."),
B + "Nấu chè đậu đỏ nhừ nhanh": dict(
 ad=["Ngâm đậu đỏ 6–8 giờ (hoặc qua đêm), bỏ hạt lép nổi.", "Nấu với nước gấp 4 lần, lửa nhỏ 45–60 phút (nồi áp suất 20 phút), chưa cho đường.", "Thử bóp hạt thấy bở là nhừ.", "Thêm đường (khoảng 150 g/300 g đậu), nấu thêm 5–10 phút.", "Ăn kèm nước cốt dừa, đá bào."],
 sl="cho đường từ đầu (vỏ đậu cứng, lâu nhừ); quên ngâm đậu."),
B + "Làm chè khúc bạch": dict(
 ad=["Ngâm 20 g gelatin lá/bột với nước lạnh 5–10 phút.", "Đun ấm 500 ml sữa tươi, 200 ml kem whipping, 60 g đường (không sôi, khoảng 60–70°C).", "Vắt ráo gelatin, khuấy tan vào hỗn hợp; chia thêm vị (trà xanh, dâu) nếu muốn.", "Đổ khuôn, để nguội rồi cất tủ lạnh 4 giờ đến khi đông.", "Cắt khối, ăn với nước đường phèn, vải, nhãn, hạnh nhân lát rang."],
 sl="đun sôi gelatin (mất độ đông); đổ khuôn khi còn nóng lên khuôn nhựa mỏng."),
B + "Nấu chè trôi nước": dict(
 ad=["Nhồi 300 g bột nếp với khoảng 200 ml nước ấm từ từ đến khi mịn, không dính tay; ủ 15 phút.", "Nhân: 150 g đậu xanh cà vỏ hấp chín, nghiền mịn với đường, hành phi, vo viên nhỏ.", "Bọc bột quanh nhân, vo tròn kín.", "Luộc trong nước sôi, viên nổi lên thêm 1–2 phút là chín, vớt ra nước lạnh.", "Nấu nước đường gừng (đường thốt nốt + gừng thái sợi), thả viên vào; rưới nước cốt dừa, mè rang."],
 sl="bột khô dễ nứt khi luộc (hở nhân); vớt khi viên chưa nổi (sống lõi)."),
B + "Làm mứt dừa ít ngọt": dict(
 ad=["Dừa bánh tẻ bào sợi hoặc lát mỏng; chần qua nước sôi, xả lạnh, để ráo.", "Trộn đường theo tỷ lệ dừa : đường khoảng 2 : 1, ướp qua đêm cho đường tan.", "Sên lửa nhỏ, đảo đều liên tục đến khi nước cạn và đường bám trắng sợi dừa.", "Tắt bếp, đảo tiếp đến khi đường kết tinh khô.", "Hong khô, cất hộp kín; mứt ít đường nên giữ ngăn mát, dùng trong 2–3 tuần."],
 sl="sên lửa to (đường cháy vàng, đắng); ít đường mà để ngoài lâu (mốc)."),
B + "Làm bánh chưng nhỏ bằng nồi áp suất": dict(
 ad=["Ngâm gạo nếp, đỗ xanh 8 giờ; ướp thịt ba chỉ với muối, tiêu, hành.", "Gói bằng khuôn cho vuông, buộc chặt dây lạt.", "Xếp vào nồi áp suất, đổ nước ngập bánh nhưng không quá 2/3 nồi.", "Nấu 2–2,5 giờ tính từ khi van xì đều; xả áp tự nhiên.", "Vớt, rửa nước lạnh, ép nặng vài giờ cho chặt bánh."],
 sl="buộc lỏng (bánh nhão, nước vào); đổ nước quá 2/3 nồi."),
B + "Làm bánh bông lan bằng nồi cơm điện": dict(
 ad=["Đánh 4 trứng với 80 g đường (nước ấm bên dưới bát) đến khi bông, nhấc que thấy vệt chảy lâu tan.", "Rây 100 g bột mì, chia 3 lần, trộn nhẹ tay theo chiều từ dưới lên.", "Trộn 30 g bơ chảy với một ít hỗn hợp rồi đổ lại, trộn nhẹ.", "Quét bơ lòng nồi, đổ bột, gõ nhẹ cho vỡ bọt khí to.", "Bấm nấu, khi chuyển ủ để 15–20 phút rồi bấm lại; lặp 2–3 lần; xiên tăm giữa bánh không dính là chín."],
 sl="trộn mạnh tay làm xẹp bọt (bánh chai); mở nắp liên tục."),
B + "Nướng bánh bằng nồi chiên không dầu": dict(
 ad=["Hạ nhiệt độ khoảng 10–20°C so với công thức lò.", "Dùng khuôn nhỏ vừa lòng nồi, chừa khoảng trống cho gió lưu thông.", "Kiểm tra sớm hơn thời gian ghi khoảng 1/3.", "Che giấy bạc nếu mặt bánh vàng nhanh mà trong chưa chín.", "Làm nóng nồi 3–5 phút trước khi cho bánh vào."],
 sl="dùng đúng nhiệt độ lò (bánh cháy mặt, sống lòng); khuôn to chạm thành nồi."),
B + "Làm bánh mì nướng bơ tỏi": dict(
 ad=["Trộn 50 g bơ mềm với 3 tép tỏi băm nhuyễn, 1 thìa mùi tây băm, chút muối.", "Bánh mì cắt lát chéo dày 2 cm.", "Phết bơ tỏi đều một mặt.", "Nướng 180°C 5–7 phút (hoặc chảo/nồi chiên không dầu) đến khi viền vàng giòn.", "Ăn nóng với súp, mì Ý, bò sốt vang."],
 sl="dùng bơ chảy lỏng (thấm ướt bánh, không giòn); tỏi thái to bị cháy đắng."),
B + "Làm bánh mì bơ đường": dict(
 ad=["Bánh mì cũ cắt lát dày 1–1,5 cm.", "Phết bơ mềm mỏng, đều.", "Rắc đường đều (có thể thêm chút muối, quế).", "Nướng 160–180°C 8–10 phút đến khi vàng giòn.", "Để nguội cho giòn hẳn, cất hộp kín."],
 sl="phết quá nhiều bơ (bánh mềm, ngấy); bỏ quên phút cuối làm đường cháy."),
B + "Bảo quản bánh mì không bị cứng": dict(
 ad=["Ăn trong ngày: để túi giấy ở nhiệt độ phòng.", "Để 2–3 ngày: túi nilon kín, nơi mát, khô.", "Để lâu hơn: cắt lát, bọc kín, cấp đông (giữ được 1–3 tháng).", "Hâm bằng lò, chảo hoặc nồi chiên không dầu 3–5 phút (phun chút nước nếu bánh khô).", "Không để bánh mì ở ngăn mát tủ lạnh."],
 sl="cất bánh mì vào ngăn mát cho 'lâu hỏng' (lại cứng nhanh hơn); hâm bằng lò vi sóng (dai)."),
B + "Làm sữa chua tại nhà": dict(
 ad=["Đun 1 lít sữa (có thể thêm 1 hộp sữa đặc cho ngọt) đến khi bốc hơi nhẹ, để nguội còn khoảng 40–45°C (ấm tay).", "Trộn 1 hộp sữa chua cái với ít sữa ấm cho tan rồi đổ vào nồi sữa, khuấy nhẹ.", "Chia hũ thuỷ tinh tráng nước sôi, đậy nắp.", "Ủ ấm 6–8 giờ (nồi cơm chế độ ủ, thùng xốp với nước ấm 50°C).", "Đông mịn thì cất tủ lạnh; giữ vài hũ làm men cho lần sau."],
 sl="trộn men khi sữa còn nóng (men chết, không đông); lắc hũ trong lúc ủ."),
B + "Làm sữa đậu nành tại nhà": dict(
 ad=["Ngâm 150 g đậu nành 8 giờ, chà bóc vỏ (bớt mùi hăng).", "Xay với nước tỷ lệ khoảng 1 : 8, lọc kỹ qua túi vải.", "Đun sôi lửa vừa, khuấy liên tục để không khê đáy.", "Sôi rồi hạ lửa, đun thêm ít nhất 10 phút, hớt bọt.", "Thêm lá dứa, đường tuỳ thích; để nguội cất tủ lạnh, dùng trong 1–2 ngày."],
 vs="Đậu nành sống chứa chất ức chế men tiêu hoá trypsin; đun sôi kỹ làm mất chất này, sữa dễ tiêu và hết mùi hăng.",
 sl="vừa sôi đã tắt bếp (sữa 'sôi giả' do bọt, chưa chín); để sữa ngoài nhiệt độ phòng cả ngày."),
B + "Làm nước cốt dừa tươi": dict(
 ad=["Nạo 1 trái dừa già (cơm dày).", "Ngâm với 200 ml nước ấm khoảng 50–60°C trong 10 phút.", "Vắt qua khăn sạch lấy nước cốt đặc (nước đầu) – dùng chan chè, làm bánh.", "Thêm 300 ml nước ấm, vắt lần hai lấy nước loãng – dùng nấu cà ri, kho.", "Cất ngăn mát dùng trong 1–2 ngày hoặc chia khay cấp đông."],
 sl="dùng nước lạnh (ra ít béo); để nước cốt ngoài nhiệt độ phòng (nhanh chua)."),
B + "Pha trà ngon: nhiệt độ nước đúng loại trà": dict(
 ad=["Tráng ấm, chén bằng nước sôi để ấm giữ nhiệt.", "Lượng trà: khoảng 3–5 g cho ấm 150–200 ml.", "Trà xanh: nước 70–80°C (nước sôi để nguội 3–5 phút); hãm 1–2 phút.", "Ô long 85–95°C, hãm 2–3 phút; trà đen 95–100°C, 3–4 phút.", "Rót hết nước ra (không để trà ngâm trong ấm); hãm thêm 2–3 nước, mỗi lần lâu hơn chút."],
 sl="đổ nước sôi sùng sục vào trà xanh (đắng chát); ngâm trà trong ấm cả buổi."),
B + "Pha cà phê phin ngon": dict(
 ad=["Tráng phin, ly bằng nước sôi.", "Cho 20–25 g cà phê xay vừa (không quá mịn), lắc phẳng, đặt nắp gài nhẹ.", "Rót khoảng 20 ml nước 90–96°C, ủ 30 giây cho cà phê nở.", "Rót đầy phin, đậy nắp; giọt chảy đều khoảng 4–5 phút là vừa.", "Pha sữa đặc, đá tuỳ thích; cà phê ngon thường hậu ngọt, không khét gắt."],
 sl="nén cà phê quá chặt (không chảy) hoặc quá lỏng (nhạt); dùng nước sôi sùng sục."),
B + "Làm sinh tố, nước ép giữ vitamin": dict(
 ad=["Rửa, cắt trái cây ngay trước khi xay.", "Ưu tiên sinh tố (giữ chất xơ) hơn nước ép lọc bã.", "Thêm vài giọt chanh để chậm oxy hoá, giữ màu.", "Uống ngay, không để quá 1 giờ; cần mang đi thì đựng bình kín, giữ lạnh.", "Hạn chế đường, sữa đặc; kết hợp rau xanh, sữa chua không đường."],
 sl="ép trái cây làm sẵn cả ngày; thay bữa trái cây bằng nước ép nhiều đường."),
B + "Rang lạc giòn không cháy": dict(
 ad=["Rang lạc sống trên chảo khô, lửa nhỏ (có thể trộn với ít muối hạt để nhiệt đều).", "Đảo đều liên tục 10–15 phút.", "Nghe tiếng nổ lách tách, vỏ lụa bong, hạt ngả màu vàng nhạt bên trong: tắt bếp.", "Để nguội trong chảo (nhiệt dư làm chín nốt), xát bỏ vỏ.", "Lò vi sóng: dàn mỏng, mỗi lần 1 phút, đảo, lặp lại 4–6 lần."],
 sl="rang lửa to (cháy ngoài, sống trong); đợi lạc vàng sẫm mới tắt bếp (nguội sẽ cháy đắng)."),
Q + "Rã đông thịt an toàn": dict(
 c="Rã đông đúng cách là chuyển thịt xuống ngăn mát từ hôm trước; gấp thì ngâm cả túi kín trong nước lạnh, hoặc dùng lò vi sóng rồi nấu ngay. Không để thịt rã đông ngoài nhiệt độ phòng vì bề mặt ấm lên rất nhanh trong khi lõi còn đông.",
 sl="để thịt trên bàn bếp cả buổi; ngâm nước nóng; cấp đông lại thịt đã rã ở nhiệt độ phòng."),
Q + "Bảo quản đồ ăn trong ngăn đá đúng cách": dict(
 c="Ngăn đá -18°C làm vi khuẩn ngừng phát triển nhưng không giết chúng, và không khí làm thực phẩm bị cháy lạnh. Chia phần nhỏ một bữa, ép hết không khí, ghi tên và ngày, dùng thịt trong khoảng 3–6 tháng để giữ chất lượng.",
 sl="cấp đông nguyên khối lớn rồi rã đông cả khối nhiều lần; để quên đồ trong ngăn đá cả năm."),
Q + "Bảo quản hành, tỏi, gừng": dict(
 ad=["Hành khô, tỏi: rổ thưa hoặc túi lưới, nơi khô, tối, thoáng (dùng 1–2 tháng).", "Không để hành tỏi trong túi nilon kín hay ngăn mát ẩm (mọc mầm, mốc).", "Gừng: bọc giấy, cho hộp, ngăn mát (2–3 tuần); hoặc cấp đông nguyên củ, nạo dùng không cần rã.", "Tỏi, gừng băm sẵn: ngâm dầu ngập, giữ ngăn mát và dùng trong vài ngày, hoặc chia khay cấp đông.", "Hành lá: cắt gốc, cắm cốc nước hoặc bọc giấy ẩm cho vào hộp kín."],
 sl="để tỏi băm ngâm dầu ngoài nhiệt độ phòng nhiều ngày (nguy cơ vi khuẩn kỵ khí); để hành tỏi chung với khoai tây (nhanh hỏng)."),
Q + "Giữ rau thơm tươi cả tuần": dict(
 ad=["Nhặt lá úng, giữ nguyên rễ nếu có; không rửa trước khi cất.", "Bọc khăn giấy hơi ẩm, cho vào hộp kín hoặc túi zip, ngăn mát.", "Húng quế, ngò rí, bạc hà: cắt gốc, cắm cốc nước như hoa, chụp túi lỏng.", "Húng quế để nơi mát trong nhà, không để ngăn mát quá lạnh (thâm lá).", "Rau thừa: băm nhỏ, cho khay đá với chút dầu hoặc nước, cấp đông dùng nấu."],
 sl="rửa xong cho vào túi kín còn ướt (úng sau 1–2 ngày); để rau sát quạt gió tủ lạnh."),
G + "Pha nước mắm chấm chuẩn": dict(
 c="Bí quyết nước mắm chấm ngon: hoà tan đường trước, cân mặn – ngọt – chua rồi mới cho tỏi ớt (khi đó tỏi ớt nổi trên mặt). Tỷ lệ cơ bản 1 mắm : 1 đường : 1 chanh : 3–4 nước rồi chỉnh theo món.",
 sl="cho tỏi ớt trước khi đường tan (chìm hết); dùng nước mắm kém chất lượng rồi bù bằng đường."),
T + "Gà luộc da vàng, giòn": dict(
 c="Gà luộc ngon da vàng, giòn, thịt mềm ngọt nhờ luộc lửa nhỏ, ủ trong nồi và ngâm nước đá. Luộc sôi to làm da nứt, thịt khô.",
 sl="luộc sôi sùng sục; vớt gà để nguội tự nhiên (da nhăn, không giòn); thái gà khi còn nóng."),
F + "Cá kho không tanh": dict(
 sl="kho cá chưa bỏ màng đen; đảo cá trong lúc kho làm vỡ; kho lửa to cạn nước nhanh."),
}
