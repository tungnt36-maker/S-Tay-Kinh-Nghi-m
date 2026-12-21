# -*- coding: utf-8 -*-
# Vấn đề thường gặp (vande): 6 trụ cột cuộc đời (bánh xe cuộc đời) – đặt ngay sau nhóm "Bản đồ cuộc đời".
import html
import math

C = "vande"
S = "Sáu trụ cột cuộc đời"
SAU = "Bản đồ cuộc đời"
e = lambda s: html.escape(str(s), quote=True)

TRU = ["1 Sức khoẻ", "2 Tài chính", "3 Gia đình", "4 Trí tuệ", "5 Đạo đức", "6 Trải nghiệm"]


def banh_xe(series, title, note=""):
    """Biểu đồ mạng nhện 6 trục, thang 0–10, vòng đỏ đứt = mức an toàn 4/10."""
    cx, cy, R = 170, 128, 88
    ang = [-math.pi / 2 + i * math.pi / 3 for i in range(6)]
    pt = lambda i, v: (cx + R * v / 10 * math.cos(ang[i]), cy + R * v / 10 * math.sin(ang[i]))
    o = ['<svg viewBox="-14 0 368 262" style="width:100%;max-width:420px;height:auto;display:block;margin:0 auto">']
    for lv in (2, 4, 6, 8, 10):
        ps = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(i, lv) for i in range(6)))
        st = 'stroke="#c8102e" stroke-dasharray="4 3" stroke-width="1.6"' if lv == 4 else 'stroke="var(--line)" stroke-width="1"'
        o.append(f'<polygon points="{ps}" fill="none" {st}/>')
    for i in range(6):
        x, y = pt(i, 10)
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="var(--line)"/>')
        lx, ly = pt(i, 12.2)
        anc = "middle" if abs(lx - cx) < 10 else ("start" if lx > cx else "end")
        o.append(f'<text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="{anc}" font-size="12.5" font-weight="700" fill="var(--ink)">{e(TRU[i])}</text>')
    for name, vals, col in series:
        ps = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(i, v) for i, v in enumerate(vals)))
        o.append(f'<polygon points="{ps}" fill="{col}" fill-opacity=".22" stroke="{col}" stroke-width="2.2"/>')
        for i, v in enumerate(vals):
            x, y = pt(i, v)
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{col}"/>')
    o.append("</svg>")
    leg = " ".join(f'<span style="white-space:nowrap;margin-right:10px"><span style="display:inline-block;width:12px;height:12px;border-radius:3px;background:{c};vertical-align:-1px"></span> {e(n)}</span>' for n, _, c in series)
    leg += '<span style="white-space:nowrap"><span style="display:inline-block;width:14px;border-top:2px dashed #c8102e;vertical-align:3px"></span> mức an toàn 4/10</span>'
    nt = f'<div style="font-size:13px;color:var(--mute);margin-top:6px">{e(note)}</div>' if note else ""
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px;background:var(--card)">'
            f'<div style="font-weight:700;margin-bottom:6px">{e(title)}</div>{"".join(o)}'
            f'<div style="font-size:13.5px;margin-top:4px">{leg}</div>{nt}</div>')


WHEEL = banh_xe([("Người chỉ lo kiếm tiền", [3, 9, 3, 5, 4, 2], "#c8102e"), ("Người cân bằng", [7, 7, 7, 6, 7, 6], "#0f766e")],
                "🎡 Bánh xe cuộc đời: lệch hay tròn?",
                "Bánh xe méo (đỏ) có một trụ rất cao nhưng ba trụ tụt dưới mức an toàn – lăn được trên đường bằng, gặp ổ gà (bệnh, ly hôn, mất việc) là đổ. Bánh xe tròn (xanh) không trụ nào 10 nhưng đi được xa.")

