# -*- coding: utf-8 -*-
# Bài đặt ĐẦU mục Sức khoẻ: giảm cân bằng calo + đạm + đi bộ + nhịn ăn sáng; đỗ đen và đồ "bổ thận";
# lưng khoẻ nhờ cơ core; bài tập chân trên giường (hình minh hoạ tự vẽ trong ve_tap.py).
import importlib.util
from pathlib import Path

_s = importlib.util.spec_from_file_location("ve_tap", Path(__file__).resolve().parent / "ve_tap.py")
V = importlib.util.module_from_spec(_s)
_s.loader.exec_module(V)

C = "suckhoe"
G = "Giảm cân"

# ------------------------------------------------------------------ hình bài tập
LUNG = V.board("🧘 Bài lưng & core – 10–15 phút mỗi ngày, tập trên thảm", [
    V.card(1, "Nâng mông", "Glute bridge", V.ex("bridge0", "bridge1", [(72, 54, 16, 9, -30)], [((58, 66), (60, 44))]),
           "Nằm ngửa, co gối, bàn chân áp sàn. Siết mông, đẩy hông lên đến khi vai – hông – gối thành đường thẳng, giữ 2–3 giây rồi hạ từ từ.",
           "10–15 lần × 2–3 hiệp", "Đừng ưỡn lưng quá cao – lực phải nằm ở mông, không ở thắt lưng."),
    V.card(2, "Con rắn (rắn hổ mang nhẹ)", "Cobra / McKenzie", V.ex("cobra0", "cobra1", [(64, 63, 14, 6, 0)], [((52, 60), (50, 40))]),
           "Nằm sấp, hai bàn tay đặt dưới vai. Thả lỏng lưng và mông, dùng tay đẩy ngực lên, hông vẫn dính sàn. Giữ 2 giây, hạ xuống.",
           "8–10 lần, 1–2 lượt/ngày", "Đau lan xuống chân xa hơn thì DỪNG. Người hẹp ống sống, trượt đốt sống: hỏi bác sĩ trước."),
    V.card(3, "Chim – chó", "Bird dog", V.ex("birddog0", "birddog1", [(76, 42, 14, 7, 0)], [((60, 28), (16, 28)), ((96, 30), (128, 28))]),
           "Bò 4 chân, lưng phẳng như mặt bàn. Duỗi tay phải ra trước và chân trái ra sau cùng lúc, giữ 5–8 giây, đổi bên.",
           "6–8 lần mỗi bên", "Không xoay hông, không ưỡn lưng – tưởng tượng có cốc nước đặt trên lưng."),
    V.card(4, "Bọ chết", "Dead bug", V.ex("deadbug0", "deadbug1", [(64, 62, 16, 6, 0)], [((38, 26), (14, 48)), ((114, 36), (136, 56))]),
           "Nằm ngửa, tay giơ thẳng lên trần, gối co 90 độ. Ép thắt lưng xuống sàn, hạ tay và chân đối bên ra xa, rồi thu về.",
           "8–10 lần mỗi bên", "Thắt lưng bật khỏi sàn là hạ quá thấp – chỉ hạ đến chỗ còn giữ được lưng."),
    V.card(5, "Plank cẳng tay", "Forearm plank", V.ex("plank", hl=[(60, 56, 16, 6, 0)]),
           "Chống cẳng tay, khuỷu ngay dưới vai, người thẳng một đường từ đầu đến gót. Siết bụng và mông, thở đều.",
           "20–40 giây × 2–3 lần", "Võng hông hoặc chổng mông là sai – mới tập thì chống gối."),
    V.card(6, "Ôm gối vào ngực", "Knee to chest", V.ex("k2c0", "k2c1", [(68, 66, 14, 6, 0)], [((104, 52), (82, 34))]),
           "Nằm ngửa, ôm hai gối kéo nhẹ về ngực đến khi thấy thắt lưng giãn ra. Thở chậm.",
           "Giữ 20–30 giây × 2 lần", "Kéo nhẹ nhàng, không giật."),
    V.card(7, "Tư thế em bé", "Child's pose", V.ex("child", hl=[(84, 54, 14, 6, -15)]),
           "Quỳ, ngồi lùi mông về gót, gập người, duỗi tay ra trước, trán chạm sàn. Thả lỏng lưng và hông.",
           "Giữ 20–30 giây", "Đau gối thì kê gối mềm dưới đầu gối."),
], "Thứ tự gợi ý: 1 → 2 → 3 → 4 → 5 (làm khoẻ), rồi 6 → 7 (giãn). Tập đều mỗi ngày quan trọng hơn tập nặng.")

