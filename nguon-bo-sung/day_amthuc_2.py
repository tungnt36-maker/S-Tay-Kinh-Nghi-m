# -*- coding: utf-8 -*-
G = "Gia vị, nước chấm, nước sốt · "
C = "Cơm, cháo, xôi, bún, phở · "
T = "Thịt · "
F = "Cá & hải sản · "
K = "Canh, lẩu, rau, trứng, đậu · "

D = {
G + "Làm nước sốt me chua ngọt": dict(
 ad=["Ngâm 50 g me chua với 200 ml nước nóng 10 phút, dầm, lọc bỏ hạt và xơ.", "Phi thơm 2 tép tỏi băm với 1 thìa dầu.", "Cho nước me, 3 thìa đường, 1 thìa nước mắm; khuấy tan.", "Đun lửa nhỏ 5–7 phút đến khi sánh nhẹ (nhỏ giọt chậm khỏi thìa).", "Nêm lại chua – ngọt – mặn cân bằng, thêm ớt; dùng cho tôm, cua rang me, chấm gỏi."],
 sl="đun lửa to cho nhanh khiến sốt cháy đường, đắng; dùng me khô còn hạt không lọc."),
G + "Đồ chua cà rốt củ cải giòn ngon": dict(
 ad=["Cà rốt, củ cải trắng (tỷ lệ 1:1) thái sợi hoặc tỉa hoa.", "Bóp 1 thìa muối cho 500 g, để 15 phút, rửa nhanh, vắt thật khô.", "Pha giấm : đường : nước = 1 : 1 : 1 (hoặc nước ấm cho đường tan rồi để nguội).", "Cho rau vào hũ thuỷ tinh, đổ nước ngâm ngập; 1–2 giờ là ăn được.", "Cất tủ lạnh, dùng trong khoảng 1 tuần; mở nắp cho bay mùi củ cải trước khi ăn."],
 vs="Muối rút nước ra khỏi rau qua thẩm thấu, giúp rau giòn và hút nước ngâm nhanh hơn.",
 sl="không vắt khô sau khi bóp muối (đồ chua nhạt, nhũn); dùng nước ngâm còn nóng làm rau mềm."),
G + "Làm dưa góp đu đủ, cà rốt": dict(
 ad=["Đu đủ xanh, cà rốt thái sợi hoặc lát mỏng.", "Bóp muối 15 phút, rửa, vắt thật khô (có thể phơi nắng nhẹ 1–2 giờ cho giòn hơn).", "Nước ngâm: giấm, đường, nước theo 1 : 1 : 1, đun cho tan đường, để nguội.", "Trộn rau với tỏi, ớt thái lát, cho vào hũ, đổ nước ngâm.", "Sau 2–3 giờ dùng được, giữ tủ lạnh khoảng 1 tuần."],
 vs="Rút nước trước giúp rau giòn, thấm vị nhanh; giấm và độ lạnh làm chậm vi khuẩn.",
 sl="dùng hũ ướt, đũa bẩn gắp làm dưa nhanh hỏng."),
G + "Muối dưa cải vàng ngon": dict(
 ad=["Phơi cải bẹ nửa ngày cho héo (dưa giòn, không nồng).", "Rửa sạch, cắt khúc 3–4 cm, để ráo.", "Pha nước muối khoảng 3% (30 g muối/lít nước), thêm 1 thìa đường, đun sôi để nguội.", "Xếp cải vào hũ, nén chặt bằng vỉ tre/đĩa, nước phải ngập cải.", "Để nơi thoáng 3–5 ngày đến khi dưa vàng đều, chua dịu; cất tủ lạnh."],
 vs="Nồng độ muối khoảng 3% ức chế vi khuẩn có hại nhưng để vi khuẩn lactic lên men tạo vị chua tự nhiên.",
 sl="ăn dưa khi còn xanh, chưa chua (nhiều nitrit); cải không ngập nước nên bị khú, có váng."),
G + "Muối kim chi đơn giản": dict(
 ad=["Bổ cải thảo làm 4, xát muối hạt giữa các lá (khoảng 100 g muối/2 kg cải), để 2 giờ, lật giữa chừng.", "Rửa sạch muối 3 lần, để ráo úp ngược 30 phút.", "Sốt: nấu hồ bột nếp loãng (2 thìa bột + 200 ml nước), để nguội, trộn ớt bột Hàn, tỏi, gừng băm, nước mắm, đường, hành lá, củ cải sợi.", "Phết sốt vào từng lá, cuộn lại, xếp chặt vào hộp, chừa khoảng trống trên miệng.", "Ủ nhiệt độ phòng 1–2 ngày rồi cất tủ lạnh; ngon nhất sau 1 tuần."],
 vs="Hồ bột nếp là 'thức ăn' cho vi khuẩn lactic, giúp lên men đều; muối kéo nước làm cải giòn.",
 sl="rửa không sạch muối (kim chi quá mặn); đậy kín, đổ đầy hộp nên khí lên men làm tràn."),
C + "Nấu nước dùng gà trong và ngọt": dict(
 ad=["Chần xương, khung gà 3 phút, rửa sạch.", "Cho vào nồi nước lạnh (khoảng 3 lít cho 1 kg xương), thêm hành tây, gừng nướng thơm.", "Đun sôi rồi hạ lửa liu riu 1,5–2 giờ, hớt bọt thường xuyên, không khuấy.", "Muốn ngọt hơn: thêm củ cải trắng, vài con tôm khô hoặc sá sùng.", "Lọc qua vải, để nguội vớt mỡ; chia hộp, cấp đông dùng 1–2 tháng."],
 sl="ninh sôi to (nước đục, mất ngọt); nêm muối nhiều khi ninh (khó điều chỉnh khi dùng cho món khác)."),
C + "Nấu canh xương hầm không bị đục": dict(
 c="Nước hầm đục chủ yếu vì sôi mạnh làm mỡ và đạm vỡ ra, hoà lẫn vào nước. Giữ trong bằng cách chần xương, ninh lửa nhỏ, mở hé nắp, hớt bọt và không khuấy.",
 ad=["Chần xương sôi 5 phút, đổ nước, rửa sạch từng khúc dưới vòi.", "Đun nước mới, cho xương vào, đun sôi rồi hạ lửa nhỏ nhất giữ sôi lăn tăn.", "Hớt bọt kỹ trong 30 phút đầu, không khuấy.", "Mở hé nắp để hơi nước thoát, nước không sôi trào.", "Lọc qua rây mịn trước khi nấu canh."],
 vs="Sôi mạnh làm mỡ và protein nhũ hoá vào nước gây đục; lửa nhỏ giữ chúng nổi lên để hớt bỏ.",
 sl="đậy kín nắp, lửa to; khuấy nồi liên tục."),
C + "Làm nước dùng chay ngọt tự nhiên": dict(
 c="Nước dùng chay ngọt tự nhiên từ rau củ và nấm: củ cải, cà rốt, su hào, ngô ngọt, bắp cải, nấm hương, táo đỏ. Hầm lửa nhỏ khoảng 1 giờ là đủ vị, không cần bột ngọt.",
 ad=["Rửa sạch 2 kg rau củ (củ cải, cà rốt, su hào, ngô, bắp cải, hành tây), cắt khúc lớn.", "Ngâm 5–6 tai nấm hương khô; nướng hành tây, gừng cho thơm.", "Hầm với khoảng 4 lít nước, lửa nhỏ 45–60 phút, thêm nấm và nước ngâm nấm (lọc cặn).", "Thêm vài quả táo đỏ hoặc 1 miếng rong biển kombu 15 phút cuối cho ngọt sâu.", "Lọc lấy nước, nêm muối; chia hộp cấp đông."],
 vs="Rau củ và nấm chứa glutamate, nucleotide tự nhiên – hai nhóm chất tạo vị umami, kết hợp lại làm vị ngọt mạnh hơn.",
 sl="hầm quá lâu làm nước đục, có vị đắng của bắp cải; quên lọc làm nước dùng chua nhanh."),
C + "Nấu bún bò Huế: lọc xương và mắm ruốc": dict(
 ad=["Chần xương bò, giò heo, rửa sạch.", "Ninh lửa nhỏ với 4–5 cây sả đập dập, 1 củ hành tây 3–4 giờ; vớt giò khi mềm (khoảng 1,5 giờ) ngâm nước lạnh.", "Hoà 2–3 thìa mắm ruốc Huế với nước, để lắng 15 phút, chỉ lọc lấy nước trong cho vào nồi.", "Làm sa tế sả ớt: phi sả băm, ớt bột, tỏi với dầu điều.", "Nêm đường phèn, nước mắm ở cuối; chan nóng lên bún sợi to, bắp bò, giò, chả cua."],
 sl="cho cả cặn mắm ruốc vào (nước đục, gắt mặn); ninh lửa to."),
C + "Làm mì xào giòn": dict(
 ad=["Luộc mì trứng 1 phút, xả nước lạnh, để thật ráo (có thể trộn ít dầu cho khỏi dính).", "Chảo nhiều dầu nóng, dàn mì mỏng thành bánh, chiên lửa vừa đến vàng giòn hai mặt, để ráo dầu.", "Xào tôm, mực, thịt, rau cải, nấm, cà rốt; nêm dầu hào, xì dầu, đường.", "Thêm nước dùng, pha bột năng tạo sánh vừa.", "Rưới sốt lên mì ngay trước khi ăn."],
 sl="mì còn ướt khi chiên (không giòn, bắn dầu); rưới sốt quá sớm làm mì ỉu."),
C + "Nấu mì Ý: nước nhiều muối, giữ nước luộc": dict(
 ad=["Nước nhiều (khoảng 1 lít cho 100 g mì), sôi mạnh, thêm muối khoảng 1% (10 g/lít).", "Luộc theo thời gian trên gói trừ 1–2 phút (mì còn hơi cứng lõi).", "Múc giữ 1 cốc nước luộc trước khi đổ.", "Cho mì thẳng vào chảo sốt, thêm từ từ nước luộc, đảo mạnh 1–2 phút đến khi sốt bóng, bám sợi.", "Không xả nước lạnh, không trộn dầu vào mì."],
 sl="luộc ít nước không muối (mì nhạt, dính); xả nước lạnh làm trôi tinh bột, sốt không bám."),
T + "Thái thịt bò mềm: ngang thớ và để lạnh": dict(
 ad=["Để thịt ngăn đá 30–40 phút cho cứng nhẹ, dễ thái mỏng.", "Nhìn các sợi cơ chạy theo một hướng; đặt dao vuông góc với hướng đó.", "Thái mỏng 2–3 mm, có thể nghiêng dao 45 độ để miếng to bản.", "Ướp chút dầu ăn, bột năng, tỏi, dầu hào 15 phút trước khi xào.", "Thịt bắp, nạm dùng hầm; thăn, nạc vai dùng xào, nhúng."],
 sl="thái dọc thớ (sợi dài, dai); dùng dao cùn ép nát thịt."),
T + "Xào thịt bò không dai: lửa lớn, ít một": dict(
 ad=["Ướp 300 g bò thái mỏng với tỏi, 1 thìa dầu hào, 1 thìa dầu ăn, 1/2 thìa bột năng, 10–15 phút.", "Xào rau trước đến chín tới, để riêng.", "Chảo thật nóng (bốc khói nhẹ), cho bò dàn 1 lớp, để yên 20–30 giây cho xém mặt.", "Đảo nhanh, bò vừa hết đỏ thì cho rau vào đảo chung 30 giây, tắt bếp.", "Nhiều thịt thì xào làm 2–3 mẻ."],
 vs="Nhiệt cao làm bề mặt săn lại nhanh trong khi bên trong chưa kịp co, giữ thịt mềm; bột năng và dầu tạo lớp bảo vệ.",
 sl="cho cả cân bò vào chảo nhỏ (ra nước, thành bò luộc); xào quá lâu đến chín kỹ."),
T + "Làm thịt kho tàu đẹp màu không cần nước màu": dict(
 ad=["Thịt ba chỉ hoặc nạc vai cắt miếng vuông 4 cm, chần sơ, ướp nước mắm, hành tỏi 30 phút.", "Cho 2 thìa đường vào nồi khô, lửa vừa đến khi đường tan, chuyển màu cánh gián (không để đen).", "Cho thịt vào đảo đều đến khi săn, bám màu.", "Đổ nước dừa tươi ngập thịt, thêm trứng luộc bóc vỏ.", "Kho lửa nhỏ 1–1,5 giờ, hớt bọt; nêm lại nước mắm cuối."],
 vs="Đường caramel hoá tạo màu nâu đỏ và vị thơm; nước dừa có đường tự nhiên làm nước kho trong, ngọt.",
 sl="thắng đường quá tay thành đen (đắng); kho lửa to nên nước cạn mà thịt chưa mềm."),
T + "Kho thịt bò mềm: ninh lửa nhỏ với gia vị": dict(
 ad=["Chọn thịt có gân, mô liên kết: bắp, nạm, gầu.", "Cắt miếng to (4–5 cm) để không vụn khi ninh lâu; chần qua, rửa sạch.", "Ướp gia vị (sả, gừng, tỏi, quế, hồi) 30 phút–1 giờ, xào săn.", "Ninh lửa nhỏ 1,5–2 giờ (nồi áp suất 25–30 phút) với nước vừa ngập.", "Thử bằng đũa: xuyên qua dễ dàng là mềm; nêm lại cuối."],
 sl="dùng thăn bò để kho lâu (khô, bở); ninh lửa to làm thịt co, dai."),
T + "Làm bò kho": dict(
 ad=["1 kg bò nạm, gân cắt miếng to 4–5 cm.", "Ướp 2 cây sả băm, 3 tép tỏi, 1 thìa ngũ vị hương, 2 thìa nước mắm, 1 thìa đường, 2 thìa dầu điều – 1 giờ.", "Xào săn, thêm 2 quả cà chua băm (tuỳ chọn), đổ nước dừa ngập thịt, thêm hồi, quế.", "Hầm nhỏ lửa 1,5–2 giờ đến khi bò mềm.", "Thêm cà rốt cắt khúc 20 phút cuối; nêm lại, sánh nhẹ bằng chút bột năng nếu thích.", "Ăn với bánh mì, hủ tiếu, rau húng quế."],
 sl="cho cà rốt từ đầu (nát); dùng thịt ít gân (bò khô, không mềm sánh)."),
T + "Làm thịt rang cháy cạnh": dict(
 c="Thịt ba chỉ thái mỏng, rang cho mỡ tự chảy ra và các cạnh cháy xém vàng, rồi mới nêm nước mắm, đường cho thịt bóng, đậm. Món đưa cơm nhanh, ít nguyên liệu.",
 ad=["Ba chỉ 500 g thái mỏng 3–4 mm.", "Cho thịt vào chảo không dầu, lửa vừa, đảo đến khi mỡ tiết ra và thịt cong, vàng cạnh (10–12 phút).", "Chắt bớt mỡ thừa, thêm hành tím đập dập đảo thơm.", "Nêm 1 thìa nước mắm, 1 thìa đường, chút nước màu hoặc nước tương; đảo đến khi bám bóng, hơi khô.", "Rắc hành lá, tiêu."],
 vs="Mỡ tiết ra chính là dầu chiên cho thịt; cạnh mỏng cháy xém tạo vị thơm (phản ứng Maillard), nêm sau để đường không cháy.",
 sl="nêm đường từ đầu (cháy đen trước khi thịt vàng); thái quá dày (không cháy cạnh)."),
T + "Làm thịt heo luộc chấm mắm tôm": dict(
 ad=["Ba chỉ, chân giò 600 g rửa nước muối, chần sơ.", "Luộc với hành khô, gừng, chút muối; lửa nhỏ sôi lăn tăn 25–30 phút.", "Tắt bếp ngâm 10 phút, vớt ngâm nước đá cho thịt trắng, săn.", "Mắm tôm: 2 thìa mắm tôm, 1 thìa đường, vắt nửa quả chanh, đánh đều đến khi nổi bọt trắng; thêm ớt, chút dầu nóng nếu thích.", "Thái mỏng ngang thớ, ăn kèm rau thơm, bún."],
 sl="luộc sôi to (thịt khô); dùng mắm tôm không đánh (mùi gắt, vón)."),
T + "Sườn xào chua ngọt": dict(
 ad=["Sườn non 500 g chặt miếng 3–4 cm, luộc sơ 10 phút với chút muối, để ráo.", "Chiên vàng các mặt.", "Sốt: phi tỏi, cho 2 quả cà chua băm (hoặc 2 thìa tương cà), 2 thìa đường, 1,5 thìa giấm, 1 thìa nước mắm, 100 ml nước luộc sườn.", "Đun sốt sánh nhẹ, cho sườn vào đảo, rim lửa nhỏ 5–7 phút đến khi sốt bám bóng.", "Nêm lại chua ngọt, rắc hành, tiêu."],
 sl="không luộc sơ (sườn dai, lâu chín); rim lửa to làm sốt cháy."),
T + "Nướng sườn kiểu cơm tấm": dict(
 ad=["Sườn cốt lết 1 kg, dần mỏng.", "Ướp 2 cây sả băm, 3 tép tỏi, 2 thìa mật ong, 2 thìa nước mắm, 1 thìa đường, 1 thìa dầu hào, chút sữa đặc (giúp mềm, bóng) – qua đêm trong tủ lạnh.", "Nướng than hoa hoặc lò 200°C, lửa vừa, lật thường xuyên.", "Phết nước ướp và mỡ hành mỗi lần lật.", "Nướng đến khi cạnh hơi cháy xém, ăn với cơm tấm, mỡ hành, nước mắm, đồ chua."],
 sl="nướng lửa quá to (cháy ngoài, sống trong do có mật ong); ướp quá ngắn."),
T + "Làm sườn nướng mật ong bằng lò": dict(
 ad=["Sườn non 1 kg chần sơ, để ráo.", "Ướp tỏi băm, 3 thìa mật ong, 2 thìa nước tương, 1 thìa dầu hào, tiêu – qua đêm.", "Lót giấy bạc, nướng 180°C 35–40 phút.", "Quét nước ướp mỗi 10 phút, lật mặt giữa chừng.", "Cuối cùng tăng 220°C 5 phút để xém bóng."],
 sl="nướng ngay nhiệt cao từ đầu (mật ong cháy đen); quên lót giấy bạc (khó rửa khay)."),
T + "Nướng thịt không khét, ít chất độc": dict(
 ad=["Ướp thịt với tỏi, sả, chanh, rau thơm (hương thảo, lá chanh) ít nhất 30 phút.", "Lọc bớt mỡ, chọn thịt ít mỡ hoặc cắt miếng vừa để chín nhanh.", "Nướng lửa vừa, cách than đủ xa; không để mỡ nhỏ xuống than tạo khói.", "Lật thường xuyên; có thể hấp/luộc sơ cho chín một phần trước khi nướng.", "Cắt bỏ phần cháy đen; ăn kèm nhiều rau."],
 sl="nướng sát lửa đến khi cháy đen; ăn cả phần cháy."),
T + "Làm gà rang muối giòn": dict(
 ad=["Gà 1 kg chặt miếng vừa ăn, ướp muối, tỏi, chút đường 30 phút; thấm khô.", "Áo một lớp bột năng mỏng, rũ bớt bột thừa.", "Chiên lần 1 ở 160°C đến chín (8–10 phút), vớt ra nghỉ 5 phút.", "Chiên lần 2 ở 180–190°C 2–3 phút đến vàng giòn.", "Rang 1 thìa muối hạt với lá chanh thái chỉ, tỏi phi, ớt; cho gà vào xóc đều."],
 sl="gà còn ướt khi áo bột (vỏ bột dày, bong); chiên một lần (không giòn lâu)."),
T + "Làm gà kho sả ớt": dict(
 ad=["Gà ta 700 g chặt nhỏ, ướp 2 thìa nước mắm, 1 thìa đường, tỏi, 2 cây sả băm – 30 phút.", "Phi 2 cây sả băm và ớt đến vàng thơm, vớt bớt ra để rắc cuối.", "Cho gà vào xào săn lửa lớn 5 phút.", "Thêm 100 ml nước, kho lửa nhỏ 15–20 phút đến khi nước cạn sệt, bám bóng.", "Rắc sả phi, ớt, tiêu; ăn với cơm nóng."],
 sl="phi sả lửa to (cháy, đắng); đổ nhiều nước làm gà nhạt, không keo."),
T + "Làm sạch lòng heo, dạ dày không hôi": dict(
 ad=["Lộn trái lòng, dạ dày; cạo bỏ mỡ thừa, nhớt.", "Chà kỹ với muối hạt và giấm (hoặc chanh), thêm chút phèn chua nếu có; bóp 5 phút.", "Rửa nhiều lần dưới vòi nước đến khi hết nhớt, hết mùi.", "Chần nước sôi có gừng đập dập, chút rượu trắng 2–3 phút, rửa lại nước lạnh.", "Luộc chín kỹ hoàn toàn trước khi chế biến tiếp."],
 vs="Axit và muối làm bong lớp nhớt chứa mùi; gừng và rượu bay hơi mang theo mùi hôi.",
 sl="chỉ rửa nước lã; luộc tái (lòng dễ nhiễm khuẩn, giun sán)."),
T + "Làm nem chua rán": dict(
 ad=["Bóc nem chua, để ráo; chuẩn bị 2 quả trứng đánh tan và bột chiên xù.", "Lăn nem qua trứng rồi bột chiên xù, nhúng trứng – bột lần 2 nếu muốn vỏ dày giòn.", "Dầu ngập, nóng khoảng 170°C.", "Rán 2–3 phút đến vàng đều, vớt ra giá lưới.", "Ăn nóng, chấm tương ớt, kèm dưa chuột, rau thơm."],
 sl="dầu chưa nóng (nem ngấm dầu, bột bong); rán quá lâu làm nem khô cứng."),
T + "Làm nem rán giòn lâu": dict(
 ad=["Nhân: thịt băm, mộc nhĩ, miến, cà rốt, hành – vắt ráo nước từng thứ, trộn trứng.", "Nhúng nhanh bánh đa nem vào nước pha giấm (hoặc bia) – 1 thìa giấm cho 1 bát nước.", "Cuốn vừa chặt, gập hai mép, không để hở.", "Chiên lửa vừa (khoảng 150–160°C) đến chín, vớt ra để nguội 10 phút.", "Chiên lại lửa lớn 1–2 phút đến vàng giòn; để giá lưới."],
 sl="nhân ướt (nem bị nổ, ỉu); cuốn quá chặt làm vỏ nứt khi chiên."),
F + "Khử mùi tanh cá, thịt": dict(
 ad=["Cá: chà muối hạt, rửa sạch nhớt; bỏ mang, màng đen trong bụng (nguồn tanh chính).", "Ngâm nước gừng, rượu trắng hoặc nước chanh loãng 5–10 phút rồi rửa lại.", "Cá sông: chà thêm giấm hoặc chanh ở da, bỏ đường chỉ máu dọc xương.", "Thịt bò, dê: rửa nhanh với rượu gừng, chần sơ.", "Nấu: thêm gừng, sả, thì là, hành; có chút vị chua (cà chua, me) giúp giảm mùi."],
 vs="Mùi tanh cá do trimethylamine có tính kiềm: axit (chanh, giấm) trung hoà, cồn và gừng giúp mùi bay hơi.",
 sl="chỉ rửa nước lã; để cá ở nhiệt độ phòng lâu (tanh tăng nhanh)."),
F + "Làm cá nục kho cà chua": dict(
 ad=["Cá nục 500 g làm sạch, khứa 2 đường, ướp chút muối, tiêu 15 phút.", "Chiên sơ hai mặt cho săn (không cần vàng kỹ).", "Phi hành, xào 3 quả cà chua chín băm đến nhừ, ra màu đỏ.", "Xếp cá vào, thêm 1 thìa nước mắm, 1 thìa đường, ít nước; kho lửa nhỏ 20 phút, rưới sốt lên mặt cá.", "Rắc hành lá, tiêu, ớt."],
 sl="kho cá sống không chiên (nát); đảo cá khi kho."),
F + "Kho cá thu miền Trung": dict(
 ad=["Cá thu cắt khoanh dày 2–3 cm, ướp nước mắm, tiêu, hành tím, chút đường 30 phút.", "Chiên sơ hai mặt cho săn.", "Xếp vào nồi đất, thêm nước dừa (hoặc nước) xâm xấp, chút nước màu.", "Kho lửa nhỏ 30–40 phút đến khi nước keo lại, rưới nước kho lên mặt cá.", "Rắc nhiều tiêu, ớt; ăn kèm rau sống, cơm nóng."],
 sl="kho lửa to làm cá khô, nước cạn trước khi thấm; lật cá nhiều lần làm vỡ."),
F + "Ướp cá nướng giấy bạc": dict(
 ad=["Cá (diêu hồng, cá lóc, cá chim) 600–800 g làm sạch, khứa 3–4 đường sâu.", "Ướp sả băm, ớt, nghệ, muối, tiêu, chút dầu 30 phút, nhồi sả đập vào bụng.", "Gói giấy bạc cùng hành lá, vài lát cà chua.", "Nướng 200°C khoảng 20–25 phút.", "Mở giấy bạc 5 phút cuối cho xém mặt; ăn với bánh tráng, rau sống, nước chấm."],
 sl="gói kín nhưng không khứa cá (không thấm, lâu chín); nướng quá lâu làm cá khô."),
F + "Hấp cá ngon: tỉ lệ gừng, hành, xì dầu": dict(
 ad=["Cá 500 g khứa 2 đường mỗi mặt, lót gừng, hành dưới đĩa (cá không dính đĩa, hơi nóng đi đều).", "Hấp lửa lớn khi nước đã sôi: cá 500 g 8–10 phút.", "Đổ bỏ nước tanh trong đĩa.", "Phủ hành, gừng thái sợi lên cá, rưới 2 thìa dầu nóng già cho xèo.", "Rưới sốt: 2 thìa xì dầu, 1 thìa đường, 3 thìa nước nóng (có thể thêm chút dầu hào)."],
 sl="hấp quá lâu (cá khô, bở); dùng nước hấp trong đĩa làm sốt (tanh)."),
F + "Luộc tôm đỏ đẹp, ngọt thịt": dict(
 ad=["Đun ít nước (vừa ngập tôm) với muối, sả, gừng, chút đường.", "Nước sôi mạnh mới thả tôm.", "Tôm cong, đổi đỏ và nổi lên (2–3 phút tuỳ cỡ) là vớt ngay.", "Ngâm nhanh nước đá 1 phút cho thịt giòn, dễ bóc.", "Hấp với bia hoặc nước dừa còn ngọt hơn luộc."],
 sl="thả tôm vào nước lạnh rồi đun (tôm nhạt, dai); luộc quá lâu làm thịt bở."),
F + "Làm sạch mực, bạch tuộc không tanh": dict(
 ad=["Rút đầu mực, bỏ túi mực, nội tạng, xương sống (miếng nhựa trong).", "Lột lớp màng tím bên ngoài thân (nhúng nước ấm dễ lột).", "Bóp với muối và gừng giã, rửa sạch.", "Mực ống khứa vảy rồng mặt trong; bạch tuộc chà muối kỹ đến hết nhớt.", "Nấu nhanh: xào 1–2 phút hoặc chần 30 giây; muốn mềm thì hầm trên 30 phút."],
 vs="Protein của mực co lại rất nhanh khi nóng: nấu dưới 2 phút thì giòn, trên 30 phút thì mềm lại; khoảng giữa là dai nhất.",
 sl="xào mực 5–10 phút (dai như cao su); không lột màng (mực thâm, tanh)."),
F + "Làm cá viên, chả cá dai ngon": dict(
 ad=["Dùng thịt cá phi lê (thác lác, cá thu, cá basa) để lạnh gần đông.", "Xay với 1,5–2% muối (15–20 g/kg) đến khi dẻo, giữ cá lạnh (thêm vài viên đá).", "Quết hoặc quật mạnh trong âu 5–10 phút đến khi chả dai, kéo sợi.", "Thêm chút bột năng (không quá 5%), lòng trắng trứng, tiêu, hành.", "Nặn viên, luộc trong nước ấm 80–90°C hoặc chiên."],
 vs="Muối hoà tan protein cơ (myosin) tạo mạng gel dai; nhiệt độ cao khi xay làm protein chín sớm, chả bở.",
 sl="xay cá ấm, máy nóng; cho nhiều bột để 'dai' (bị bở, mất vị cá)."),
K + "Canh chua miền Nam: nêm đủ vị chua – ngọt – mặn": dict(
 ad=["Dầm 40 g me với nước nóng, lọc lấy nước.", "Phi tỏi, xào 2 quả cà chua, đổ 1,5 lít nước dùng, đun sôi.", "Cho cá vào khi nước sôi; nêm nước me, 2 thìa đường, 2 thìa nước mắm – chua ngọt hài hoà, hơi trội chua.", "Cho dứa, đậu bắp, bạc hà, cà chua; sôi lại 1 phút.", "Tắt bếp mới cho giá, rau om, ngò gai; rắc tỏi phi."],
 sl="cho rau sớm (nhũn); nêm chua gắt không có ngọt cân."),
K + "Nấu canh chua không bị đắng, không tanh": dict(
 ad=["Khử tanh cá bằng muối, gừng, rửa sạch; bỏ màng đen bụng.", "Có thể chiên sơ cá trước để cá chắc, bớt tanh.", "Nấu nước dùng sôi rồi mới cho cá, không khuấy nhiều.", "Nêm me/sấu vừa đủ; không đun quá lâu sau khi có chua (me đun lâu có thể đắng).", "Rau cho cuối, tắt bếp ngay."],
 sl="cho cá vào nước lạnh rồi đun (tanh, nát); đun canh lâu sau khi đã có rau."),
K + "Nấu canh chua cá lóc miền Tây": dict(
 ad=["Cá lóc cắt khúc, làm sạch nhớt bằng muối và chanh (hoặc tro bếp), rửa lại.", "Nấu nước me: dầm me với nước nóng, lọc.", "Nước dùng sôi: cho cá, hớt bọt, cho nước me, dứa (thơm), cà chua.", "Nêm đường, nước mắm cân vị; cho bạc hà (dọc mùng), đậu bắp.", "Tắt bếp cho giá, ngò gai, rau om; ăn kèm nước mắm ớt."],
 sl="không làm sạch nhớt cá (tanh, nước canh đục)."),
K + "Nấu canh cá chua dọc mùng": dict(
 ad=["Dọc mùng tước vỏ, thái vát, bóp muối kỹ, rửa và vắt thật ráo (hết ngứa).", "Cá chiên sơ cho săn.", "Phi hành, xào cà chua nhừ, thêm nước, me hoặc sấu.", "Cho cá, nêm chua ngọt vừa ăn.", "Cho dọc mùng cuối cùng, sôi lại là tắt bếp; rắc thì là, hành."],
 sl="bóp dọc mùng sơ sài (ngứa họng); nấu dọc mùng lâu (nhũn)."),
K + "Nấu canh rau ngót, canh cua: không đậy nắp khi rau đã vào": dict(
 c="Rau xanh cho vào nồi canh khi nước đang sôi, không đậy nắp, chín là tắt bếp – canh xanh đẹp, rau giữ vị và chất. Đậy nắp làm axit trong rau đọng lại khiến rau ngả vàng.",
 ad=["Nấu nước dùng (thịt băm, tôm, cua) sôi trước.", "Rau ngót vò nhẹ cho dập (nhanh chín, ngọt nước).", "Cho rau khi nước sôi mạnh, không đậy nắp.", "Sôi lại 1–2 phút là tắt bếp.", "Nêm trước khi cho rau để không phải đun thêm."],
 vs="Axit hữu cơ trong rau bay hơi khi mở nắp; nếu đậy, axit đọng lại làm diệp lục chuyển thành màu vàng nâu.",
 sl="đậy nắp sau khi cho rau; đun canh rau lâu cho 'mềm'."),
K + "Canh cua rau đay": dict(
 ad=["Cua đồng rửa sạch, bóc mai lấy gạch riêng, giã thân cua với chút muối.", "Hoà nước, lọc qua rây 2–3 lần lấy nước cua.", "Đun lửa nhỏ, khuấy nhẹ theo một chiều đến khi gần sôi thì ngừng khuấy.", "Gạch cua đóng thành mảng nổi lên; cho rau đay, mồng tơi, mướp thái nhỏ.", "Nêm nhẹ, sôi lại là tắt; ăn với cà pháo."],
 sl="khuấy khi đã sôi (gạch vụn tan); đun lửa to làm trào."),
K + "Nấu canh bí đỏ ngọt": dict(
 ad=["Bí đỏ gọt vỏ, cắt miếng vừa.", "Phi hành tím, xào bí 1–2 phút với chút muối.", "Đổ nước dùng (xương, tôm, thịt băm) vừa ngập.", "Nấu 10–15 phút đến khi bí mềm (không nát).", "Nêm nhạt, rắc hành, ngò, tiêu."],
 sl="nấu bí quá lâu thành nhão; nêm đường (bí đã ngọt sẵn)."),
K + "Nấu canh rong biển": dict(
 c="Canh rong biển kiểu Hàn: rong biển khô ngâm nở, xào sơ với dầu mè rồi nấu cùng thịt bò hoặc đậu phụ, nêm nước tương – thanh, giàu chất xơ và iốt.",
 ad=["Ngâm 15 g rong biển khô 15–20 phút, rửa, cắt khúc vừa.", "Xào 100 g bò thái mỏng (hoặc đậu phụ) với 1 thìa dầu mè, tỏi.", "Cho rong biển xào thêm 1–2 phút.", "Đổ 1 lít nước, nấu lửa vừa 15–20 phút.", "Nêm nước tương, chút muối; nêm nhạt."],
 vs="Xào với dầu mè giúp rong biển và thịt dậy mùi; nấu lâu vừa phải để rong mềm mà không nhớt.",
 sl="dùng quá nhiều rong khô (nở rất to); người bệnh tuyến giáp ăn nhiều mà không hỏi bác sĩ."),
K + "Nấu súp gà ngô": dict(
 c="Súp gà ngô: nước dùng gà, ngô ngọt, gà xé sợi, sánh nhẹ bằng bột năng và vân trứng – dễ ăn cho trẻ nhỏ, người ốm, người già.",
 ad=["Luộc 300 g ức gà với gừng, xé sợi; giữ nước luộc làm nước dùng.", "Tách hạt 2 bắp ngô ngọt, nấu trong nước dùng 10 phút.", "Thêm gà xé, nấm, cà rốt băm (tuỳ thích).", "Pha 2 thìa bột năng với nước, đổ từ từ vừa khuấy đến khi sánh.", "Tắt lửa nhỏ, rưới 2 quả trứng đánh tan thành sợi mảnh, khuấy nhẹ; nêm, rắc hành, tiêu."],
 sl="đổ bột năng một lúc (vón cục); rưới trứng khi đang sôi mạnh (trứng vụn)."),
K + "Nấu lẩu Thái chua cay": dict(
 ad=["Ninh 1 kg xương gà/heo 1 giờ lấy nước dùng.", "Thêm 4 cây sả đập, 1 khúc riềng thái lát, 6–8 lá chanh xé, ớt; đun 10 phút.", "Nêm gói tom yum (hoặc 2 thìa sa tế, nước mắm, đường), thêm nấm, cà chua.", "Vắt nước cốt chanh khi tắt bếp/ngay trước khi ăn.", "Nhúng tôm, mực, nghêu, cá; rau muống, bắp chuối, nấm."],
 sl="cho chanh vào đun sôi lâu (đắng); nêm quá cay cho trẻ nhỏ, người đau dạ dày."),
}