ENTRIES = [
dict(cat=C, sub=S, sau=SAU, t="Bánh xe cuộc đời: 6 trụ cột phải giữ cùng lúc – dồn hết sức vào 1–2 trụ thì cả hệ thống dễ đổ",
 c="Cuộc đời giống cái bàn nhiều chân hoặc bánh xe 6 nan: Sức khoẻ; Tài chính & sự nghiệp; Gia đình & quan hệ; Trí tuệ & phát triển bản thân; Đạo đức & ý nghĩa sống; Trải nghiệm & cống hiến. Dồn hết sức vào một trụ (thường là kiếm tiền) mà để các trụ khác mục nát thì lúc bình thường vẫn chạy được, nhưng gặp biến cố là chênh vênh hoặc sụp. Không ai giữ cả 6 trụ ở mức 10/10; nguyên tắc vàng là: mỗi giai đoạn đẩy mạnh 1–2 trụ, nhưng không bao giờ để trụ nào tụt xuống dưới mức an toàn.",
 ad=["Chấm điểm 6 trụ từ 0 đến 10 theo cảm nhận thật của mình hôm nay (bảng chấm ở bài cuối nhóm này).", "Vẽ lên bánh xe: trụ nào dưới 4 là 'báo động đỏ' – xử lý trước, kể cả khi đang bận trụ khác.", "Chọn 1–2 trụ mũi nhọn cho giai đoạn này (ví dụ tuổi 30: sự nghiệp + sức khoẻ).", "Với các trụ còn lại: đặt một việc tối thiểu mỗi tuần để giữ trên mức an toàn (gọi điện cho bố mẹ, 3 buổi đi bộ, đọc 30 trang sách...).", "Mỗi quý chấm lại một lần, ghi ngày – nhìn trụ nào đang tụt dần mà mình không để ý.", "Gặp quyết định lớn, hỏi: việc này đẩy trụ nào lên và kéo trụ nào xuống dưới mức an toàn?"],
 vs="Biến cố trong đời (ốm nặng, mất việc, ly hôn, khủng hoảng) thường đến từ trụ bị bỏ quên. Một trụ cao không bù được trụ đổ: tiền nhiều không mua lại được sức khoẻ đã mất hay đứa con đã xa cách. Giữ đủ các trụ trên mức an toàn thì một trụ gãy, các trụ khác còn đỡ được mình.",
 sl="nghĩ 'cứ kiếm đủ tiền đã rồi tính sau'; muốn mọi trụ đều 10 cùng lúc nên kiệt sức; chấm điểm theo kỳ vọng người khác chứ không theo cảm nhận thật của mình.",
 ng="Mô hình Wheel of Life (Paul J. Meyer, Success Motivation Institute); Nghiên cứu Phát triển Người trưởng thành Harvard (Robert Waldinger) – quan hệ và sức khoẻ quyết định hạnh phúc lâu dài",
 nn="Con người thường dồn sức vào trụ nào được thưởng ngay và đo được – tiền, chức – còn các trụ khác (sức khoẻ, gia đình, nội tâm) xuống cấp âm thầm, không có ai nhắc. Khi nó lộ ra thì thường đã thành biến cố: bệnh, ly hôn, con cái xa cách, cảm giác trống rỗng.",
 cc="(Minh họa) Anh Khang 42 tuổi, giám đốc kinh doanh, thu nhập rất tốt, tuần làm 70 giờ. Bánh xe của anh: tài chính 9, còn sức khoẻ 3 (mỡ máu, mất ngủ), gia đình 3 (vợ chồng ít nói chuyện, con tuổi teen không chia sẻ), trải nghiệm 2. Năm đó anh nhập viện vì tăng huyết áp, nằm viện mới thấy cả công ty vẫn chạy, còn con thì không vào thăm lâu. Anh chấm lại bánh xe, giữ tài chính ở 7, cắt bớt tiếp khách tối, mỗi tuần 4 buổi đi bộ và một bữa tối cả nhà không điện thoại. Một năm sau sức khoẻ lên 6, gia đình lên 6 – thu nhập giảm một chút nhưng anh nói đó là năm 'giàu' nhất.",
 vis=dict(raw=[WHEEL], tb=dict(t="🧭 Sáu trụ cột – mỗi trụ trả lời câu hỏi gì", h=["Trụ", "Câu hỏi cốt lõi", "Dấu hiệu đang tụt"], r=[
     ["1. Sức khoẻ", "Cơ thể và tinh thần mình có đủ năng lượng cho 20–30 năm nữa?", "Ngủ kém, mệt, chỉ số xấu dần, cáu bẳn"],
     ["2. Tài chính & sự nghiệp", "Mình có tự chủ, có lá chắn khi rủi ro?", "Hết lương là hết tiền, không có quỹ dự phòng"],
     ["3. Gia đình & quan hệ", "Khi khó khăn ai ở cạnh mình?", "Về nhà mỗi người một máy, không có ai để gọi lúc 2h sáng"],
     ["4. Trí tuệ & phát triển", "Năm nay mình giỏi hơn năm ngoái ở điểm nào?", "Lâu không đọc, không học, thấy cái mới là ngại"],
     ["5. Đạo đức & ý nghĩa", "Mình sống vì điều gì, có điều gì không bao giờ làm?", "Hay lăn tăn, trống rỗng dù đạt mục tiêu"],
     ["6. Trải nghiệm & cống hiến", "Đời mình có niềm vui và có ích cho ai?", "Ngày nào cũng như ngày nào, không nhớ lần cuối vui thật sự"]]))),

dict(cat=C, sub=S, sau=SAU, t="Trụ 1 – Sức khoẻ là số 0 đứng trước mọi con số: giữ cả thể chất lẫn tinh thần",
 c="Tiền bạc, danh vọng, trải nghiệm là các số 0 phía sau; sức khoẻ là số 1 đứng đầu – mất nó thì phía sau thành vô nghĩa. Sức khoẻ có hai nửa: thể chất (ngủ, ăn, vận động, kiểm soát chỉ số cơ thể) và tinh thần (quản trị căng thẳng, giữ tâm trí tĩnh, không để công việc hay biến động bên ngoài bào mòn năng lượng).",
 ad=["Ngủ 7–8 tiếng, giờ đi ngủ – giờ dậy cố định, kể cả cuối tuần.", "Vận động: đi bộ 7.000–10.000 bước/ngày + 2 buổi tập cơ/tuần (bài lưng, chân ở mục Sức khoẻ).", "Ăn: nửa đĩa rau, một phần đạm nạc, ít đồ ngọt, đồ chiên; biết lượng calo mình ăn.", "Khám sức khoẻ định kỳ 1 lần/năm: huyết áp, đường huyết, mỡ máu, chức năng gan thận; trên 40 tuổi thêm tầm soát theo bác sĩ.", "Tinh thần: mỗi ngày 10 phút yên tĩnh (thở chậm, đi bộ không điện thoại, viết ra điều đang lo).", "Đặt 'giờ tắt': sau một giờ nhất định không đọc tin công việc.", "Căng thẳng, mất ngủ, buồn chán kéo dài trên 2 tuần: nói với người thân và gặp bác sĩ, chuyên gia tâm lý."],
 vs="Năng lượng là 'vốn lưu động' của mọi trụ khác: người mệt thì làm việc kém, dễ cáu với gia đình, không còn sức học hay trải nghiệm. Thể chất và tinh thần kéo nhau: ngủ kém làm tâm trạng xấu, căng thẳng kéo dài làm tăng huyết áp, đường huyết.",
 sl="lấy sức khoẻ đổi tiền khi trẻ rồi lấy tiền mua lại sức khoẻ khi già; chỉ lo thể chất mà coi nhẹ căng thẳng, trầm cảm; đợi có triệu chứng mới đi khám.",
 ng="WHO – định nghĩa sức khoẻ gồm thể chất, tinh thần, xã hội; WHO 2020 – khuyến nghị vận động; Matthew Walker – Why We Sleep",
 nn="Sức khoẻ xuống cấp chậm và không đau trong nhiều năm (huyết áp, mỡ máu, tiểu đường), nên dễ bị đẩy xuống cuối danh sách. Áp lực tinh thần lại càng vô hình – người ta coi đó là 'chuyện bình thường của người lớn'.",
 cc="(Minh họa) Chị Thảo làm kế toán trưởng, mùa quyết toán thức đến 2h sáng suốt nhiều tuần, ăn vội, không vận động. Chị nghĩ 'xong mùa này nghỉ bù'. Cuối mùa chị bị zona thần kinh, nằm nhà một tháng, đau kéo dài. Từ đó chị đặt luật: 23h tắt máy, mỗi chiều đi bộ 30 phút, mùa cao điểm thuê thêm người. Công việc vẫn xong, mà chị không còn ốm vặt nữa.",
 vis=dict(tb=dict(t="💪 Mức an toàn tối thiểu của trụ Sức khoẻ", h=["Phần", "Mức an toàn (không được thấp hơn)", "Mức tốt"], r=[
     ["Ngủ", "≥ 6,5 tiếng, ít thức khuya", "7–8 tiếng, giờ cố định"], ["Vận động", "≥ 150 phút/tuần đi bộ nhanh", "10.000 bước/ngày + 2 buổi tập cơ"],
     ["Ăn", "Không ăn vặt, nước ngọt mỗi ngày", "Đủ rau, đạm nạc, biết calo"], ["Chỉ số", "Khám 1 lần/năm", "Biết và kiểm soát huyết áp, đường, mỡ máu"],
     ["Tinh thần", "Có người để chia sẻ, ngủ được", "10 phút tĩnh mỗi ngày, có giờ tắt công việc"]]))),

dict(cat=C, sub=S, sau=SAU, t="Trụ 2 – Tài chính & sự nghiệp: tiền không mua được mọi thứ nhưng mua được tự do lựa chọn và lá chắn rủi ro",
 c="Trụ này có hai nửa. Sự nghiệp là giá trị mình tạo ra: năng lực chuyên môn, uy tín, làm ra thứ thị trường cần. Tài chính cá nhân là cách giữ và nhân giá trị đó: dòng tiền ổn định, tích luỹ, quản trị rủi ro, đầu tư dài hạn để không lệ thuộc hoàn toàn vào sức lao động hôm nay. Mục tiêu không phải giàu nhất, mà là tự chủ: đủ để không phải làm điều mình không muốn vì tiền.",
 ad=["Quỹ dự phòng 6 tháng chi tiêu trước khi đầu tư bất cứ thứ gì.", "Tiết kiệm trước, tiêu sau: tự động chuyển 10–20% thu nhập ngay khi nhận lương.", "Bảo hiểm cho trụ cột kiếm tiền (sức khoẻ, tai nạn, nhân thọ có kỳ hạn) để một biến cố không xoá sạch tích luỹ.", "Mỗi năm nâng một kỹ năng làm tăng giá trị của mình trên thị trường; giữ chữ tín – uy tín là tài sản sinh lời lâu nhất.", "Xây dần nguồn thu không phụ thuộc giờ làm (đầu tư định kỳ, cho thuê, kinh doanh nhỏ) – xem mục Tài chính cá nhân và Dòng tiền thụ động.", "Không vay nợ cho tiêu dùng, không dùng đòn bẩy quá sức chịu đựng khi mất thu nhập 6 tháng."],
 vs="Tiền là lá chắn: có quỹ dự phòng thì mất việc vẫn bình tĩnh tìm việc tốt; không có thì phải nhận việc đầu tiên tìm được, hoặc vay lãi cao. Sự nghiệp vững vì dựa trên năng lực và uy tín – thứ người khác không lấy đi được.",
 sl="lấy thu nhập cao làm thước đo duy nhất của thành công; tăng chi tiêu theo tăng lương nên vẫn 'hết lương là hết tiền'; vay nhiều đầu tư để giàu nhanh rồi kéo sập cả trụ gia đình.",
 ng="Morgan Housel – The Psychology of Money; George S. Clason – Người giàu có nhất thành Babylon; các bài Tài chính cá nhân trong sổ tay",
 nn="Xã hội đo thành công chủ yếu bằng tiền và chức danh, nên trụ này dễ bị phình to. Ngược lại có người sợ tiền, coi nhẹ tiền, để gia đình chịu thiếu thốn và mất quyền lựa chọn. Cả hai đều làm bánh xe méo.",
 cc="(Minh họa) Hai đồng nghiệp cùng bị cắt giảm năm 2023. Anh Sơn có quỹ dự phòng 8 tháng và một khoản cho thuê nhỏ: anh dành 3 tháng học thêm, chọn được công ty phù hợp với lương cao hơn. Anh Phong lương cao hơn Sơn nhưng tiêu hết, lại đang trả góp xe: hai tháng sau anh phải nhận việc lương thấp hơn để có tiền trả nợ. Cùng biến cố, khác ở lá chắn.",
 vis=dict(ch=[("Tạo giá trị", "năng lực + uy tín → thu nhập"), ("Giữ lại", "tiết kiệm trước 10–20%"), ("Bảo vệ", "quỹ dự phòng 6 tháng + bảo hiểm"), ("Nhân lên", "đầu tư dài hạn, dòng tiền không phụ thuộc giờ làm"), ("Tự chủ", "có quyền lựa chọn, không làm điều mình không muốn vì tiền")], ch_t="🔗 Năm tầng của trụ Tài chính & sự nghiệp")),

dict(cat=C, sub=S, sau=SAU, t="Trụ 3 – Gia đình & quan hệ thân thiết: nơi người ta tìm về khi già hoặc gặp biến cố",
 c="Khi về già hoặc gặp chuyện lớn, người ta không gọi cho khách hàng hay đồng nghiệp, mà tìm về gia đình và vài người bạn thật. Trụ này gồm: gia đình ruột thịt và con cái – cần sự hiện diện, đồng hành, trách nhiệm và tình thương thực chất (không chỉ là tiền); và bạn bè chất lượng – không cần nhiều, chỉ cần vài người đáng tin, cùng tần số, dám nói thẳng khi mình sai và ở cạnh khi mình khó.",
 ad=["Mỗi tuần một bữa ăn cả nhà không điện thoại; mỗi tuần gọi cho bố mẹ ít nhất một lần.", "Với con: 15 phút mỗi ngày chỉ nghe con kể, không dạy dỗ, không xem điện thoại.", "Vợ chồng: mỗi tháng một buổi riêng hai người; chuyện lớn về tiền, con cái bàn trước khi quyết.", "Giữ 3–5 người bạn 'gọi lúc 2h sáng được': gặp hoặc gọi đều đặn, giúp nhau khi khó, không chỉ khi cần việc.", "Dám cắt bớt những mối quan hệ chỉ làm mình kiệt sức, kéo mình đi xuống.", "Hiện diện vào các mốc quan trọng: sinh nhật, ốm đau, buổi họp phụ huynh, hiếu hỉ của người thân."],
 vs="Nghiên cứu theo dõi hơn 80 năm của Đại học Harvard kết luận: chất lượng các mối quan hệ thân thiết dự đoán sức khoẻ và hạnh phúc lúc về già tốt hơn cả tiền bạc hay địa vị. Quan hệ tốt là 'tấm đệm' khi các trụ khác gặp biến cố.",
 sl="nghĩ 'mình kiếm tiền là vì gia đình' nên không cần có mặt; bù thời gian bằng quà; giữ thật nhiều quan hệ xã giao mà không có ai thân; chỉ liên lạc khi cần nhờ việc.",
 ng="Harvard Study of Adult Development – Robert Waldinger, Marc Schulz (The Good Life, 2023); John Gottman – nghiên cứu hôn nhân",
 nn="Gia đình luôn 'ở đó' nên dễ bị coi là mặc nhiên, xếp sau công việc gấp. Quan hệ thì không hỏng trong một ngày mà nguội dần qua hàng nghìn lần vắng mặt nhỏ – đến khi cần thì khoảng cách đã quá xa.",
 cc="(Minh họa) Chú Hải về hưu sau 30 năm làm lãnh đạo, điện thoại từ rất đông trở nên im ắng chỉ sau vài tháng. Người ngày nào cũng đến là hai người bạn thời đại học – những người chú vẫn giữ liên lạc đều đặn dù bận. Còn con trai chú thì ở xa, ít gọi về; chú thừa nhận ngày con còn nhỏ, chú hiếm khi có mặt. Giờ chú tập gọi video cho cháu mỗi tối, mong 'đắp' lại trụ đã để mỏng.",
 vis=dict(wl=(["Có mặt thật: ăn cơm, nghe con kể, gọi bố mẹ", "Vài người bạn thật, giữ liên lạc đều", "Nói thẳng, giúp nhau khi khó", "Bàn bạc trước những việc lớn trong nhà"], ["Bù vắng mặt bằng tiền, quà", "Rất nhiều quan hệ xã giao, không ai thân", "Chỉ liên lạc khi cần nhờ", "Mang căng thẳng công việc về trút lên người nhà"]), wl_t="⚖️ Giữ trụ Gia đình & quan hệ")),

dict(cat=C, sub=S, sau=SAU, t="Trụ cột gia đình: kinh tế, sức khoẻ, đời sống vợ chồng, sự thấu hiểu – và tiết kiệm khi đang thuận vì kiếm tiền có giai đoạn",
 c="Nhìn gia đình như một hệ thống vận hành dài hạn, không phải khẩu hiệu đạo đức, thì có 4 trụ: **kinh tế, sức khoẻ, đời sống vợ chồng (tình dục), sự thấu hiểu**. Nhưng 4 trụ này **không ngang hàng**. Kinh tế và sức khoẻ là **2 trụ cứng** – nền vật chất, thiếu thì mọi thứ lung lay. Đời sống vợ chồng và sự thấu hiểu là **2 trụ vận hành** – cơ chế giữ kết nối. Trụ thứ năm hay bị quên: **tiết kiệm khi đang ở giai đoạn thuận**, vì thu nhập có chu kỳ và đời người có biến cố (mất việc, ốm đau, kinh doanh xuống, con vào đại học, bố mẹ già yếu).",
 ad=["**Kinh tế – điều kiện cần:** không quyết định hạnh phúc, nhưng thiếu nó thì mâu thuẫn nhỏ bị khuếch đại. Tiền mua sự an toàn, không gian sống, giáo dục cho con và giảm áp lực sinh tồn.",
     "**Sức khoẻ – đòn bẩy nền:** mất sức khoẻ thì cả kinh tế lẫn đời sống vợ chồng cùng kéo lùi. Tuổi trung niên là lúc biến số này bị bỏ quên nhất cho đến khi có sự cố – khám định kỳ, ngủ đủ, vận động đều.",
     "**Đời sống vợ chồng – chất keo và nhiệt kế:** vừa gắn kết vừa đo độ gần gũi. Nhưng khi niềm tin hay sự tôn trọng đã gãy, chăn gối hiếm khi tự cứu được; ngược lại xa cách lâu ngày thì chăn gối cũng nguội theo. Nguội đi là tín hiệu cần nhìn lại cả mối quan hệ, không chỉ chuyện phòng ngủ.",
     "**Sự thấu hiểu – cơ chế điều phối:** quyết định gia đình có chịu được cú sốc hay không. Kinh tế lên xuống, sức khoẻ có lúc chạm đáy, ham muốn có chu kỳ – thiếu thấu hiểu thì khác biệt thành đối đầu.",
     "**Tiết kiệm khi đang thuận:** năm thu nhập tốt thì để dành 20–30% và lập quỹ dự phòng 6–12 tháng chi tiêu; không nâng mức sống theo đỉnh thu nhập. Lúc nghịch, quỹ này giữ cho 3 trụ còn lại không gãy theo.",
     "**Đổi trọng số theo giai đoạn:** mới cưới nghiêng về cảm xúc và chăn gối; giai đoạn xây dựng nghiêng về kinh tế; về sau sức khoẻ và thấu hiểu chiếm phần lớn. Mỗi năm vợ chồng ngồi lại chấm 4 trụ một lần."],
 vs="Một hệ thống đứng vững nhờ nền chắc và cơ chế điều phối tốt. Kinh tế, sức khoẻ là nền; thấu hiểu và gắn bó là cơ chế giúp hai người cùng xoay xở khi nền rung. Tiết kiệm lúc thuận là cách 'mua bảo hiểm' cho cả hệ thống trước biến cố – vì thu nhập của ai cũng có chu kỳ, chỉ không biết đỉnh rơi vào năm nào.",
 sl="xếp 4 trụ ngang nhau rồi lo trụ dễ thấy (tiền) bỏ trụ khó đo (thấu hiểu); đánh đồng 'hiểu' với 'nhẫn nhịn' – một người nuốt giận cho yên nhà; vận hành giỏi vai cha mẹ (đưa đón, học hành, chia tiền) nhưng rỗng ở trục vợ chồng – con lớn lên thì khoảng trống lộ ra; tiêu hết theo thu nhập năm thuận rồi bị bất ngờ khi chu kỳ đảo chiều.",
 ng="John Gottman – nghiên cứu hôn nhân (The Seven Principles for Making Marriage Work); Harvard Study of Adult Development – The Good Life (2023); nguyên tắc quỹ dự phòng trong tài chính cá nhân; kinh nghiệm thực tế",
 nn="Người ta thường lo trụ nhìn thấy được và đo được – tiền, nhà, xe – vì nó được xã hội khen ngay. Thấu hiểu, gắn bó, sức khoẻ thì xuống cấp âm thầm, không có hoá đơn báo trước. Còn tiết kiệm bị bỏ qua vì lúc thu nhập tốt, ai cũng tin giai đoạn thuận sẽ kéo dài.",
 cc="(Minh họa) Hai vợ chồng kinh doanh vật liệu, có 3 năm làm ăn rất tốt, mua nhà, đổi xe, con học trường quốc tế. Năm thứ tư thị trường đóng băng, doanh thu giảm một nửa, chồng lại phải mổ cột sống. Nhà không có quỹ dự phòng, khoản vay đè nặng, hai người cãi nhau gần như mỗi tối – vợ nói 'anh tiêu không nghĩ', chồng nói 'em chỉ biết trách'. Họ chỉ gỡ được khi ngồi lại liệt kê từng khoản, bán xe, chuyển con sang trường gần nhà, và nói thật với nhau nỗi sợ của mỗi người. Sau này nhìn lại, họ nói điều cứu cả nhà không phải tiền, mà là lúc chịu hiểu nhau – và bài học lớn nhất là năm thuận phải để dành.",
 vis=dict(tb=[dict(t="🏛️ 4 trụ + 1 quỹ: vai trò và dấu hiệu báo động", h=["Trụ", "Vai trò", "Dấu hiệu đang yếu", "Việc làm ngay"], r=[
     ["Kinh tế", "Nền an toàn", "cãi nhau vì tiền, không có quỹ dự phòng", "lập ngân sách chung, quỹ 6–12 tháng"],
     ["Sức khoẻ", "Đòn bẩy nền", "mệt kéo dài, bỏ khám, ngủ kém", "khám định kỳ, ngủ đủ, vận động đều"],
     ["Đời sống vợ chồng", "Chất keo, nhiệt kế", "xa cách, ngại gần gũi, ít chạm", "dành thời gian riêng hai người, nói thật nhu cầu"],
     ["Thấu hiểu", "Cơ chế điều phối", "một người nhịn, một người quyết; im lặng thay đối thoại", "nói chuyện định kỳ: điều lo, điều cần, ranh giới"],
     ["Quỹ tiết kiệm lúc thuận", "Bảo hiểm trước biến cố", "tiêu theo đỉnh thu nhập", "để dành 20–30% năm thuận"]],
     note="Gia đình đã ly hôn nhưng cùng nuôi con: kinh tế và sức khoẻ vẫn là trục sống còn; thấu hiểu chuyển thành ranh giới rõ và phối hợp vì con; đời sống vợ chồng tách khỏi cấu trúc này.")],
     wl=(["Coi kinh tế, sức khoẻ là nền phải giữ chắc", "Thấu hiểu = nắm động cơ, giới hạn của nhau để thương lượng", "Để dành mạnh khi đang thuận", "Chấm lại 4 trụ mỗi năm"], ["Coi 4 trụ ngang hàng, lo trụ dễ thấy", "Hiểu = nhẫn nhịn một chiều", "Tiêu theo đỉnh thu nhập", "Chỉ giỏi vai cha mẹ, bỏ trống vai vợ chồng"]), wl_t="⚖️ Giữ gia đình bền – làm gia đình mỏng dần")),

dict(cat=C, sub=S, sau=SAU, t="Trụ 4 – Trí tuệ & phát triển bản thân: thế giới đổi liên tục, đứng yên là thụt lùi",
 c="Kiến thức và kỹ năng hết hạn ngày càng nhanh; người ngừng học sau tuổi 30 sẽ dần bị thời cuộc bỏ lại. Trụ này gồm hai việc: học suốt đời (đọc sách, cập nhật tư duy mới, rèn kỹ năng mới) và quan trọng hơn là tư duy phản biện cùng tự nhận thức – hiểu rõ điểm mạnh, điểm yếu, giới hạn của chính mình để liên tục nâng cấp phiên bản của mình.",
 ad=["Mỗi ngày 20–30 phút đọc hoặc học có chủ đích; mỗi năm chọn 1–2 kỹ năng mới (ngoại ngữ, công nghệ, AI, tài chính...).", "Đọc xong phải dùng: viết lại 3 ý chính và một việc sẽ làm khác đi.", "Tập phản biện: với mọi thông tin lớn, hỏi 'nguồn ở đâu? ai lợi? có bằng chứng ngược lại không?'.", "Tự nhận thức: cuối tuần viết 3 dòng – việc làm tốt, việc làm dở, vì sao.", "Xin góp ý thẳng từ 2–3 người tin cậy về điểm mù của mình.", "Học cách học: hiểu bản chất trước khi nhớ chi tiết (xem nhóm 'Học để hiểu bản chất')."],
 vs="Năng lực tăng thì giá trị ở trụ Sự nghiệp tăng theo; tư duy phản biện giúp tránh bẫy lừa đảo, đầu tư theo đám đông; tự nhận thức giúp chọn đúng việc hợp sức mình. Kiến thức tích luỹ theo kiểu lãi kép – học đều mỗi ngày, sau 10 năm khác biệt rất lớn.",
 sl="học xong ở trường là thôi; đọc nhiều mà không áp dụng; chỉ nghe những ý mình đã đồng ý; nghĩ mình đã hiểu đủ nên ngại cái mới.",
 ng="Carol Dweck – Mindset (tư duy phát triển); Daniel Kahneman – Tư duy nhanh và chậm; Diễn đàn Kinh tế Thế giới – Future of Jobs Report",
 nn="Học không có hạn nộp, không ai chấm điểm sau khi ra trường, nên luôn bị việc gấp đẩy lùi. Thêm nữa, nhìn vào điểm yếu của mình là việc khó chịu – não thích bảo vệ cái tôi hơn là sửa sai.",
 cc="(Minh họa) Hai nhân viên thiết kế cùng 15 năm kinh nghiệm. Khi công cụ AI tạo hình xuất hiện, chị Ngân bỏ mỗi tối 30 phút học cách dùng, biến nó thành trợ lý, năng suất gấp đôi và được giao dự án lớn. Anh Dũng cho rằng 'AI làm không bằng người', không học – hai năm sau phòng thu hẹp, anh là người phải nghỉ đầu tiên.",
 vis=dict(ch=[("Học", "đọc, khoá học, người giỏi hơn"), ("Dùng", "áp dụng ngay một việc"), ("Phản biện", "kiểm tra, tìm bằng chứng ngược"), ("Tự nhìn lại", "mạnh – yếu – giới hạn"), ("Nâng cấp", "phiên bản mới của mình, rồi lặp lại")], ch_t="🔄 Vòng nâng cấp bản thân")),

dict(cat=C, sub=S, sau=SAU, t="Trụ 5 – Đạo đức, nội tâm & ý nghĩa sống: la bàn giữ mình không lạc trước cám dỗ và ngã rẽ lớn",
 c="Đây là trụ không ai nhìn thấy nhưng quyết định hướng đi của mọi trụ khác. Nó gồm: hệ giá trị rõ ràng (giữ chữ tín, lòng tự trọng, sự chính trực – biết điều gì mình KHÔNG BAO GIỜ làm, dù được trả bao nhiêu); và biết mình sống vì điều gì, thấy ý nghĩa trong việc mình làm – để không rơi vào trống rỗng ngay cả khi đã thành công về vật chất.",
 ad=["Viết ra 3–5 giá trị cốt lõi của mình (ví dụ: chữ tín, gia đình, tự do, tử tế) và 3 'lằn ranh đỏ' không bao giờ vượt.", "Gặp cám dỗ (tiền nhanh, đi tắt, nói dối nhỏ), dùng phép thử: 'Nếu chuyện này lên báo, mình có dám để con mình đọc không?'.", "Giữ lời hứa nhỏ: hẹn giờ đến đúng giờ, hứa trả là trả – chữ tín xây từ việc nhỏ.", "Mỗi năm một lần tự hỏi: 'Mình đang sống vì điều gì? Việc mình làm có ích cho ai?'.", "Dành thời gian tĩnh lặng (thiền, cầu nguyện, đi bộ một mình, viết nhật ký) để nghe được mình.", "Khi đạt mục tiêu lớn mà thấy trống rỗng: đó là tín hiệu cần nối lại với ý nghĩa, không phải cần mục tiêu lớn hơn."],
 vs="Người có la bàn quyết định nhanh và ít hối hận, vì đã biết trước điều gì không làm. Uy tín và chữ tín là tài sản cộng dồn cả đời, mất một lần rất khó lấy lại. Ý nghĩa sống giúp người ta chịu được gian khổ (Viktor Frankl hay nhắc ý của Nietzsche: người có lý do để sống thì chịu được gần như mọi hoàn cảnh).",
 sl="nghĩ đạo đức là chuyện xa vời, 'thời buổi này ai cũng thế'; thoả hiệp lần đầu vì món lợi nhỏ, lần sau dễ hơn; đuổi theo hết mục tiêu này đến mục tiêu khác mà không hỏi để làm gì.",
 ng="Viktor Frankl – Đi tìm lẽ sống; Stephen Covey – 7 thói quen hiệu quả (sống theo nguyên tắc); Warren Buffett – về danh tiếng ('20 năm để xây, 5 phút để mất')",
 nn="Cám dỗ thường đến dưới dạng một lần thoả hiệp nhỏ, lợi ngay, hại thì xa và không chắc. Người không có sẵn nguyên tắc sẽ cân nhắc từng lần – và dần trượt. Còn cảm giác trống rỗng đến khi sống theo mục tiêu người khác đặt (tiền, danh) mà không phải điều mình thật sự coi trọng.",
 cc="(Minh họa) Anh Long làm thu mua cho một công ty lớn, được nhà cung cấp đề nghị 'lại quả' 5% – số tiền bằng một năm lương. Anh đã viết sẵn lằn ranh của mình từ lâu: không nhận tiền ngoài. Anh từ chối, báo cấp trên chọn nhà cung cấp khác. Ba năm sau, vụ việc lại quả trong ngành bị điều tra, vài người cùng vị trí ở công ty khác bị khởi tố; còn anh được đề bạt vì 'người duy nhất ai cũng tin'.",
 vis=dict(tb=dict(t="🧭 Tự lập la bàn của mình (điền vào sổ)", h=["Câu hỏi", "Ví dụ trả lời"], r=[
     ["3–5 giá trị cốt lõi của tôi", "Chữ tín · Gia đình · Tự do · Tử tế"], ["3 điều tôi không bao giờ làm", "Không nhận tiền khuất tất · Không lừa người tin mình · Không bỏ mặc bố mẹ lúc già"],
     ["Tôi muốn được nhớ đến là người thế nào?", "Người giữ lời, có ích, sống tử tế với người nhà"], ["Việc tôi làm có ích cho ai?", "Khách hàng được nhà đúng giá trị, gia đình được an toàn"]]))),

dict(cat=C, sub=S, sau=SAU, t="Trụ 6 – Trải nghiệm & cống hiến: cuộc đời không chỉ là chuỗi ngày giải quyết vấn đề và tích luỹ",
 c="Nếu chỉ làm và tích luỹ, đến lúc nhìn lại sẽ thấy đời mình như một bảng tính. Trụ này gồm hai nửa: trải nghiệm – tận hưởng sở thích lành mạnh, khám phá nơi mới, nuôi đam mê cho tâm hồn phong phú; và cống hiến – cho đi kiến thức, thời gian, tiền bạc trong khả năng của mình, để thấy mình gắn với cộng đồng và có ý nghĩa với người khác.",
 ad=["Giữ một sở thích không dính đến kiếm tiền (âm nhạc, vẽ, câu cá, chơi thể thao, làm vườn...) – ít nhất 2–3 giờ/tuần.", "Mỗi năm ít nhất một chuyến đi đến nơi chưa từng đến, tốt nhất cùng gia đình.", "Ưu tiên chi tiền cho trải nghiệm chung với người thân hơn là đồ vật.", "Cho đi trong khả năng: kèm cặp một người trẻ, dạy lại điều mình giỏi, làm thiện nguyện, góp một khoản cố định cho việc tốt.", "Cho đi đúng chỗ: giúp người cần thật, không phô trương, không làm ảnh hưởng tài chính gia đình.", "Ghi lại khoảnh khắc đáng nhớ trong năm – cuối năm đọc lại để thấy đời mình đã sống, không chỉ đã làm."],
 vs="Nghiên cứu tâm lý học cho thấy tiền chi cho trải nghiệm và cho người khác mang lại hạnh phúc lâu hơn tiền chi cho đồ vật. Cống hiến làm tăng cảm giác có ý nghĩa và gắn kết – thứ chống lại trống rỗng và cô đơn khi về già.",
 sl="hẹn 'khi giàu, khi về hưu mới đi chơi' rồi lúc đó không còn sức; coi sở thích là phí thời gian; cho đi vượt sức làm gia đình thiếu thốn, hoặc cho đi để được khen.",
 ng="Elizabeth Dunn, Michael Norton – Happy Money (chi tiền cho trải nghiệm và cho người khác); Thomas Gilovich – nghiên cứu về trải nghiệm và hạnh phúc",
 nn="Trải nghiệm và cống hiến không 'cấp bách' và không đo bằng tiền, nên luôn bị hoãn. Nhiều người lại cảm thấy có lỗi khi nghỉ ngơi, vui chơi, như thể chỉ khi đang làm mới có giá trị.",
 cc="(Minh họa) Cô Liên kinh doanh vải 25 năm, luôn nói 'đợi rảnh sẽ đi du lịch'. Năm 55 tuổi cô bị thoái hoá khớp gối, chuyến đi Tây Bắc ấp ủ đành bỏ. Từ đó cô thay đổi: mỗi cuối tuần dạy miễn phí cách bán hàng cho mấy chị em mới khởi nghiệp, mỗi năm đi một chuyến ngắn cùng con cháu. Cô nói việc dạy người khác cho cô niềm vui mà 25 năm đếm tiền không có.",
 vis=dict(wl=(["Một sở thích nuôi tâm hồn, đều đặn mỗi tuần", "Mỗi năm một chuyến đi cùng người thân", "Chi cho trải nghiệm chung > đồ vật", "Cho đi đều đặn, trong khả năng, không phô trương"], ["Đợi giàu, đợi về hưu mới sống", "Coi nghỉ ngơi là lười", "Cho đi vượt sức, ảnh hưởng gia đình", "Làm từ thiện để được khen"]), wl_t="⚖️ Giữ trụ Trải nghiệm & cống hiến")),

dict(cat=C, sub=S, sau=SAU, t="Chấm điểm 6 trụ và chọn trụ mũi nhọn theo từng giai đoạn – không trụ nào được tụt dưới mức an toàn",
 c="Không ai giữ được cả 6 trụ ở mức 10/10 cùng lúc. Tuỳ giai đoạn – tuổi trẻ, lập nghiệp, trung niên, về già – mình chủ động đẩy mạnh 1–2 trụ mũi nhọn. Nhưng nguyên tắc vàng là không bao giờ để trụ nào rơi xuống dưới mức an toàn (khoảng 4/10). Bài này là công cụ chấm điểm và bảng gợi ý ưu tiên theo tuổi.",
 ad=["Ngồi yên 15 phút, chấm 6 trụ từ 0–10 theo bảng câu hỏi bên dưới, ghi ngày tháng.", "Khoanh đỏ trụ nào dưới 4: đặt ngay một việc nhỏ trong tuần này để kéo lên.", "Chọn 1–2 trụ mũi nhọn theo giai đoạn (bảng gợi ý), viết mục tiêu cụ thể cho 3 tháng.", "Với các trụ còn lại: một 'việc giữ mức' mỗi tuần, đưa vào lịch như cuộc hẹn.", "Rủ vợ/chồng cùng chấm – so hai bánh xe, nói chuyện về trụ mà hai người chấm khác nhau.", "Chấm lại mỗi quý; mỗi năm xem lại trụ mũi nhọn còn đúng giai đoạn không."],
 vs="Điều được đo thì được quản lý: con số cụ thể làm lộ ra trụ đang mục mà cảm giác thường bỏ qua. Chọn mũi nhọn giúp tập trung sức, còn mức an toàn giữ cho không có điểm gãy chết người.",
 sl="chấm một lần rồi cất đi; muốn tăng cả 6 trụ cùng lúc; lấy cớ 'giai đoạn này phải lo tiền' để bỏ hẳn sức khoẻ, gia đình suốt 10 năm.",
 ng="Mô hình Wheel of Life; Stephen Covey – 'Việc quan trọng trước' (ma trận quan trọng – khẩn cấp); nhóm 'Bản đồ cuộc đời' trong sổ tay",
 nn="Mỗi giai đoạn đời có một áp lực chính (lập nghiệp, nuôi con, giữ sức khoẻ) kéo hết sự chú ý về một trụ. Nếu không có công cụ nhìn toàn cảnh, mình sẽ không thấy các trụ khác đang tụt đến khi quá muộn.",
 cc="(Minh họa) Vợ chồng anh Nam – chị Hương cùng chấm bánh xe vào dịp Tết. Anh chấm gia đình 8, chị chấm 4 – lần đầu anh biết vợ thấy cô đơn vì anh đi công tác liên tục. Hai người thống nhất: năm nay trụ mũi nhọn là tài chính (trả xong nợ nhà) và gia đình; anh giảm một nửa chuyến công tác, mỗi tối Chủ nhật cả nhà đi ăn. Quý sau chấm lại, cả hai cùng cho gia đình 7.",
 vis=dict(tb=[dict(t="📝 Bảng tự chấm (0 = rất tệ, 10 = rất tốt)", h=["Trụ", "Tự hỏi", "Điểm"], r=[
     ["Sức khoẻ", "Ngủ, ăn, vận động, chỉ số, tinh thần ổn không?", "…/10"], ["Tài chính & sự nghiệp", "Có quỹ dự phòng, tích luỹ, công việc phát triển?", "…/10"],
     ["Gia đình & quan hệ", "Có mặt với người thân? Có bạn thật?", "…/10"], ["Trí tuệ & phát triển", "Năm nay giỏi hơn năm ngoái?", "…/10"],
     ["Đạo đức & ý nghĩa", "Sống đúng giá trị, thấy việc mình làm có ý nghĩa?", "…/10"], ["Trải nghiệm & cống hiến", "Có niềm vui, có cho đi?", "…/10"]],
     note="Dưới 4 = báo động đỏ, xử lý trước. 4–6 = giữ mức. 7 trở lên = đang tốt."),
     dict(t="🗓️ Trụ mũi nhọn gợi ý theo giai đoạn", h=["Giai đoạn", "Đẩy mạnh", "Giữ trên mức an toàn"], r=[
     ["Tuổi trẻ (20–30)", "Trí tuệ & phát triển, Sự nghiệp", "Sức khoẻ, quan hệ bạn bè, trải nghiệm"],
     ["Lập nghiệp – lập gia đình (30–40)", "Tài chính & sự nghiệp, Gia đình", "Sức khoẻ, học tập, nội tâm"],
     ["Trung niên (40–55)", "Sức khoẻ, Gia đình (con tuổi teen, bố mẹ già), Tài chính", "Học tập, ý nghĩa, trải nghiệm"],
     ["Về già (từ 55)", "Sức khoẻ, Quan hệ, Ý nghĩa & cống hiến", "Tài chính (giữ tự chủ), trí tuệ"]])])),
]