CHAN = V.board("🛏️ Bài chân tập ngay trên giường – 7–10 phút mỗi sáng", [
    V.card(1, "Gập – duỗi cổ chân", "Ankle pumps", V.ex("ankle0", "ankle1", [(118, 65, 13, 5, 0)], [((143, 54), (145, 66))], "bed"),
           "Nằm ngửa, chân duỗi. Kéo mũi chân về phía mặt hết cỡ rồi đạp ra xa hết cỡ, nhịp đều.",
           "20–30 lần, mỗi sáng", "Rất tốt cho người ít đi lại, sau ốm, sau ngồi xe lâu – giúp máu ở bắp chân lưu thông."),
    V.card(2, "Trượt gót", "Heel slides", V.ex("heel0", "heel1", [(96, 54, 14, 6, -40)], [((138, 62), (118, 62))], "bed"),
           "Nằm ngửa, trượt gót chân về phía mông cho gối co lại, rồi trượt ra duỗi thẳng. Làm chậm.",
           "10–15 lần mỗi chân", "Làm khớp gối, khớp háng mềm ra trước khi xuống giường."),
    V.card(3, "Nâng chân thẳng", "Straight leg raise", V.ex("slr0", "slr1", [(90, 58, 13, 6, -35)], [((128, 58), (124, 36))], "bed"),
           "Chân kia co gối. Siết cơ đùi trước của chân thẳng, nhấc lên cao bằng gối chân co, giữ 2 giây, hạ chậm.",
           "10–12 lần mỗi chân", "Cơ đùi trước khoẻ giúp đỡ gối, đứng lên ngồi xuống vững hơn."),
    V.card(4, "Nằm nghiêng nâng chân", "Side-lying leg raise", V.ex("side0", "side1", [(80, 61, 10, 7, 0)], [((132, 58), (128, 42))], "bed"),
           "Nằm nghiêng, chân dưới hơi co cho vững. Chân trên duỗi thẳng, nâng lên khoảng 30–40 cm rồi hạ chậm.",
           "10–15 lần mỗi bên", "Mũi chân hướng ra trước, không xoay lên trần – tập cơ mông bên giữ thăng bằng, chống ngã."),
    V.card(5, "Con sò", "Clamshell", V.ex("clam0", "clam1", [(80, 61, 10, 7, 0)], [((110, 56), (100, 38))], "bed"),
           "Nằm nghiêng, hai gối co, hai bàn chân chạm nhau. Giữ chân dính nhau, mở gối trên lên như vỏ sò mở, rồi khép lại.",
           "12–15 lần mỗi bên", "Không để hông lật ra sau – chỉ có gối chuyển động."),
], "Tập xong 5 bài này rồi mới ngồi dậy. Thêm bài Nâng mông (ở bài lưng) là đủ một bộ chân – mông – lưng hoàn chỉnh.")

ENTRIES = [
dict(cat=C, sub=G, dau=True, t="Công thức giảm cân cho người trung niên: biết calo + ăn đủ đạm + đi 10.000 bước + nhịn ăn sáng nếu cần",
 c="Cân nặng lên hay xuống do một phép tính: calo ăn vào so với calo cơ thể đốt đi. Cách dễ làm và bền nhất cho người trung niên gồm 4 việc: (1) biết mình ăn bao nhiêu calo mỗi ngày và nhìn hàm lượng calo để điều chỉnh; (2) bữa chính ưu tiên đạm nạc như trứng, thịt bò, cá – ít calo hơn đồ nhiều mỡ mà no lâu, giữ được cơ; (3) đi bộ khoảng 10.000 bước mỗi ngày để đốt thêm calo và cơ thể săn chắc; (4) muốn giảm nhiều thì bỏ bữa sáng, ăn trong khung khoảng 8 tiếng. Trẻ em đang lớn thì KHÔNG áp dụng – phải ăn đủ 3 bữa.",
 ad=["Cân vào cùng một giờ buổi sáng, 2–3 lần/tuần, ghi lại – nhìn xu hướng cả tháng, đừng nhìn từng ngày.", "Ước lượng calo mình cần: người trung niên ít vận động khoảng 25–28 kcal cho mỗi kg cân nặng/ngày; muốn giảm thì ăn bớt khoảng 500 kcal so với mức đó.", "Bữa trưa: 2–3 quả trứng hoặc 100–150 g thịt bò nạc/cá/ức gà + 2 bát rau + nửa đến 1 bát cơm.", "Bỏ trước những thứ nhiều calo mà không no: nước ngọt, trà sữa, đồ chiên, mỡ, bánh kẹo.", "Đi bộ cộng dồn cả ngày tới 8.000–10.000 bước; tăng dần, mỗi tuần thêm khoảng 1.000 bước.", "Muốn giảm nhanh hơn: bỏ bữa sáng, ăn từ trưa đến tối (ví dụ 11h30–19h30), buổi sáng chỉ uống nước, trà, cà phê không đường.", "Thêm 10–15 phút bài tập lưng, chân (bài ở dưới) để cơ chắc lên, không chỉ sụt cân."],
 vs="Mỗi kg mỡ chứa khoảng 7.700 kcal; ăn hụt khoảng 500 kcal/ngày thì giảm được chừng 0,5 kg/tuần mà không đói lả. Đạm làm no lâu và giữ cơ, đi bộ đốt thêm calo, nhịn ăn sáng giúp tự nhiên ăn ít đi một bữa – bốn việc đỡ nhau nên dễ duy trì lâu.",
 sl="chỉ nhịn ăn mà không để ý ăn gì nên bữa trưa ăn bù gấp đôi; ăn kiêng cắt cả đạm nên mất cơ, người nhão và dễ lên cân lại; bắt trẻ con nhịn ăn theo người lớn.",
 ng="Viện Dinh dưỡng Quốc gia – Bảng thành phần thực phẩm Việt Nam; WHO – Healthy diet; Hall và cộng sự (Lancet 2011) về cân bằng năng lượng",
 nn="Tuổi trung niên cơ bắp giảm dần nên cơ thể đốt ít calo hơn, trong khi thói quen ăn vẫn như thời trẻ, lại ngồi nhiều. Mỗi ngày dư vài trăm calo – một cốc trà sữa, vài miếng ba chỉ – sau vài năm thành 5–10 kg. Nhiều người giảm cân bằng cách nhịn bừa, cắt cả thịt cá, nên đói, mất cơ, mệt rồi bỏ cuộc và lên cân lại.",
 cc="(Minh họa) Anh Tuấn 48 tuổi, nặng 82 kg, bụng to, thử nhịn ăn tối nhiều lần đều thất bại vì đêm đói không ngủ được. Lần này anh làm theo 4 việc: bỏ bữa sáng (chỉ uống cà phê đen), trưa ăn 3 quả trứng hoặc một đĩa bò xào rau với nửa bát cơm, tối ăn cá với rau, bỏ hẳn nước ngọt. Sáng và chiều anh đi bộ, mỗi ngày gần 10.000 bước. Ba tháng sau anh còn 74 kg, vòng bụng giảm 8 cm, mà không thấy đói khổ như các lần trước.",
 vis=dict(tb=dict(t="🗓️ Một ngày mẫu (người trung niên muốn giảm cân)", h=["Giờ", "Làm gì", "Vì sao"], r=[
     ["6h00", "Uống 1–2 cốc nước, đi bộ 30–40 phút (4.000–5.000 bước)", "Đốt calo, tỉnh táo; chưa ăn nên đốt mỡ dễ hơn"],
     ["Sáng", "Không ăn; chỉ nước, trà, cà phê không đường", "Bớt hẳn một bữa – thường 300–500 kcal"],
     ["11h30–12h", "2–3 trứng hoặc 100–150 g bò nạc/cá + nhiều rau + ít cơm", "Đạm no lâu, giữ cơ; rau thêm chất xơ"],
     ["Chiều", "Đứng dậy đi lại mỗi giờ; 10 phút bài lưng – chân", "Cộng thêm bước, cơ chắc lên"],
     ["18h30–19h30", "Bữa tối nhẹ: cá, đậu phụ, rau, ít cơm; sau đó không ăn nữa", "Đóng khung ăn ~8 tiếng"],
     ["Sau ăn tối", "Đi bộ 20–30 phút", "Hạ đường huyết sau ăn, đủ 10.000 bước"]],
     note="Trẻ em, phụ nữ có thai, cho con bú, người tiểu đường đang dùng thuốc hạ đường huyết không áp dụng phần nhịn ăn sáng."),
     ch=[("Biết calo", "biết mình ăn bao nhiêu → mới chỉnh được"), ("Đủ đạm", "no lâu, giữ cơ, không ăn vặt"), ("Đi bộ 10.000 bước", "đốt thêm 300–400 kcal, người săn chắc"), ("Nhịn ăn sáng (nếu cần)", "bớt một bữa, dễ ăn hụt calo"), ("Kết quả", "giảm 0,5–1 kg/tuần, bền, không mất cơ")], ch_t="🔗 Bốn việc đỡ nhau")),

dict(cat=C, sub=G, dau=True, t="Quan tâm lượng calo ăn mỗi ngày: nhìn hàm lượng calo để điều chỉnh cân nặng",
 c="Không cần đếm từng calo cả đời, nhưng cần biết 'giá calo' của những món mình hay ăn. Có những món nhỏ mà calo rất cao (trà sữa, đồ chiên, thịt mỡ, dầu ăn) và những món ăn được nhiều mà calo thấp (rau, trứng luộc, thịt nạc, cá). Biết được bảng này thì chỉ cần đổi món là cân tự xuống, không phải nhịn đói.",
 ad=["Ghi lại mọi thứ ăn uống trong 3–7 ngày (ứng dụng điện thoại hoặc sổ) để biết mình đang ăn khoảng bao nhiêu calo.", "Đọc nhãn: nhìn 'Năng lượng (kcal)' và lượng cho một khẩu phần; nhân với số khẩu phần mình thật sự ăn.", "Đổi món calo cao sang món tương tự calo thấp: ba chỉ → bò nạc; chiên → luộc, hấp; trà sữa → trà không đường.", "Đong dầu bằng thìa: mỗi thìa canh dầu khoảng 120 kcal – xào ít dầu tiết kiệm được hàng trăm calo/ngày.", "Cân 2–3 lần/tuần: 2 tuần không giảm thì bớt thêm khoảng 200 kcal hoặc thêm 2.000 bước/ngày.", "Không ăn dưới khoảng 1.200 kcal (nữ) hoặc 1.500 kcal (nam) mỗi ngày nếu không có bác sĩ theo dõi."],
 vs="Cơ thể không phân biệt calo từ đâu khi tính cân bằng năng lượng: ăn vào nhiều hơn đốt đi thì tích mỡ, ít hơn thì lấy mỡ ra dùng. Nhìn được calo thì kiểm soát được cân nặng, thay vì đoán mò.",
 sl="nghĩ 'ăn ít mà vẫn béo' trong khi không tính đồ uống, dầu mỡ, ăn vặt; tin đồ 'healthy' như hạt, bơ, nước ép là ăn bao nhiêu cũng được; nhịn quá đà dưới mức tối thiểu rồi ăn bù.",
 ng="Viện Dinh dưỡng Quốc gia – Bảng thành phần thực phẩm Việt Nam (số liệu trên 100 g phần ăn được); Hall và cộng sự (Lancet 2011)",
 nn="Calo 'ẩn' nằm ở dầu mỡ, đường trong đồ uống và đồ ăn vặt – ăn vào không thấy no nhưng calo rất cao. Người ta thường nhớ bữa chính mà quên các thứ này, nên tưởng mình ăn ít.",
 cc="(Minh họa) Chị Lan kêu 'ngày chỉ ăn hai bữa mà vẫn tăng cân'. Ghi lại 5 ngày mới thấy: mỗi chiều một cốc trà sữa (~400 kcal), cà phê sữa buổi sáng (~180 kcal), rau muống xào 2–3 thìa dầu (~300 kcal). Chỉ đổi sang trà không đường, cà phê ít sữa, rau luộc – cắt được gần 800 kcal/ngày – hai tháng chị giảm 4 kg mà ăn vẫn no.",
 vis=dict(tb=dict(t="🍽️ Calo của món hay ăn (ước lượng)", h=["Món", "Khẩu phần", "Khoảng kcal"], r=[
     ["Cơm trắng", "1 bát (~150 g cơm chín)", "200"], ["Trứng gà luộc", "1 quả", "80"], ["Thịt bò nạc (sống)", "100 g", "120"],
     ["Thịt lợn ba chỉ", "100 g", "260"], ["Thịt lợn mỡ", "100 g", "390"], ["Ức gà bỏ da", "100 g", "120"], ["Đậu phụ", "100 g", "95"],
     ["Rau luộc", "1 bát đầy", "30"], ["Dầu ăn", "1 thìa canh (15 ml)", "120"], ["Phở bò", "1 bát", "400–500"],
     ["Bánh mì thịt", "1 ổ", "400–450"], ["Trà sữa trân châu", "1 cốc vừa", "350–500"], ["Nước ngọt có ga", "1 lon 330 ml", "140"], ["Cà phê sữa đá", "1 cốc", "150–200"]],
     note="Số làm tròn, thay đổi theo cách nấu và khẩu phần – dùng để so sánh, không cần chính xác tuyệt đối."),
     bar=dict(t="📊 Cùng 100 g thịt, calo chênh nhau rất xa", u=" kcal", d=[("Thịt lợn mỡ", 394, "#c8102e"), ("Thịt lợn ba chỉ", 260, "#e0a100"), ("Trứng gà", 166, "#1d6fb8"), ("Ức gà", 120, "#0f766e"), ("Thịt bò nạc", 118, "#0f766e")], note="Theo Bảng thành phần thực phẩm Việt Nam, trên 100 g phần ăn được, chưa chế biến."))),

dict(cat=C, sub=G, dau=True, t="Không ăn đủ đạm thì khó giảm cân: trứng, thịt bò nạc ít calo hơn đồ nhiều mỡ, no lâu, giữ cơ",
 c="Giảm cân mà cắt luôn thịt cá trứng thì cân có xuống lúc đầu, nhưng mất cả cơ chứ không chỉ mỡ: người nhão, mệt, đói cồn cào, ăn vặt và lên cân lại – nên nhiều người nói 'không ăn đạm không giảm được cân'. Đạm nạc như trứng, thịt bò nạc, cá, ức gà, đậu phụ cho nhiều đạm trên mỗi calo, no lâu hơn tinh bột và mỡ, lại giữ được cơ bắp – thứ giúp cơ thể đốt calo.",
 ad=["Mức đạm khi giảm cân: khoảng 1,2–1,6 g đạm cho mỗi kg cân nặng/ngày (người 70 kg ≈ 85–110 g đạm).", "Mỗi bữa chính có một phần đạm cỡ lòng bàn tay: 2–3 quả trứng, hoặc 100–150 g bò nạc, cá, ức gà, hoặc 200 g đậu phụ.", "Ăn đạm và rau trước, cơm sau – no sớm, ăn ít cơm hơn.", "Chọn phần nạc, bỏ da, bỏ mỡ; luộc, hấp, áp chảo ít dầu thay cho chiên.", "Trứng: người khoẻ ăn 1–2 quả/ngày là ổn; người mỡ máu cao, tiểu đường hỏi bác sĩ về số lượng.", "Người bệnh thận mạn: KHÔNG tự tăng đạm – phải theo mức bác sĩ cho."],
 vs="Cơ thể tốn 20–30% năng lượng của đạm chỉ để tiêu hoá nó (tinh bột 5–10%, mỡ 0–3%). Đạm làm tăng các hormone báo no và giữ cơ khi ăn hụt calo – cơ còn thì cơ thể vẫn đốt nhiều năng lượng, không bị chững cân.",
 sl="giảm cân bằng cách chỉ ăn rau và hoa quả; ăn đạm nhưng chọn ba chỉ, chân giò, đồ chiên nên calo vẫn cao; ăn quá nhiều đạm một lúc trong khi bỏ rau, uống ít nước.",
 ng="Leidy và cộng sự (Am J Clin Nutr 2015) – vai trò của đạm trong giảm cân; Hiệp hội Dinh dưỡng Thể thao Quốc tế (ISSN 2017); Bảng thành phần thực phẩm Việt Nam",
 nn="Khi ăn hụt calo, cơ thể lấy năng lượng từ cả mỡ lẫn cơ. Nếu thiếu đạm, nó 'phá' cơ nhiều hơn. Mất cơ thì tốc độ đốt calo giảm, người đói hơn – nên càng nhịn càng khó giảm, bỏ ăn kiêng là lên cân rất nhanh.",
 cc="(Minh họa) Cô Mai 52 tuổi ăn kiêng bằng rau luộc và khoai lang suốt hai tháng: giảm 5 kg nhưng mặt hốc hác, leo cầu thang mỏi chân, tối đói không ngủ được. Sau đó cô ăn lại trứng, cá, thịt bò nạc mỗi bữa, cơm ít đi, kèm đi bộ. Cân giảm chậm hơn nhưng đều, người săn lại, không còn đói vặt.",
 vis=dict(bar=dict(t="🥚 Mỗi 100 kcal ăn vào được bao nhiêu gam đạm?", u=" g", d=[("Ức gà", 19, "#0f766e"), ("Thịt bò nạc", 18, "#0f766e"), ("Đậu phụ", 11, "#1d6fb8"), ("Trứng gà", 9, "#1d6fb8"), ("Thịt lợn ba chỉ", 6, "#e0a100"), ("Thịt lợn mỡ", 4, "#c8102e")], note="Tính từ Bảng thành phần thực phẩm Việt Nam. Cột càng dài: càng nhiều đạm, càng ít calo thừa – càng hợp khi giảm cân."),
     wl=(["Trứng luộc, ốp ít dầu", "Thịt bò nạc xào rau, luộc", "Cá hấp, cá kho ít mỡ", "Ức gà, đậu phụ, sữa chua không đường"], ["Ba chỉ, chân giò, da gà, lòng", "Đồ chiên rán, xúc xích, chả", "Giảm cân bằng rau và khoai suốt nhiều tuần", "Tự ăn rất nhiều đạm khi có bệnh thận"]), wl_t="⚖️ Đạm nên chọn – nên tránh")),

dict(cat=C, sub=G, dau=True, t="Đi bộ 10.000 bước mỗi ngày để đốt calo và cho cơ thể săn chắc",
 c="Để khoẻ tim mạch, sống lâu, 7.000–8.000 bước/ngày đã được nhiều lợi ích. Nhưng muốn giảm cân và người gọn lại thì 10.000 bước là mục tiêu tốt: khoảng 7–8 km, đốt thêm chừng 300–400 kcal tuỳ cân nặng và tốc độ. Đi bộ không làm đau khớp như chạy, ai cũng làm được, cộng dồn trong ngày cũng tính.",
 ad=["Xem số bước trung bình 1 tuần trên điện thoại để biết mình đang ở đâu.", "Mỗi tuần thêm khoảng 1.000 bước/ngày cho đến 10.000 – đừng nhảy vọt ngay.", "Chia nhỏ: 30–40 phút buổi sáng, 15–20 phút sau bữa trưa, 20–30 phút sau bữa tối.", "Đi nhanh đến mức nói chuyện được nhưng không hát được.", "Đi bộ chỉ đốt calo; muốn săn chắc thật thì ăn đủ đạm và thêm bài lưng, chân ở dưới.", "Đau gối: giày êm, đi đường bằng phẳng, tăng chậm; đau nhiều thì đi khám."],
 vs="Đi bộ dùng các cơ lớn ở chân, mông, lưng – đốt năng lượng đều đặn mà ít gây đói như tập nặng. Đi sau ăn giúp hạ đường huyết. Cộng với ăn đủ đạm, cơ được dùng và giữ lại, nên người săn chứ không nhão.",
 sl="đi rất ít nhưng ăn thưởng một cốc trà sữa (bằng cả 10.000 bước); đi chậm như dạo phố rồi nghĩ đã tập đủ; tăng từ 3.000 lên 15.000 bước ngay tuần đầu rồi đau gối, bỏ cuộc.",
 ng="Paluch và cộng sự (Lancet Public Health 2022) – số bước và tử vong; WHO 2020 – khuyến nghị vận động; Buffey và cộng sự 2022 – đi bộ sau ăn",
 nn="Người trung niên ngồi văn phòng, đi xe máy thường chỉ đi 3.000–4.000 bước/ngày – cơ ít được dùng, calo đốt ít, mỡ bụng tích dần. Không phải thiếu thời gian, mà vì không có mục tiêu cụ thể để đo.",
 cc="(Minh họa) Chú Bình 55 tuổi cài đếm bước, thấy mỗi ngày chỉ có 3.500 bước. Chú tăng dần: gửi xe xa cơ quan hơn, sau cơm trưa đi một vòng, tối đi với vợ quanh hồ. Sau 2 tháng chú đều đặn 10.000 bước, kèm bỏ nước ngọt – giảm 5 kg, đường huyết đói từ 6,4 về 5,6.",
 vis=dict(bar=dict(t="🚶 Số bước và lượng calo đốt thêm (người ~65 kg, đi vừa nhanh)", u=" kcal", d=[("4.000 bước", 140, "#6b7280"), ("7.000 bước", 250, "#1d6fb8"), ("10.000 bước", 350, "#0f766e"), ("1 cốc trà sữa", 400, "#c8102e")], note="Ước lượng; người nặng hơn và đi nhanh hơn đốt nhiều hơn. So sánh: một cốc trà sữa có thể xoá hết 10.000 bước."),
     ch=[("Tuần 1", "đo mức hiện tại"), ("Tuần 2–4", "+1.000 bước/ngày mỗi tuần"), ("Tuần 5–8", "đạt 8.000–10.000, chia 2–3 lần trong ngày"), ("Duy trì", "kèm ăn đủ đạm + bài lưng, chân")], ch_t="🔄 Lộ trình lên 10.000 bước")),

dict(cat=C, sub=G, dau=True, t="Nhịn ăn sáng cho người trung niên muốn giảm nhiều – trẻ em đang lớn phải ăn đủ",
 c="Bỏ bữa sáng, ăn trong khung khoảng 8 tiếng (ví dụ 11h30–19h30) là một cách dễ để ăn ít đi mà không phải đếm calo từng bữa. Nghiên cứu cho thấy nó hiệu quả vì làm mình ăn ít đi, không phải phép màu: nếu bữa trưa ăn bù gấp đôi thì vẫn không giảm. Cách này hợp người lớn khoẻ muốn giảm nhiều; trẻ em, tuổi dậy thì thì không – các em cần ăn đủ 3 bữa để lớn và học.",
 ad=["Buổi sáng: nước lọc, trà, cà phê đen hoặc ít sữa – không đường, không bánh.", "Bữa đầu tiên (trưa) phải có đạm + rau, ăn vừa no – không ăn bù.", "Bắt đầu nhẹ: nhịn 12 tiếng (20h–8h), rồi 14, rồi 16 tiếng trong vài tuần.", "Chóng mặt, run tay, vã mồ hôi, đau dạ dày thì ăn ngay và dừng cách này.", "Không áp dụng: trẻ em, tuổi dậy thì, phụ nữ có thai, cho con bú, người tiểu đường đang dùng insulin hoặc thuốc hạ đường huyết, người đau dạ dày nặng, người từng rối loạn ăn uống, người già gầy yếu.", "Với trẻ thừa cân: không bắt nhịn – bớt nước ngọt, đồ ăn vặt, chiên rán; tăng vận động; hỏi bác sĩ nhi."],
 vs="Bỏ một bữa thường bớt được 300–500 kcal/ngày. Thời gian dài không ăn giúp insulin xuống thấp, cơ thể quen dùng mỡ dự trữ. Nhưng thử nghiệm lớn (NEJM 2022) cho thấy khi cùng lượng calo thì kết quả gần như nhau – điểm mấu chốt vẫn là tổng calo.",
 sl="nhịn sáng nhưng uống cà phê sữa, trà sữa; trưa ăn bù gấp đôi; cả nhà cùng nhịn, kể cả con nhỏ; người tiểu đường đang tiêm insulin tự bỏ bữa dẫn tới hạ đường huyết.",
 ng="Liu và cộng sự (N Engl J Med 2022) – ăn giới hạn thời gian; Hội Tiểu đường Hoa Kỳ – cảnh báo hạ đường huyết; Viện Dinh dưỡng Quốc gia – dinh dưỡng trẻ em",
 nn="Người lớn thường ăn sáng theo thói quen chứ không phải vì đói, lại hay chọn bánh mì, xôi, phở – nhiều tinh bột và mỡ. Bỏ bữa này là cách bớt calo đơn giản. Trẻ em thì khác: cơ thể đang xây xương, cơ, não – thiếu ăn sáng thì học kém tập trung và chậm lớn.",
 cc="(Minh họa) Nhà anh Hùng cùng 'nhịn ăn sáng giảm cân'. Anh giảm 6 kg trong 3 tháng, khoẻ hơn. Nhưng con gái 13 tuổi bắt chước bố, nhịn sáng đi học, mấy tuần sau hay chóng mặt giờ thể dục, điểm kém đi. Bác sĩ khuyên: con đang lớn phải ăn sáng đủ, muốn bớt cân thì bỏ trà sữa, bánh kẹo và tăng vận động.",
 vis=dict(wl=(["Người lớn khoẻ, thừa cân, muốn giảm nhiều", "Người hay ăn sáng theo thói quen, không thật đói", "Người kiểm soát được bữa trưa, không ăn bù"], ["Trẻ em, tuổi dậy thì", "Phụ nữ có thai, cho con bú", "Người tiểu đường dùng insulin/thuốc hạ đường huyết", "Đau dạ dày nặng, từng rối loạn ăn uống, người già gầy yếu"]), wl_t="⚖️ Ai hợp – ai KHÔNG nên nhịn ăn sáng")),

dict(cat=C, sub="Ăn uống", dau=True, t="Đỗ đen xanh lòng tốt cho thận, cho tóc – nhưng đồ 'bổ thận' ăn quá nhiều lại không tốt",
 c="Đỗ đen xanh lòng được Đông y coi là 'bổ thận, đen tóc'. Về dinh dưỡng, nó nhiều đạm thực vật, chất xơ, sắt, kẽm, folate và chất chống oxy hoá ở vỏ đen – đều có lợi cho máu, tóc, đường ruột. Nhưng 'bổ' không có nghĩa ăn càng nhiều càng tốt: đỗ đen nhiều kali và phốt pho – người suy thận ăn nhiều lại hại; các món 'bổ thận' khác như cật, hàu, ốc nhiều đạm và purin – ăn nhiều dễ gout, mỡ máu. Thận khoẻ nhất nhờ uống đủ nước, ăn nhạt, giữ huyết áp, đường huyết tốt.",
 ad=["Ăn đỗ đen 2–3 lần/tuần: cháo, chè ít đường, nấu cùng cơm, hầm xương – mỗi lần khoảng 1 bát.", "Nước đỗ đen rang: 1–2 cốc/ngày là đủ, không uống thay hoàn toàn nước lọc.", "Ngâm đỗ 6–8 tiếng rồi nấu kỹ cho bớt đầy hơi.", "Người suy thận, phải lọc máu: hỏi bác sĩ trước khi ăn nhiều đỗ, rau, trái cây nhiều kali.", "Người gout, axit uric cao: hạn chế cật, lòng, hàu, ốc, nội tạng – dù được gọi là 'bổ thận'.", "Không dùng thuốc 'bổ thận tráng dương' không rõ nguồn gốc – có thể chứa chất gây hại gan, thận.", "Muốn tóc khoẻ: ăn đủ đạm, sắt, kẽm (trứng, thịt bò, đỗ), ngủ đủ; rụng tóc nhiều bất thường thì đi khám."],
 vs="Tóc cấu tạo chủ yếu từ đạm, cần sắt và kẽm để mọc – đỗ đen có đủ. Nhưng thận yếu thì không thải được kali, phốt pho dư; nhiều purin thì tăng axit uric. Cái gì cũng có liều: đủ thì bổ, quá thì thành gánh nặng cho chính quả thận.",
 sl="uống nước đỗ đen rang cả ngày thay nước lọc; người suy thận nghe 'bổ thận' nên ăn thật nhiều; nhậu cật, hàu, ốc liên tục 'cho khoẻ thận' rồi lên cơn gout; tin thuốc bổ thận quảng cáo trên mạng.",
 ng="Viện Dinh dưỡng Quốc gia – Bảng thành phần thực phẩm Việt Nam (đậu đen: ~325 kcal, ~24 g đạm/100 g hạt khô); Hội Thận học Quốc gia Hoa Kỳ (NKF) – kali, phốt pho; Hội Thấp khớp học Hoa Kỳ – gout",
 nn="Người Việt hay nghĩ 'bổ' theo kiểu càng nhiều càng tốt, lại hay tin món ăn có màu đen, hình giống quả thận thì bổ thận. Thận thật ra là cái lọc: ăn nhiều chất gì thì thận phải lọc chất đó – ăn quá nhiều đồ 'bổ' là bắt thận làm việc thêm.",
 cc="(Minh họa) Bác Toàn 65 tuổi, suy thận nhẹ, nghe nói đỗ đen bổ thận nên ngày nào cũng uống 2 lít nước đỗ đen rang và ăn chè đỗ đen. Đi xét nghiệm định kỳ, kali máu tăng cao, bác sĩ phải cho dừng ngay. Còn con trai bác khoẻ mạnh, ăn đỗ đen 2–3 bữa/tuần, thấy tóc đỡ khô xơ – cùng một món, nhưng 'bổ' hay 'hại' tuỳ người và tuỳ liều.",
 vis=dict(tb=dict(t="🫘 Đỗ đen và đồ 'bổ thận': lợi gì – hại khi nào", h=["Món", "Có lợi", "Ăn nhiều thì sao", "Ai cẩn thận"], r=[
     ["Đỗ đen xanh lòng", "Đạm thực vật, chất xơ, sắt, kẽm, chống oxy hoá – tốt cho máu, tóc, ruột", "Đầy hơi; nhiều kali, phốt pho", "Người suy thận, lọc máu"],
     ["Nước đỗ đen rang", "Mát, dễ uống, ít calo", "Uống thay nước lọc cả ngày – mất cân bằng", "Người suy thận"],
     ["Cật lợn, bầu dục, nội tạng", "Nhiều đạm, sắt, B12", "Nhiều purin, cholesterol → gout, mỡ máu", "Người gout, mỡ máu cao"],
     ["Hàu, ốc", "Nhiều kẽm, đạm", "Nhiều purin; ăn sống dễ nhiễm khuẩn", "Người gout, người miễn dịch yếu"],
     ["Thuốc 'bổ thận' không rõ nguồn", "Không chứng minh", "Có thể chứa chất hại gan, thận", "Tất cả mọi người"]]),
     wl=(["Uống đủ nước, nước tiểu vàng nhạt", "Ăn nhạt (ít muối)", "Giữ huyết áp, đường huyết ổn", "Đỗ đen 2–3 bữa/tuần"], ["Lạm dụng thuốc giảm đau (ibuprofen...)", "Thuốc bổ không rõ nguồn gốc", "Nhậu nhiều, ăn mặn", "Ăn 'đồ bổ thận' thật nhiều mỗi ngày"]), wl_t="⚖️ Thật sự giữ thận khoẻ")),

dict(cat=C, sub="Lưng khoẻ", dau=True, t="Lưng khoẻ nhờ cơ core khoẻ: nâng mông, con rắn, chim – chó giúp bảo vệ đĩa đệm, hết đau lưng",
 c="Cột sống giống cột buồm, các cơ bụng, lưng, mông quanh nó (cơ core) như dây néo. Dây néo yếu thì đĩa đệm và dây chằng phải gánh hết – ngồi lâu, bê vác là đau. Tập cho cơ core khoẻ, nhất là nâng mông, con rắn, chim – chó, bọ chết, plank, mỗi ngày 10–15 phút, giúp lưng vững, đĩa đệm bớt chịu lực, giảm đau lưng tái đi tái lại.",
 ad=["Tập mỗi ngày 10–15 phút theo bảng hình bên dưới: 5 bài làm khoẻ, 2 bài giãn.", "Bắt đầu số lần ít, làm chậm, đúng tư thế; tăng dần sau 1–2 tuần.", "Con rắn: đau lan xuống chân giảm hoặc thu về giữa lưng là tốt; đau lan xa xuống chân hơn thì dừng.", "Người đã có thoát vị đĩa đệm: tránh gập bụng kiểu sit-up, xoay người cầm tạ (Russian twist), cúi gập bê nặng.", "Bê đồ: ngồi xổm, giữ lưng thẳng, ôm đồ sát người – dùng chân đứng lên.", "Ngồi làm việc: mỗi 30–45 phút đứng dậy đi lại 2–3 phút.", "Đi khám ngay nếu: tê vùng mông, bẹn; rối loạn đi tiểu, đại tiện; yếu chân; sốt; sụt cân; đau sau ngã."],
 vs="Cơ core khoẻ giữ cột sống thẳng hàng, chia lực ra khắp thân người thay vì dồn vào một đĩa đệm. Các hướng dẫn điều trị đau lưng (NICE) đều đặt tập luyện lên hàng đầu; bài 'Big 3' của GS Stuart McGill (bọ chết/gập nhẹ, plank nghiêng, chim – chó) làm cơ khoẻ mà ít đè ép đĩa đệm.",
 sl="đau lưng thì nằm im cả tuần; tập gập bụng sit-up thật nhiều cho 'bụng khoẻ' trong khi động tác này ép đĩa đệm; tập ưỡn lưng mạnh khi bị hẹp ống sống; chỉ xoa bóp, dán cao mà không tập.",
 ng="NICE NG59 – Đau thắt lưng và đau thần kinh toạ; Stuart McGill – Back Mechanic; phương pháp McKenzie (MDT)",
 nn="Ngồi nhiều làm cơ mông, cơ bụng sâu 'ngủ quên', cơ gập hông co rút; lưng dưới phải gồng thay. Lâu ngày đĩa đệm chịu lực lệch, dễ phồng, thoát vị. Đau xong lại sợ vận động nên cơ càng yếu – vòng luẩn quẩn.",
 cc="(Minh họa) Anh Đức, kế toán 45 tuổi, năm nào cũng 2–3 đợt đau lưng phải nghỉ làm, chụp ra phồng đĩa đệm L4–L5. Bác sĩ vật lý trị liệu cho anh tập nâng mông, con rắn, chim – chó, bọ chết 15 phút mỗi sáng, cấm hẳn gập bụng. Ba tháng đầu còn vài lần mỏi, nhưng cả năm sau không đợt đau nào phải nghỉ việc.",
 vis=dict(raw=[LUNG], tb=dict(t="🦴 Có vấn đề đĩa đệm: bài nào nên, bài nào tránh", h=["Nên tập", "Nên tránh / hỏi bác sĩ"], r=[
     ["Nâng mông (glute bridge)", "Gập bụng sit-up, crunch nhiều lần"], ["Chim – chó (bird dog)", "Xoay người cầm tạ (Russian twist)"],
     ["Bọ chết (dead bug)", "Cúi gập chạm ngón chân, bê nặng lưng cong"], ["Plank, plank nghiêng", "Nâng hai chân thẳng (leg raises) khi lưng còn đau"],
     ["Con rắn – nếu đau thu về giữa lưng", "Con rắn – nếu đau lan xa xuống chân, hoặc có hẹp ống sống"], ["Đi bộ hằng ngày", "Nằm im nhiều ngày"]],
     note="Nhiều tranh '16 bài core' trên mạng có cả gập bụng, xoay người – hợp người lưng khoẻ, không hợp người đang đau đĩa đệm."))),

dict(cat=C, sub="Bài tập chân", dau=True, t="Bài tập chân ngay trên giường mỗi sáng: 5 động tác chọn lọc cho người trung niên",
 c="Chân là 'trái tim thứ hai': cơ bắp chân bóp máu về tim, cơ đùi và mông giữ đầu gối, giữ thăng bằng, chống ngã khi về già. Năm động tác dưới đây làm ngay trên giường trước khi ngồi dậy, 7–10 phút, không cần dụng cụ – hợp người trung niên, người ít vận động, người đau gối chưa đi bộ nhiều được.",
 ad=["Làm theo thứ tự trong bảng hình: gập duỗi cổ chân → trượt gót → nâng chân thẳng → nằm nghiêng nâng chân → con sò.", "Thở đều, không nín thở; làm chậm, mỗi lần nâng giữ 1–2 giây.", "Tuần đầu làm số lần ít nhất trong khung; tuần sau tăng dần.", "Thêm bài Nâng mông (bài lưng) là đủ bộ chân – mông – lưng.", "Khi đã khoẻ: thêm ngồi xuống – đứng lên khỏi mép giường 10 lần, không chống tay.", "Đau nhói khớp gối, háng khi tập thì giảm biên độ; đau kéo dài, sưng nóng thì đi khám."],
 vs="Cơ đùi trước khoẻ đỡ cho khớp gối, cơ mông bên giữ hông thăng bằng (chống ngã), cơ bắp chân đẩy máu tĩnh mạch về tim. Tập trên giường không có lực dồn lên khớp nên an toàn cho người mới bắt đầu, người đau gối.",
 sl="nằm dậy là bật người ngồi lên ngay khi cơ còn cứng; tập nhanh, quăng chân theo đà; chỉ đi bộ mà không tập cơ đùi, mông nên gối vẫn yếu.",
 ng="WHO 2020 – khuyến nghị tập tăng sức cơ ≥2 ngày/tuần và tập thăng bằng cho người lớn tuổi; Hiệp hội Vật lý trị liệu – bài tập tại giường",
 nn="Từ khoảng 40 tuổi, mỗi năm cơ bắp mất dần nếu không được dùng, nhanh nhất ở đùi và mông. Ngồi nhiều, đi xe nhiều nên chân ít khi phải gắng sức – đến lúc leo cầu thang mỏi gối, đứng dậy phải chống tay mới thấy.",
 cc="(Minh họa) Bà Hoa 62 tuổi sau đợt ốm nằm lâu, đứng dậy hay chóng mặt, đi vài bước đã mỏi. Con gái dán bảng 5 động tác cạnh giường, sáng nào bà cũng làm trước khi dậy. Sau 6 tuần bà tự đứng lên khỏi ghế không cần vịn, bắt đầu đi bộ được 20 phút quanh nhà.",
 vis=dict(raw=[CHAN])),
]
