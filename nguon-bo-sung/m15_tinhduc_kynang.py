# -*- coding: utf-8 -*-
# Cuối mục Chuyện chăn gối (tinhduc): chùm "Kỹ năng chăn gối – bản chất & luyện tập".
# Gom và kiểm nghiệm 59 video ngắn (người viết sổ tay gửi) – nhiều ý trùng nhau, đã chia lại theo bản chất vấn đề.
# Viết theo hướng giáo dục sức khoẻ tình dục cho người trưởng thành, không mô tả chi tiết thô.
import html

C = "tinhduc"
S = "Kỹ năng chăn gối – bản chất & luyện tập"
VN = "💞 Áp vào đời sống vợ chồng"
NG = ("Tổng hợp 59 video ngắn về kiểm soát thời gian và kỹ năng chăn gối (ghi chép riêng), đã đối chiếu: Hội Y học Tình dục Quốc tế (ISSM) – định nghĩa xuất tinh sớm; "
      "Hội Tiết niệu châu Âu (EAU) – hướng dẫn rối loạn chức năng tình dục nam; Waldinger 2005 – thời gian trung bình ở 5 nước")
e = lambda s: html.escape(str(s), quote=True)


def bang(title, head, rows, note=""):
    th = "".join(f'<th style="border:1px solid var(--line);padding:6px 7px;text-align:left;background:var(--bg)">{e(h)}</th>' for h in head)
    tr = "".join("<tr>" + "".join(f'<td style="border:1px solid var(--line);padding:6px 7px;vertical-align:top{";font-weight:700" if j == 0 else ""}">{e(c)}</td>' for j, c in enumerate(r)) + "</tr>" for r in rows)
    nt = f'<div style="font-size:13px;color:var(--mute);margin-top:6px">{e(note)}</div>' if note else ""
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px;background:var(--card)">'
            f'<div style="font-weight:700;margin-bottom:8px">{e(title)}</div><div style="overflow-x:auto"><table style="border-collapse:collapse;font-size:14.5px;line-height:1.45;width:100%"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>{nt}</div>')


def thang():
    """Thang hưng phấn 10 điểm với vùng phanh."""
    cols = ["#0f766e"] * 4 + ["#e0a100"] * 3 + ["#c8102e"] * 3
    lab = {1: "bắt đầu", 4: "thoải mái", 5: "phanh nhẹ", 6: "phanh", 7: "muộn nhất", 8: "rất khó dừng", 9: "không quay lại", 10: "kết thúc"}
    cells = "".join(
        f'<div style="flex:1;text-align:center"><div style="background:{c};color:#fff;font-weight:800;border-radius:6px;padding:6px 0">{i}</div>'
        f'<div style="font-size:11px;line-height:1.2;margin-top:3px;color:var(--mute)">{e(lab.get(i, ""))}</div></div>'
        for i, c in enumerate(cols, 1))
    leg = ('<div style="display:flex;gap:10px;flex-wrap:wrap;font-size:13.5px;margin-top:8px">'
           '<span><b style="color:#0f766e">■ 1–4:</b> vùng an toàn – tận hưởng, quan sát</span>'
           '<span><b style="color:#e0a100">■ 5–7:</b> vùng phanh – thở, đổi nhịp, dừng, co cơ</span>'
           '<span><b style="color:#c8102e">■ 8–10:</b> quá muộn – mọi kỹ thuật gần như vô tác dụng</span></div>')
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px;background:var(--card)">'
            '<div style="font-weight:700;margin-bottom:8px">🌡️ Thang hưng phấn 10 điểm – phanh ở 5–7, không đợi đến 8</div>'
            f'<div style="display:flex;gap:3px">{cells}</div>{leg}</div>')


KIEM = bang("🔬 Kiểm nghiệm 59 video: ý nào đúng, ý nào phóng đại", ["Ý trong video", "Đánh giá", "Hiểu cho đúng"], [
    ["Xuất sớm là do não phản xạ quá nhanh, không kiểm soát được hưng phấn", "✅ Đúng phần lớn", "Có 3 gốc: phản xạ – nhạy cảm – tâm lý lo âu; một số trường hợp do bệnh (tiền liệt tuyến, tuyến giáp) hoặc bẩm sinh – cần khám."],
    ["Chia hưng phấn 10 điểm, phanh ở điểm 5–7", "✅ Đúng", "Đây là cốt lõi của liệu pháp hành vi (dừng – tiếp) mà bác sĩ nam học dùng."],
    ["Dừng – tiếp, bóp nhẹ khi gần ngưỡng", "✅ Đúng", "Kỹ thuật Semans (1956) và Masters – Johnson; hiệu quả khi tập đều vài tuần."],
    ["Co cơ PC (Kegel) để 'chặn dòng'", "✅ Có ích nhưng bị thổi phồng", "Tập sàn chậu giúp kiểm soát tốt hơn (có nghiên cứu); nhưng co ở điểm 9–10 vô tác dụng, có thể đau. Một video tự nhận Kegel chỉ là 1/10 giải pháp – đúng hơn."],
    ["Thở đều, thở tam giác/hộp làm chậm hưng phấn", "✅ Đúng", "Thở chậm hạ hệ thần kinh 'chiến đấu', giảm lo âu – hỗ trợ, không thần kỳ."],
    ["Giảm ma sát: đủ bôi trơn, bao cao su vừa cỡ, nhịp nhẹ – đổi nhịp", "✅ Đúng", "Bao quá chật hay tuột đều không an toàn – chọn đúng cỡ chứ không 'rộng hơn'."],
    ["Chỉ dùng một tư thế cố định, 'tăng 400%'", "⚠️ Phóng đại", "Nên chọn tư thế mình chủ động nhịp; con số % là quảng cáo, không có cơ sở."],
    ["'20 phút trong 7 ngày', 'gấp 10 lần testosterone'", "❌ Quảng cáo", "Tiến bộ thật thường cần 6–12 tuần tập đều; không thực phẩm nào tăng hormone 'gấp 10'."],
    ["Phim người lớn, diễn viên làm chuẩn mực", "❌ Sai", "Phim được dựng, cắt, quay nhiều lần – không phải đời thật. Trung bình đời thực khoảng 5–6 phút."],
    ["Uống say thì lâu hơn", "⚠️ Đúng tạm thời, có hại", "Rượu làm chậm phản xạ nhưng hại cương, hại sức khoẻ; video cũng cảnh báo không nên phụ thuộc."],
    ["Tư thế người nữ ở trên dễ gây gãy dương vật", "✅ Có cơ sở", "Nghiên cứu cho thấy nhiều ca gãy xảy ra ở tư thế này – cần chậm, kiểm soát góc. Gãy là cấp cứu ngoại khoa."],
    ["Thủ dâm vội vàng lâu năm tạo 'đường mòn' xuất nhanh", "✅ Có lý", "Thói quen vội, lén lút có thể củng cố phản xạ nhanh; sửa bằng luyện tập chậm có ý thức, không cần cấm tuyệt đối."],
], "Kết luận: phần kỹ thuật cốt lõi đúng (thang 10 điểm, dừng – tiếp, thở, giảm ma sát, tâm lý). Các con số cam kết và lời hứa nhanh là quảng cáo khoá học – bỏ qua.")

def tamgiac():
    """Tam giác đều thở bụng: 3 cạnh bằng nhau = hít – giữ – thở ra cùng số đếm."""
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px;background:var(--card)">'
            '<div style="font-weight:700;margin-bottom:6px">🔺 Tam giác đều: 3 cạnh bằng nhau – hít, giữ, thở ra cùng một số đếm</div>'
            '<svg viewBox="0 0 360 250" style="width:100%;max-width:420px;display:block;margin:auto" font-family="sans-serif">'
            '<polygon points="180,22 330,222 30,222" fill="#0f766e14" stroke="#0f766e" stroke-width="4" stroke-linejoin="round"/>'
            '<circle cx="180" cy="22" r="7" fill="#0f766e"/><circle cx="330" cy="222" r="7" fill="#e0a100"/><circle cx="30" cy="222" r="7" fill="#1d6fb8"/>'
            '<text x="62" y="110" font-size="15" font-weight="700" fill="#1d6fb8" transform="rotate(-53 92 122)">① Hít bụng 1-2-3-4 ↗</text>'
            '<text x="214" y="96" font-size="15" font-weight="700" fill="#0f766e" transform="rotate(53 250 122)">② Giữ nhẹ 1-2-3-4 ↘</text>'
            '<text x="180" y="244" font-size="15" font-weight="700" fill="#e0a100" text-anchor="middle">③ Thở ra, thả lỏng 1-2-3-4 ←</text>'
            '<text x="180" y="150" font-size="13" fill="var(--mute)" text-anchor="middle">bụng phồng khi hít</text>'
            '<text x="180" y="170" font-size="13" fill="var(--mute)" text-anchor="middle">ngực gần như đứng yên</text>'
            '</svg><div style="font-size:13.5px;color:var(--mute);margin-top:4px">Đi hết 3 cạnh là 1 vòng (12 giây với nhịp 4). Người bệnh tim, phổi, huyết áp cao: bỏ cạnh “giữ”, chỉ hít – thở ra chậm.</div></div>')


B51 = dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 5.1 – Luyện thở bụng tam giác đều 4 tuần: kỹ năng hạ hưng phấn để lâu ra – tập lúc bình thường thì lúc cần mới dùng được",
 c="Thở tam giác đều là thở bằng bụng theo 3 nhịp bằng nhau: **hít vào 4 – giữ nhẹ 4 – thở ra 4**, như đi vòng quanh một tam giác có 3 cạnh bằng nhau. Bản chất: hưng phấn tăng nhanh khi hệ thần kinh 'chiến đấu' bật lên – tim nhanh, thở gấp bằng ngực, cơ bụng và sàn chậu gồng. Thở bụng chậm, đều là cách duy nhất mình chủ động kéo hệ đó xuống, đồng thời đưa sự chú ý về hơi thở nên tín hiệu kích thích lên não bớt dồn dập. Điểm mấu chốt nhiều người bỏ qua: **kỹ năng này phải tập lúc bình thường đến mức thành phản xạ** – lúc hưng phấn đã lên 6–7 thì không ai nhớ nổi cách đếm nếu chưa tập.",
 raw=[tamgiac()],
 vis=dict(tl=[("Tuần 1 – Học thở bụng", "nằm ngửa, 1 tay trên ngực, 1 tay trên bụng; hít thì tay bụng nâng, tay ngực gần như yên. Tam giác 3-3-3, 5 phút sáng + 5 phút tối"),
              ("Tuần 2 – Kéo dài nhịp", "ngồi thẳng, tam giác 4-4-4; khi thở ra chủ động thả lỏng bụng dưới và vùng sàn chậu (ngược với co Kegel)"),
              ("Tuần 3 – Thở khi có kích thích nhẹ", "lúc luyện tập một mình (bài 8): giữ tam giác 4-4-4 từ đầu; khi thấy lên mức 5 thì kéo thành 5-5-5 hoặc thở ra dài 6–8"),
              ("Tuần 4 – Dùng thật", "trước khi gần gũi 10 vòng; trong khi giữ thở bụng làm nền; mức 5 chuyển sang tam giác chậm, kết hợp giảm nhịp (bài 3)")], tl_t="🗓️ Lộ trình 4 tuần",
          wl=(["Thở bằng bụng, vai và ngực yên", "Ba nhịp bằng nhau, đều đặn", "Thở ra thả lỏng bụng dưới, sàn chậu", "Bắt đầu thở chậm từ mức 4–5"], ["Thở gấp, nông bằng ngực", "Giữ hơi gồng bụng, nghiến răng", "Co cứng cơ sàn chậu suốt lúc thở", "Chờ đến mức 8 mới nhớ ra thở"]), wl_t="⚖️ Thở đúng – thở sai"),
 kn="Thở bụng (thở cơ hoành): cơ hoành hạ xuống khi hít nên bụng phồng ra, phổi nở hết phần dưới. 'Tam giác đều' chỉ là cách đếm giúp nhịp chậm và đều – khoảng 5 nhịp thở mỗi phút với nhịp 4, gần mức chậm mà nghiên cứu cho thấy giúp tim và thần kinh dịu nhất.",
 co="Thở chậm bằng bụng kích hoạt dây thần kinh phế vị → nhịp tim chậm lại, cơ thể chuyển sang trạng thái thư giãn – trạng thái giữ được cương cứng nhưng làm chậm phản xạ phóng tinh. Thở ra thả lỏng vùng bụng dưới và sàn chậu cũng gỡ bớt sức căng đang 'đẩy' tới ngưỡng. Nhịp đếm đều chiếm một phần sự chú ý, giảm cảm giác bị cuốn đi.",
 pha=["Tìm chỗ yên tĩnh, nằm ngửa, đặt 1 tay lên ngực, 1 tay lên bụng.", "Hít bằng mũi đếm 1-2-3-4, để tay bụng nâng lên, tay ngực gần như yên.", "Giữ nhẹ đếm 1-2-3-4 – không gồng bụng, không nín cứng cổ họng.", "Thở ra bằng mũi hoặc miệng hơi chúm đếm 1-2-3-4, thả lỏng bụng dưới và vùng sàn chậu.", "Lặp 10 vòng (khoảng 2 phút), ngày 2 lần, theo lộ trình 4 tuần.", "Khi đã quen: luyện kèm kích thích một mình, rồi mới dùng khi gần gũi."],
 mau=[("Câu tự nhủ khi lên mức 5", "Hít bụng… giữ… thở ra, thả lỏng bụng dưới… chậm lại."), ("Rủ vợ thở cùng", "Mình nằm thở chậm cùng nhau vài phút đã nhé, anh thích lúc hai đứa thả lỏng thế này.")],
 cc="(Minh họa) Anh Hùng đọc về thở tam giác nhưng chỉ nhớ đến lúc đã gần ngưỡng – không kịp. Anh tập lại từ đầu: mỗi tối trước khi ngủ 10 vòng 4-4-4 trên giường, tay đặt trên bụng. Sang tuần 3 anh luyện cùng thang 10 điểm, tuần 4 mới dùng khi gần gũi. Lần này thở bụng đã thành phản xạ: thấy mức 5 là tự chậm lại, thời gian dài hơn rõ và anh không còn căng thẳng chờ 'lại nhanh'.",
 vd="Bảng tự theo dõi mỗi ngày: số phút tập, thở bụng đúng chưa (tay ngực có yên không), nhịp dùng được (3-3-3 / 4-4-4 / 5-5-5), có chóng mặt không. Sau 4 tuần nhìn lại tiến bộ.",
 vn=["**Thở cùng nhau trước khi bắt đầu** vừa hạ lo âu cho mình vừa là cách gần gũi với vợ.", "**Kết hợp với bài 2–3:** thở là tầng phanh thứ nhất; nếu vẫn lên mức 6 thì giảm nhịp, mức 7 thì dừng hẳn."],
 bay=["Chỉ đọc mà không tập hằng ngày.", "Giữ hơi quá lâu hoặc gồng bụng khi giữ.", "Kỳ vọng thở một mình giải quyết hết."],
 pb=["Chóng mặt, tê tay: bỏ phần giữ, thở chậm bình thường, tập ngắn hơn.", "Người bệnh tim, phổi, huyết áp cao, đang mang thai (với vợ cùng tập): không giữ hơi.", "Nếu thời gian rất ngắn kéo dài hoặc kèm đau, khó cương: gặp bác sĩ nam học (bài 11)."],
 ad=["Tập 10 vòng thở bụng tam giác 4-4-4, ngày 2 lần.", "Kiểm tra bằng 2 tay: bụng phồng, ngực yên.", "Thở ra thì thả lỏng bụng dưới và sàn chậu.", "Theo lộ trình 4 tuần trước khi dùng thật."],
 vs="Hơi thở là nút duy nhất mình chủ động hạ được hệ thần kinh đang đẩy nhanh phản xạ; tập đều lúc bình thường thì lúc cần nó tự bật ra.",
 sl="chỉ nhớ thở khi đã quá muộn; thở ngực gấp; giữ hơi gồng cứng; không tập trước.",
 ng=NG + "; Zaccaro và cộng sự 2018 – thở chậm và hệ thần kinh tự chủ; Russo và cộng sự 2017 – sinh lý thở chậm")


ENTRIES = [
dict(cat=C, sub=S, kind="map", vn_t=VN,
 t="Bản đồ: kéo dài thời gian và làm bạn đời hạnh phúc – 4 trụ: phản xạ não, độ nhạy cảm, tâm lý, thể lực",
 c="59 video có rất nhiều mẹo khác nhau (dừng – bóp, cơ PC, thở tam giác, thở đồng bộ, tư thế, bao cao su, nhịp 3-2-1, nhiệt độ, đồ ăn...) nhưng tất cả quy về 4 trụ: (1) **phản xạ não** – hưng phấn lên quá nhanh, não chưa học cách 'phanh'; (2) **độ nhạy cảm** – ma sát, kích thích quá mạnh; (3) **tâm lý** – lo âu, sợ thất bại làm hưng phấn vọt lên; (4) **thể lực** – lưu thông máu, hormone, sức bền. Đích cuối cùng không phải là 'lâu nhất' mà là **cả hai cùng thoả mãn và gần nhau hơn**.",
 raw=[KIEM],
 vis=dict(ch=[("Gốc rễ", "não quen phản xạ nhanh (thói quen vội), nhạy cảm cao, lo âu, thể lực yếu"), ("Ngòi nổ", "kích thích mạnh + lo sợ 'lại nhanh' → hưng phấn vọt từ 3 lên 9 trong vài chục giây"), ("Diễn biến", "qua ngưỡng 8 thì không quay lại được → kết thúc sớm"), ("Hậu quả", "xấu hổ, lo âu lần sau tăng → càng nhanh hơn (vòng xoáy)"), ("Cách sửa", "phanh ở 5–7 + giảm nhạy cảm + thả lỏng tâm lý + nâng thể lực + chú trọng bạn đời")], ch_t="🔗 Vòng xoáy 'càng lo càng nhanh'"),
 bd=["**Bài 1 – Bản chất:** thế nào là 'nhanh' theo y khoa, 3 nguyên nhân gốc.",
     "**Bài 2 – Thang hưng phấn 10 điểm:** nhận ra vùng phanh 5–7.",
     "**Bài 3 – Bộ phanh 3 tầng:** thở → đổi nhịp → dừng và bóp nhẹ.",
     "**Bài 4 – Cơ PC (Kegel):** tập thế nào, dùng lúc nào, giới hạn của nó.",
     "**Bài 5 – Thở:** thở trước, thở trong khi, thả lỏng thay vì gồng.",
     "**Bài 6 – Giảm ma sát, nhịp và tư thế an toàn.**",
     "**Bài 7 – Tâm lý:** vượt 'ngưỡng 3 phút đầu', thoát vòng lo âu.",
     "**Bài 8 – Luyện tập một mình ở nhà:** tập phản xạ có ý thức.",
     "**Bài 9 – Nền thể lực:** máu lưu thông, ngủ, tập, ăn – cảnh giác thuốc quảng cáo.",
     "**Bài 10 – Bạn đời mới là trung tâm:** điều phụ nữ thật sự cần.",
     "**Bài 11 – Khi nào gặp bác sĩ và lộ trình 8 tuần.**"],
 noi=["Phanh (bài 2–5) chỉ hiệu quả khi độ nhạy cảm vừa phải (bài 6) và đầu óc không hoảng (bài 7).",
      "Luyện tập một mình (bài 8) giúp não học phanh trước, không bị áp lực có người khác.",
      "Thể lực (bài 9) là nền: máu lưu thông kém, ngủ kém thì kỹ thuật nào cũng yếu.",
      "Bạn đời (bài 10) là đích: thời gian chỉ là một phần; sự quan tâm, dạo đầu, trò chuyện quyết định nhiều hơn.",
      "Nối với các bài 'Tập Kegel đúng cách', 'Thang hưng phấn 10 điểm', 'Kỹ thuật dừng – tiếp và kỹ thuật bóp' trong mục Chăn gối (ghi chép)."],
 khung=["1. Thời gian của mình thường khoảng bao lâu, và mình (hoặc vợ) có thấy phiền không?", "2. Mình có nhận ra được lúc hưng phấn ở mức 5–7 không, hay chỉ biết khi đã quá muộn?", "3. Mình có lo lắng, sợ 'lại nhanh' trước khi bắt đầu không?", "4. Kích thích có quá mạnh không (thiếu bôi trơn, nhịp quá nhanh, bao quá chật)?", "5. Thể lực: ngủ, tập thể dục, cân nặng, rượu bia, thuốc lá thế nào?", "6. Mình đã hỏi vợ/bạn đời thật sự muốn gì chưa?"],
 vn=["**Vợ chồng trẻ:** lo âu và thiếu kinh nghiệm là nguyên nhân hay gặp nhất – luyện tập và trò chuyện cải thiện rõ trong vài tháng.", "**Trung niên:** thể lực, cân nặng, bệnh mạn tính (tiểu đường, huyết áp) bắt đầu ảnh hưởng – khám sức khoẻ cùng lúc tập kỹ năng.", "**Sau sinh con, sau thời gian xa nhau:** đi chậm, nói chuyện nhiều, không ép."],
 ad=["Trả lời 6 câu trong 'Khung câu hỏi' một cách thật lòng.", "Đọc bài 1 → 11 theo thứ tự.", "Chọn 1 kỹ thuật tập trong 2 tuần trước khi thêm kỹ thuật khác.", "Bỏ qua các lời hứa 'tăng 400%', '20 phút trong 7 ngày'."],
 vs="Mọi mẹo trong 59 video quy về 4 trụ – phản xạ, nhạy cảm, tâm lý, thể lực; hiểu trụ nào yếu thì chọn đúng kỹ thuật, thay vì thử bừa.",
 sl="thử mỗi hôm một mẹo; lấy phim người lớn làm chuẩn; chỉ lo thời gian mà quên bạn đời.",
 ng=NG),

dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 1 – Bản chất 'nhanh': định nghĩa y khoa, thời gian trung bình thật, và 3 nguyên nhân gốc",
 c="Theo Hội Y học Tình dục Quốc tế (ISSM), xuất tinh sớm là khi: thường xuyên kết thúc trong khoảng 1 phút (loại bẩm sinh) hoặc giảm rõ xuống khoảng 3 phút trở xuống (loại mắc phải), không kiểm soát được, và gây phiền muộn cho bản thân hoặc bạn đời. Nghiên cứu ở 5 nước (Waldinger 2005) cho thấy thời gian trung bình đời thực chỉ khoảng 5–6 phút – không phải 30 phút hay 1 giờ như quảng cáo. Ba nguyên nhân gốc: phản xạ não quá nhanh, độ nhạy cảm cao, và tâm lý lo âu – ngoài ra cần loại trừ bệnh lý.",
 vis=dict(bar=dict(t="⏱️ Thời gian thật – không phải trong phim (minh hoạ theo nghiên cứu)", d=[("Xuất tinh sớm bẩm sinh (ISSM)", 1, "#c8102e"), ("Xuất tinh sớm mắc phải (ISSM)", 3, "#e0a100"), ("Trung bình đời thực (Waldinger 2005)", 5.4, "#0f766e"), ("Mức nhiều cặp thấy 'vừa ý' (khảo sát)", 7, "#1d6fb8")], u=" phút", note="Không có con số 'chuẩn' – quan trọng là cả hai cùng thấy thoả mãn và kiểm soát được."),
          ch=[("Phản xạ não", "não quen 'đường mòn' kết thúc nhanh (thói quen vội vàng, lén lút từ trẻ)"), ("Độ nhạy cảm", "ma sát, kích thích quá mạnh; ít kinh nghiệm"), ("Tâm lý", "lo âu, sợ thất bại → hệ thần kinh 'chiến đấu' đẩy hưng phấn lên nhanh"), ("Bệnh lý cần loại trừ", "viêm tiền liệt tuyến, cường giáp, rối loạn cương đi kèm"), ("Cách tiếp cận", "luyện phản xạ + giảm nhạy cảm + giải toả lo âu + khám khi cần")], ch_t="🔗 Ba gốc rễ của 'nhanh'"),
 kn="'Nhanh' không phải bệnh hiếm: khoảng 20–30% nam giới từng phàn nàn về chuyện này. Nhưng chỉ một phần nhỏ thật sự đạt tiêu chuẩn bệnh lý; phần lớn là do lo âu, thiếu kinh nghiệm hoặc kỳ vọng sai (so với phim).",
 co="Xuất tinh là một phản xạ thần kinh: khi tín hiệu kích thích tích luỹ vượt một ngưỡng, tuỷ sống tự động kích hoạt và không dừng lại được ('điểm không quay lại'). Người 'nhanh' có ngưỡng thấp hoặc tín hiệu tích luỹ quá nhanh. Lo âu kích hoạt hệ thần kinh giao cảm – chính hệ này điều khiển giai đoạn phóng tinh – nên càng lo càng nhanh.",
 pha=["Tự đánh giá trung thực: thường bao lâu, có kiểm soát được không, có phiền không.", "Xác định loại: từ lần đầu đã nhanh (bẩm sinh) hay mới nhanh gần đây (mắc phải).", "Mới nhanh gần đây, kèm tiểu buốt, đau, cương yếu: đi khám trước.", "Bỏ thước đo phim ảnh; đặt mục tiêu là kiểm soát và cả hai thoả mãn.", "Bắt đầu luyện tập theo bài 2–8."],
 mau=[("Nói với vợ khi muốn cùng cải thiện", "Anh muốn hai đứa mình gần nhau thoải mái hơn. Anh đang tập vài cách để kiểm soát tốt hơn – em giúp anh bằng cách cứ nói thật em thích gì nhé."), ("Tự nhủ khi lo", "Trung bình người ta chỉ 5–6 phút. Mình đang học kiểm soát, không phải thi chạy.")],
 cc="(Minh họa) Anh Nam 29 tuổi tự tin mình bị 'yếu sinh lý' vì xem phim thấy người ta kéo dài cả giờ. Bác sĩ nam học hỏi kỹ: thời gian của anh khoảng 4–5 phút, vợ không phàn nàn, chỉ anh lo. Bác sĩ giải thích con số trung bình thật, và rằng chính nỗi lo làm anh nhanh hơn những lần căng thẳng. Bớt so sánh với phim, tập thở và nói chuyện với vợ – vài tháng sau anh thấy tự tin hẳn.",
 vd="Bảng tự theo dõi 2 tuần (ghi riêng tư): Lần | Mức lo lắng trước (1–10) | Thời gian ước lượng | Có nhận ra điểm 5–7 không | Cả hai thấy thế nào. – Sau 2 tuần nhìn lại: lo âu cao có đi kèm nhanh hơn không?",
 vn=["**Nói chuyện thẳng thắn với vợ:** phần lớn phụ nữ quan tâm sự gần gũi, quan tâm hơn số phút.", "**Không tự dán nhãn 'yếu sinh lý':** nhãn này làm lo âu tăng thêm."],
 bay=["So với phim người lớn.", "Tự mua thuốc 'cường dương', 'kéo dài' trôi nổi.", "Giấu, né chuyện chăn gối khiến vợ hiểu lầm là hết yêu."],
 pb=["Một số trường hợp bẩm sinh cần kết hợp thuốc theo chỉ định bác sĩ – không phải ai cũng tự tập được.", "Thời gian dài không đồng nghĩa phụ nữ thoả mãn hơn – nhiều phụ nữ cần kích thích khác hơn là thời gian (bài 10)."],
 ad=["Viết ra thời gian thật và mức độ phiền của cả hai.", "Bỏ so sánh với phim ảnh.", "Đi khám nếu mới nhanh gần đây hoặc kèm triệu chứng khác.", "Bắt đầu với bài 2 (thang 10 điểm)."],
 vs="Hiểu đúng 'nhanh' là gì và vì sao xảy ra thì bớt hoảng – mà bớt hoảng đã là một nửa cách chữa.",
 sl="tưởng mình bệnh vì so với phim; tự chữa bằng thuốc trôi nổi; im lặng không nói với vợ.",
 ng=NG + "; Serefoglu và cộng sự 2014 (định nghĩa ISSM)"),

dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 2 – Thang hưng phấn 10 điểm: học nhận ra vùng 5–7 – không biết mình đang ở đâu thì không phanh được",
 c="Hầu hết các kỹ thuật trong 59 video đều dựa trên một công cụ: chia mức hưng phấn thành thang 10 điểm – 1 là bắt đầu, 10 là kết thúc. Người 'nhanh' thường chỉ nhận ra khi đã ở 8–9, lúc đó không gì dừng được. Kỹ năng quan trọng nhất là **nhận ra mình đang ở 5, 6, 7** – vùng còn phanh được – và hành động ngay ở đó.",
 raw=[thang()],
 vis=dict(ch=[("Điểm 1–4", "thoải mái, tận hưởng; chú ý cảm giác cơ thể"), ("Điểm 5", "bắt đầu thấy 'nóng lên' rõ – thở chậm, đổi nhịp"), ("Điểm 6", "hưng phấn tăng nhanh – giảm hẳn nhịp, có thể dừng"), ("Điểm 7", "mức muộn nhất để dừng hẳn, bóp nhẹ, co cơ"), ("Điểm 8 trở lên", "quá muộn – mọi kỹ thuật gần như vô tác dụng")], ch_t="🧭 Làm gì ở từng mức"),
 kn="Thang 10 điểm là công cụ trong liệu pháp hành vi của các chuyên gia tình dục học. Nó chỉ có ích khi **mình tự cảm nhận được** – nên phải tập: lúc đầu ước lượng sai là bình thường, sau vài tuần sẽ chính xác hơn.",
 co="Phản xạ xuất tinh có một 'điểm không quay lại'. Trước điểm đó, não vẫn có thể hạ tín hiệu xuống nếu kích thích giảm. Tập nhận ra vùng 5–7 nhiều lần giúp não hình thành 'ý thức' về quá trình vốn diễn ra tự động – giống như tập lái xe, lúc đầu phải nhìn đồng hồ, sau quen thì cảm được tốc độ.",
 pha=["Tập một mình trước (bài 8): mỗi lần dừng lại tự hỏi 'mình đang ở mức mấy?'.", "Ghi nhớ dấu hiệu cơ thể của từng mức: nhịp thở, nhịp tim, cảm giác căng ở bụng dưới, đùi.", "Đặt 'mốc phanh' của riêng mình: phần lớn người là 6.", "Khi có bạn đời: chủ động phanh ở mốc đó, không đợi.", "Sau mỗi lần, nhớ lại: mình nhận ra mức 6 lúc nào? Có muộn không?"],
 mau=[("Câu tự hỏi trong đầu", "Mình đang mấy điểm? Sáu à – thở, chậm lại."), ("Ra hiệu nhẹ với bạn đời", "Chậm lại một chút với anh nhé...")],
 cc="(Minh họa) Anh Quân luôn nghĩ mình 'không có dấu hiệu gì, tự nhiên là hết'. Tập một mình 3 tuần với câu hỏi 'mấy điểm?', anh nhận ra trước khi hết luôn có khoảng 20–30 giây cảm giác căng ở bụng dưới và thở gấp – đó là điểm 6–7 của anh. Biết được dấu hiệu đó, anh bắt đầu phanh kịp.",
 vd="Nhật ký nhận diện (riêng tư): Mức 5 – thở nhanh hơn một chút. Mức 6 – thấy nóng, căng bụng dưới. Mức 7 – tim đập mạnh, muốn tăng tốc. Mức 8 – không còn muốn dừng. → Mốc phanh của mình: 6.",
 vn=["**Thoả thuận tín hiệu riêng với vợ** (một cái siết tay, một từ) để báo 'chậm lại' – không phải giải thích dài lúc đó.", "**Coi đây là việc hai người cùng làm**, không phải 'bệnh của anh'."],
 bay=["Đợi đến 8–9 mới phanh – quá muộn.", "Mải quan sát số điểm đến mức căng thẳng – nhận biết nhẹ nhàng thôi.", "Tập vài lần rồi bỏ."],
 pb=["Thang điểm là công cụ chủ quan; mục tiêu là cảm nhận, không phải chính xác tuyệt đối."],
 ad=["Tập trả lời 'mình đang mấy điểm?' trong các buổi tập một mình.", "Ghi dấu hiệu cơ thể của mức 5, 6, 7.", "Chọn mốc phanh (thường là 6).", "Thoả thuận một tín hiệu 'chậm lại' với bạn đời."],
 vs="Không thể phanh khi không biết mình đang chạy bao nhanh; nhận ra vùng 5–7 là kỹ năng nền của mọi kỹ thuật kiểm soát.",
 sl="chỉ biết khi đã quá muộn; phanh ở điểm 8–9; căng thẳng vì đếm điểm.",
 ng=NG + "; liệu pháp hành vi trong tình dục học (Masters & Johnson)"),

dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 3 – Bộ phanh 3 tầng: thở chậm → giảm nhịp, đổi kích thích → dừng hẳn và bóp nhẹ",
 c="Các video gọi bằng nhiều tên (TAB, FBA, dừng – tiếp, ngưng và siết, 3-2-1...) nhưng thực chất là một bộ phanh có 3 tầng, dùng từ nhẹ đến mạnh tuỳ mức hưng phấn: **Tầng 1 – Thở** (mức 5): thở chậm, dài, tập trung vào hơi thở. **Tầng 2 – Giảm và đổi** (mức 5–6): chậm nhịp, nông hơn, đổi sang chăm sóc bạn đời bằng cách khác, hoặc đổi tư thế. **Tầng 3 – Dừng và bóp** (mức 6–7): dừng hẳn, bóp nhẹ (theo kỹ thuật bóp kinh điển) hoặc co cơ sàn chậu 5–10 giây, đợi hưng phấn hạ về 3–4 rồi tiếp tục.",
 vis=dict(bar=dict(t="🛑 Ba tầng phanh – dùng ở mức nào", d=[("Tầng 1 – Thở chậm, tập trung hơi thở", 5, "#0f766e"), ("Tầng 2 – Chậm nhịp, đổi kích thích, đổi tư thế", 6, "#e0a100"), ("Tầng 3 – Dừng hẳn + bóp nhẹ / co cơ 5–10 giây", 7, "#c8102e")], u=" điểm", note="Mức hưng phấn (thang 10) nên dùng từng tầng. Sau tầng 3, đợi về 3–4 rồi mới tiếp tục."),
          ch=[("Thấy mức 5", "thở chậm 3–5 giây vào, 3–5 giây ra"), ("Vẫn lên mức 6", "giảm nhịp, nông hơn, hoặc chuyển sang quan tâm bạn đời bằng cách khác"), ("Chạm mức 7", "dừng hẳn; bóp nhẹ hoặc co cơ sàn chậu 5–10 giây"), ("Hạ về 3–4", "trò chuyện, âu yếm, rồi tiếp tục"), ("Lặp lại", "3–4 vòng trong một lần – mỗi vòng não học thêm cách phanh")], ch_t="🔄 Vòng dừng – tiếp"),
 kn="**Kỹ thuật dừng – tiếp** (James Semans, 1956): dừng kích thích khi gần ngưỡng, đợi giảm, rồi tiếp. **Kỹ thuật bóp** (Masters & Johnson): khi gần ngưỡng, bóp nhẹ vài giây ở phần đầu để giảm phản xạ. Cả hai là liệu pháp hành vi chuẩn, được các hướng dẫn y khoa công nhận.",
 co="Mỗi lần dừng ở mức 6–7 rồi hạ xuống, não 'học' rằng hưng phấn có thể lên xuống mà không phải kết thúc – ngưỡng phản xạ dần cao lên. Thở chậm kích hoạt hệ phó giao cảm (thư giãn), làm chậm tín hiệu. Đổi kích thích giảm lượng tín hiệu đổ về não mà vẫn giữ không khí gần gũi.",
 pha=["Tuần 1–2: tập 3 tầng một mình (bài 8).", "Tuần 3: áp dụng với bạn đời, giải thích trước để cô ấy hiểu và hợp tác.", "Mỗi lần: 3–4 vòng dừng – tiếp.", "Ưu tiên tầng nhẹ: tầng 1–2 đủ thì không cần tầng 3.", "Kiên trì 6–12 tuần: thường thấy kiểm soát tốt hơn rõ."],
 mau=[("Giải thích trước với vợ", "Có lúc anh sẽ dừng lại một chút để kiểm soát – không phải anh mệt hay chán đâu, em cứ âu yếm anh lúc đó nhé."), ("Lúc dừng", "Đợi anh một chút... (ôm, hôn, trò chuyện nhẹ)")],
 cc="(Minh họa) Anh Hùng thử 'dừng – bóp' vài lần thì thấy gượng, vợ tưởng anh mất hứng. Anh nói chuyện trước với vợ, và thay vì dừng hẳn ngay, anh dùng tầng 1–2: thở chậm, đổi sang âu yếm vợ, rồi mới dừng hẳn khi cần. Không khí tự nhiên hơn hẳn; sau 2 tháng anh hầu như chỉ cần tầng 1–2.",
 vd="Một lần 'luyện phanh' mẫu: bắt đầu thong thả → mức 5: thở chậm → mức 6: chậm nhịp, chuyển sang âu yếm → mức 7 (nếu có): dừng, bóp nhẹ 5–10 giây → trò chuyện, hôn → tiếp tục. Lặp 3 vòng.",
 vn=["**Biến khoảng dừng thành khoảng âu yếm** – ôm, hôn, nói lời yêu – để vợ không thấy bị bỏ dở.", "**Không giấu**: vợ hiểu thì hợp tác, không hiểu thì dễ tự ái."],
 bay=["Dừng muộn ở mức 8–9.", "Dừng đột ngột, lạnh lùng – mất không khí.", "Bóp quá mạnh, gây đau.", "Thử một lần không được rồi bỏ."],
 pb=["Kỹ thuật hành vi cần thời gian; một số người cần kết hợp thuốc theo bác sĩ (bài 11).", "Không biến chuyện gần gũi thành buổi 'tập luyện' liên tục – mỗi tuần vẫn nên có những lần thả lỏng, không đặt mục tiêu."],
 ad=["Tập 3 tầng một mình trước 2 tuần.", "Giải thích với bạn đời trước khi áp dụng.", "Ưu tiên tầng nhẹ; chỉ dùng tầng 3 khi cần.", "Kiên trì 6–12 tuần."],
 vs="Mỗi lần phanh thành công ở 6–7 là một lần não học nâng ngưỡng; đó là cách liệu pháp hành vi chữa 'nhanh' tận gốc thay vì chỉ cầm chừng.",
 sl="phanh muộn; dừng lạnh lùng; bỏ sau vài lần.",
 ng=NG + "; Semans 1956; Masters & Johnson – Human Sexual Inadequacy (1970)"),

dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 4 – Cơ PC (Kegel): tập đúng, dùng đúng lúc ở mức 5–7 – có ích nhưng không phải phép màu",
 c="Cơ PC (cơ sàn chậu) là nhóm cơ mình dùng để ngắt dòng nước tiểu giữa chừng. Tập cơ này giúp kiểm soát tốt hơn: khi hưng phấn ở mức 5–7, co cơ 5–10 giây giúp hạ hưng phấn. Các video đúng ở điểm đó, nhưng có 3 điều cần biết: (1) chỉ dùng ngắt dòng tiểu để **nhận ra** cơ, không tập bằng cách ngắt tiểu thường xuyên; (2) co cơ ở mức 9–10 **vô tác dụng** và có thể gây đau; (3) chính một video thừa nhận Kegel chỉ là khoảng 1/10 giải pháp – phản xạ và tâm lý quan trọng hơn.",
 vis=dict(tl=[("Tuần 1–2", "Nhận diện cơ; co 3 giây – nghỉ 3 giây, 10 lần × 3 hiệp/ngày; thở đều, không gồng bụng, mông, đùi"), ("Tuần 3–4", "Co 5 giây – nghỉ 5 giây; thêm 10 lần co nhanh (1 giây)"), ("Tuần 5–8", "Co 10 giây – nghỉ 10 giây; tập ở cả tư thế nằm, ngồi, đứng"), ("Từ tuần 8", "Dùng khi gần gũi ở mức 5–7; duy trì tập 3–4 lần/tuần")], tl_t="🗓️ Lộ trình tập cơ PC 8 tuần",
          wl=(["Nhận diện cơ bằng ngắt tiểu 1–2 lần, sau đó tập khi bàng quang rỗng", "Co và thả lỏng hoàn toàn – thả lỏng quan trọng như co", "Dùng ở mức 5–7", "Tập đều 6–12 tuần"], ["Tập bằng cách ngắt tiểu thường xuyên (hại bàng quang)", "Gồng bụng, mông, nín thở", "Co ở mức 9–10 để 'chặn' – vô tác dụng, có thể đau", "Tập quá nhiều đến mỏi, đau vùng chậu"]), wl_t="⚖️ Tập cơ PC đúng – sai"),
 kn="Cơ sàn chậu nâng đỡ bàng quang, trực tràng và tham gia vào phản xạ phóng tinh. Tập sàn chậu (Kegel) được dùng trong phục hồi chức năng cho cả nam và nữ.",
 co="Một nghiên cứu nhỏ ở Ý (Pastore 2014) cho thấy phần lớn nam giới xuất tinh sớm bẩm sinh tập sàn chậu 12 tuần có cải thiện kiểm soát. Co cơ ở mức 5–7 có thể làm gián đoạn chuỗi tín hiệu phản xạ; nhưng khi đã qua điểm không quay lại (mức 9–10), phản xạ chạy tự động và cơ không 'chặn' được – cố co mạnh chỉ gây khó chịu.",
 pha=["Nhận diện: lần đi tiểu, thử ngắt dòng 1–2 giây – nhóm cơ vừa co chính là cơ PC. Sau đó không tập kiểu này nữa.", "Tập khi bàng quang rỗng, nằm thoải mái, thở đều.", "Theo lộ trình 8 tuần trong hình.", "Chú ý thả lỏng hoàn toàn sau mỗi lần co.", "Khi gần gũi: co nhẹ 5–10 giây ở mức 5–7, kết hợp thở."],
 mau=[("Tự nhắc khi tập", "Co – giữ – thở – thả hết."), ("Lời nhắn cho mình", "Kegel là phụ trợ; thở và tâm lý mới là chính.")],
 cc="(Minh họa) Anh Dũng tập Kegel 200 lần mỗi ngày, gồng cả bụng và mông, sau vài tuần đau vùng chậu mà không thấy cải thiện. Bác sĩ phục hồi chức năng chỉnh lại: co nhẹ, thả lỏng hoàn toàn, 3 hiệp/ngày, kết hợp tập thở và dừng – tiếp. Hai tháng sau anh kiểm soát tốt hơn rõ, và hết đau.",
 vd="Buổi tập 5 phút: nằm ngửa, gối co, thở bụng 1 phút → co 5 giây, nghỉ 5 giây × 10 → co nhanh 1 giây × 10 → thở bụng 1 phút thả lỏng.",
 vn=["**Phụ nữ cũng nên tập**: tốt cho sàn chậu sau sinh, kiểm soát tiểu, và cảm nhận khi gần gũi – vợ chồng có thể cùng tập.", "**Người bị đau vùng chậu, tiểu khó:** khám trước khi tập."],
 bay=["Tập quá nhiều, gồng cả người.", "Ngắt tiểu thường xuyên để tập.", "Co cơ ở mức 9–10.", "Chỉ tập Kegel mà bỏ qua thở, tâm lý."],
 pb=["Kegel giúp phần kiểm soát, không chữa được mọi trường hợp; xuất tinh sớm bẩm sinh nặng thường cần thêm thuốc theo bác sĩ.", "Một số người cơ sàn chậu quá căng (thay vì yếu) – cần tập thả lỏng nhiều hơn tập co."],
 ad=["Nhận diện cơ PC 1 lần bằng ngắt tiểu, rồi thôi.", "Tập theo lộ trình 8 tuần, 3 hiệp/ngày.", "Luôn thả lỏng hoàn toàn sau mỗi lần co.", "Dùng ở mức 5–7, không dùng ở 9–10."],
 vs="Cơ sàn chậu khoẻ và biết dùng đúng lúc giúp phanh tốt hơn – nhưng chỉ là một bánh răng trong bộ máy gồm phản xạ, thở và tâm lý.",
 sl="tưởng Kegel là phép màu; tập sai, gồng cả người; dùng muộn.",
 ng=NG + "; Pastore và cộng sự 2014 (tập sàn chậu cho xuất tinh sớm)"),

dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 5 – Thở để làm chậm hưng phấn: thở trước để hết lo, thở trong khi để giữ ở mức 3–5, thả lỏng thay vì gồng",
 c="Nhiều video nói về thở: thở tam giác (hít 5 – giữ 5 – thở 5), thở hộp (4-4-4-4), thở đồng bộ với nhịp, phát ra âm thanh và thở mạnh khi quá hưng phấn thay vì gồng. Gom lại có 3 lúc dùng thở: **trước khi bắt đầu** – thở sâu chậm 10 nhịp để hạ lo âu; **trong khi** – thở chậm, đều, có thể đồng bộ với nhịp để giữ hưng phấn ở mức 3–5; **khi hưng phấn vọt lên** – thở ra dài, thả lỏng vai, bụng, đùi thay vì gồng cứng.",
 vis=dict(ch=[("Trước khi bắt đầu", "thở bụng sâu, chậm 10 nhịp – hạ lo âu, tim chậm lại"), ("Trong khi – nền", "thở chậm, đều qua mũi; có thể thở ra khi tiến, hít vào khi lùi"), ("Khi lên mức 5", "thở tam giác: hít 4 – giữ 4 – thở ra 4 (hoặc thở hộp 4-4-4-4)"), ("Khi gồng cứng", "thở ra dài, có thể phát ra âm thanh tự nhiên; thả lỏng vai, bụng, đùi"), ("Sau khi dừng", "3–5 nhịp thở bụng sâu để hạ về mức 3–4")], ch_t="🫁 Thở ở từng thời điểm",
          wl=(["Thở chậm, đều, thở ra dài hơn hít vào", "Thả lỏng cơ thể", "Không im lặng nín thở – để hơi thở, âm thanh tự nhiên", "Tập thở hằng ngày để khi cần dùng được ngay"], ["Nín thở, gồng cứng người để 'giữ'", "Thở gấp, nông bằng ngực", "Giữ hơi quá lâu đến chóng mặt", "Chỉ nhớ đến thở khi đã ở mức 8"]), wl_t="⚖️ Thở giúp phanh – thở làm nhanh hơn"),
 kn="Thở chậm là 'cửa sau' duy nhất để con người chủ động điều khiển hệ thần kinh tự động. Hệ giao cảm ('chiến đấu – bỏ chạy') đẩy nhanh giai đoạn phóng tinh; hệ phó giao cảm ('nghỉ ngơi') giữ trạng thái thư giãn, cương cứng ổn định.",
 co="Thở ra chậm kích hoạt dây thần kinh phế vị, làm tim chậm và cơ thể thả lỏng. Tập trung vào nhịp thở cũng chuyển bớt sự chú ý khỏi cảm giác kích thích – tín hiệu về não đỡ dồn dập. Gồng cứng người và nín thở làm ngược lại: tăng căng thẳng, tăng tốc phản xạ.",
 pha=["Mỗi ngày tập thở bụng 5 phút (xem chùm 'Giọng nói & thở bụng' ở mục Kỹ năng sống) để thành thói quen.", "Trước khi gần gũi: 10 nhịp thở sâu chậm.", "Trong khi: giữ thở chậm làm nền; thử thở đồng bộ với nhịp.", "Mức 5: chuyển sang thở tam giác hoặc thở hộp.", "Khi thấy mình gồng: thở ra dài, thả lỏng từng vùng."],
 mau=[("Gợi ý cùng vợ thở trước khi bắt đầu", "Mình nằm ôm nhau thở chậm một lúc đã nhé – anh thích lúc hai đứa thả lỏng thế này."), ("Tự nhủ", "Thở ra dài... thả vai... thả bụng...")],
 cc="(Minh họa) Anh Tuấn mỗi lần căng thẳng là nín thở, gồng cứng người để 'cố giữ' – và lần nào cũng nhanh hơn. Khi chuyển sang ngược lại: thở chậm, để hơi thở và âm thanh tự nhiên, thả lỏng vai và bụng, anh ngạc nhiên thấy mình kiểm soát dễ hơn hẳn. Vợ anh còn nói không khí 'thoải mái, gần gũi hơn' khi anh không im lặng gồng mình nữa.",
 vd="Thở tam giác: hít bằng mũi đếm 1-2-3-4, giữ nhẹ 1-2-3-4, thở ra từ từ 1-2-3-4. Lặp 4–6 vòng. Người có bệnh tim phổi bỏ phần giữ hơi, chỉ hít – thở chậm.",
 vn=["**Thở cùng nhau trước khi bắt đầu** là một cách kết nối, không chỉ là kỹ thuật.", "**Không cần im lặng:** âm thanh, lời nói nhẹ nhàng giúp cả hai thư giãn."],
 bay=["Nín thở gồng mình.", "Giữ hơi quá lâu, chóng mặt.", "Không tập trước nên lúc cần thì quên."],
 pb=["Thở là công cụ hỗ trợ mạnh nhưng không đủ một mình nếu lo âu rất nặng hoặc có nguyên nhân bệnh lý."],
 ad=["Tập thở bụng 5 phút mỗi ngày.", "10 nhịp thở sâu trước khi bắt đầu.", "Thở tam giác/hộp ở mức 5.", "Thả lỏng thay vì gồng khi hưng phấn vọt lên."],
 vs="Hơi thở là cái nút duy nhất mình chủ động bấm được để hạ hệ thần kinh 'chiến đấu' – chính hệ đẩy nhanh phản xạ kết thúc.",
 sl="nín thở, gồng cứng; chỉ nhớ thở khi đã quá muộn; giữ hơi đến chóng mặt.",
 ng=NG + "; Zaccaro và cộng sự 2018 (thở chậm và hệ thần kinh)"),

B51,
dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 6 – Giảm ma sát, chủ động nhịp và tư thế an toàn: đủ bôi trơn, bao vừa cỡ, nhịp nhẹ – đổi nhịp, tránh gãy dương vật",
 c="Độ nhạy cảm phụ thuộc nhiều vào ma sát và tốc độ kích thích. Các video gợi ý: để bạn đời được dạo đầu đủ (đủ ẩm tự nhiên) và dùng thêm chất bôi trơn; đeo bao cao su **đúng cỡ** (không quá chật); nhịp nhẹ, nông, đổi nhịp (kiểu 3 nhịp nhanh – 2 chậm – 1 nghỉ); chọn tư thế mà mình **chủ động được nhịp**. Có một cảnh báo đúng: tư thế người nữ ở trên với chuyển động mạnh, bất ngờ là tư thế hay gặp trong các ca **gãy dương vật** – cấp cứu ngoại khoa.",
 vis=dict(wl=(["Dạo đầu đủ để bạn đời đủ ẩm; thêm chất bôi trơn gốc nước", "Bao cao su đúng cỡ, dùng loại mỏng/có gel nếu thích", "Nhịp nhẹ, đổi nhịp, có khoảng nghỉ", "Tư thế mình chủ động nhịp và góc", "Chậm lại khi đổi tư thế"], ["Vào khi chưa đủ ẩm – ma sát mạnh, đau cho cả hai", "Bao quá chật (tăng kích thích) hoặc quá rộng (dễ tuột)", "Nhịp nhanh, mạnh liên tục từ đầu", "Để chuyển động mạnh, bất ngờ không kiểm soát", "Bỏ bao với người chưa chắc chắn an toàn"]), wl_t="⚖️ Giảm ma sát – an toàn",
          bar=dict(t="⚙️ Những thứ làm tăng – giảm kích thích (minh hoạ tương đối)", d=[("Nhịp nhanh, mạnh liên tục", 9, "#c8102e"), ("Thiếu bôi trơn, bao quá chật", 8, "#c8102e"), ("Nhịp đổi (nhanh – chậm – nghỉ)", 4, "#0f766e"), ("Nhịp nhẹ, nông, chủ động", 3, "#0f766e")], u="/10", note="Càng cao càng đẩy hưng phấn lên nhanh. Thang minh hoạ.")),
 kn="**Gãy dương vật** là rách lớp bao vật hang khi đang cương, thường do bị gập mạnh; dấu hiệu: tiếng 'rắc', đau dữ dội, xẹp nhanh, sưng tím. Phải đến bệnh viện ngay – mổ sớm giúp giảm biến chứng cong, rối loạn cương.",
 co="Tín hiệu kích thích về não tỷ lệ với cường độ và tốc độ ma sát. Bôi trơn đủ và nhịp nhẹ giảm 'lưu lượng' tín hiệu, giúp hưng phấn lên từ từ. Khi mình chủ động nhịp, mình phanh được ngay; khi để bạn đời chủ động hoàn toàn, khó phanh kịp – và với chuyển động mạnh, nguy cơ chấn thương tăng.",
 pha=["Dành thời gian dạo đầu tập trung vào bạn đời (bài 10).", "Chuẩn bị sẵn chất bôi trơn gốc nước (tương thích bao cao su).", "Chọn bao đúng cỡ; thử vài loại để tìm loại thoải mái.", "Bắt đầu nhịp nhẹ, thong thả; đổi nhịp, có nghỉ.", "Chọn tư thế mình chủ động; khi bạn đời ở trên – đi chậm, kiểm soát góc, tránh rút ra hẳn rồi ấn mạnh."],
 mau=[("Gợi ý dùng bôi trơn", "Mình dùng thêm gel cho cả hai thoải mái hơn nhé."), ("Khi đổi nhịp", "Chậm thôi em, anh muốn tận hưởng lâu hơn với em.")],
 cc="(Minh họa) Anh Long luôn dùng loại bao 'ôm sát' vì nghĩ an toàn hơn, và lần nào cũng thấy quá nhạy cảm. Bác sĩ khuyên đo và chọn đúng cỡ, dùng thêm gel bôi trơn – kích thích bớt dồn dập, cả hai thoải mái hơn. Một người bạn của anh thì phải nhập viện mổ vì gãy dương vật khi vợ chuyển động mạnh, bất ngờ – từ đó anh luôn nhắc 'đi chậm khi đổi tư thế'.",
 vd="Nhịp 3-2-1 trong video: 3 nhịp nhanh vừa, 2 nhịp chậm, 1 nhịp nghỉ – lặp lại. Ý tưởng đúng: không giữ một nhịp nhanh liên tục. Không cần đếm cứng nhắc – cảm nhận và đổi nhịp tự nhiên.",
 vn=["**Nói chuyện về bao cao su và bôi trơn** là bình thường, không ngại.", "**An toàn trước, kỹ năng sau:** dùng bao với người chưa chắc chắn an toàn; vợ chồng cân nhắc biện pháp tránh thai phù hợp."],
 bay=["Chọn bao 'rộng hơn' cho đỡ nhạy – dễ tuột, mất an toàn; đúng cỡ mới đúng.", "Dầu ăn, kem dưỡng gốc dầu với bao cao su latex – làm rách bao.", "Bỏ qua dấu hiệu chấn thương."],
 pb=["Kem, xịt gây tê tại chỗ có thể giảm nhạy cảm nhưng nên theo hướng dẫn bác sĩ, dùng đúng cách để không làm tê cả bạn đời (bài 11).", "Mỗi cặp một khác – tư thế 'tốt nhất' là tư thế cả hai thoải mái và mình kiểm soát được."],
 ad=["Chuẩn bị chất bôi trơn gốc nước.", "Chọn bao cao su đúng cỡ.", "Bắt đầu nhịp nhẹ, đổi nhịp, có nghỉ.", "Chọn tư thế mình chủ động; đi chậm khi đổi tư thế."],
 vs="Giảm ma sát và chủ động nhịp làm tín hiệu về não lên từ từ – có thời gian phanh; đồng thời an toàn hơn cho cả hai.",
 sl="thiếu bôi trơn; bao sai cỡ; nhịp nhanh liên tục; để chuyển động mạnh không kiểm soát.",
 ng=NG + "; Barros và cộng sự 2017 (tư thế và gãy dương vật); EAU – chấn thương dương vật"),

dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 7 – Tâm lý: thoát vòng 'càng lo càng nhanh', vượt 'ngưỡng 3 phút đầu', không phụ thuộc rượu bia",
 c="Nhiều video nhấn mạnh: càng lo càng nhanh; càng tập trung vào cảm giác của 'cậu nhỏ' càng nhanh; im lặng căng thẳng làm mọi thứ tệ hơn; 3 phút đầu là khó nhất – qua được thì dễ kéo dài hơn. Đúng: lo âu kích hoạt hệ thần kinh giao cảm – chính hệ điều khiển phóng tinh. Cách thoát: hạ kỳ vọng, chuyển sự chú ý sang bạn đời và toàn cơ thể (không chỉ một chỗ), trò chuyện, thả lỏng, và hiểu rằng 3 phút đầu cần đi chậm nhất.",
 vis=dict(ch=[("Lần trước nhanh", "xấu hổ, tự trách"), ("Lần này lo trước", "sợ 'lại nhanh' → hệ giao cảm bật"), ("Hưng phấn vọt", "lo âu + kích thích → lên 8 rất nhanh"), ("Lại nhanh", "củng cố niềm tin 'mình yếu'"), ("Thoát vòng", "hạ kỳ vọng, thở, trò chuyện, chú ý bạn đời, đi chậm 3 phút đầu")], ch_t="🔁 Vòng xoáy lo âu – và cách thoát",
          tl=[("Trước khi bắt đầu", "thở chậm, âu yếm, trò chuyện – không nghĩ đến đồng hồ"), ("Phút 0–1", "đi thật chậm, nhịp nhẹ; chú ý hơi thở và bạn đời"), ("Phút 1–3", "'ngưỡng khó' – dùng phanh tầng 1–2 sớm, đừng tăng tốc"), ("Sau phút 3", "hưng phấn ổn định hơn; tiếp tục quan sát mức 5–7"), ("Sau khi kết thúc", "ôm, nói chuyện – dù nhanh hay chậm")], tl_t="⏳ Vượt 3 phút đầu"),
 kn="Liệu pháp 'tập trung cảm giác' (sensate focus) của Masters & Johnson: cặp đôi tạm gác mục tiêu 'kết quả', chỉ chạm, âu yếm, cảm nhận – để gỡ áp lực thành tích. Đây là nền tảng của nhiều liệu pháp tình dục hiện đại.",
 co="Khi đặt mục tiêu 'phải lâu', não chuyển sang chế độ 'thi đấu' – căng thẳng, quan sát bản thân liên tục (người ta gọi là 'đứng xem chính mình'). Chuyển sự chú ý ra ngoài (bạn đời, toàn cơ thể, hơi thở) giảm cả lo âu lẫn mức kích thích tập trung ở một chỗ. Rượu làm chậm phản xạ tạm thời, nhưng làm giảm cương, giảm cảm xúc và tạo phụ thuộc – các video cũng cảnh báo.",
 pha=["Trò chuyện với bạn đời về nỗi lo – nói ra làm nó nhẹ đi.", "Một vài lần mỗi tháng: gần gũi không đặt mục tiêu, chỉ âu yếm (sensate focus).", "Khi bắt đầu: chú ý vào bạn đời, vào toàn bộ cơ thể (chân, tay, bụng, hơi thở).", "3 phút đầu: đi chậm nhất, phanh sớm.", "Sau mỗi lần: không tự trách; ghi lại điều làm tốt.", "Thói quen thủ dâm vội, lén lút lâu năm: thay bằng luyện tập chậm, có ý thức (bài 8)."],
 mau=[("Nói với vợ về nỗi lo", "Thật ra anh hay lo mình nhanh nên càng căng. Em đừng nghĩ gì nhé, mình cứ thong thả với nhau."), ("Câu của vợ giúp chồng bớt lo (gợi ý)", "Em thích được anh ôm và gần anh – không cần lâu đâu.")],
 cc="(Minh họa) Anh Bình mỗi lần gần vợ là trong đầu chỉ có câu 'đừng nhanh, đừng nhanh' – và lần nào cũng nhanh. Hai vợ chồng thử một tháng 'không đặt mục tiêu': chỉ âu yếm, trò chuyện, không cần đi đến cùng. Áp lực tan dần. Khi quay lại bình thường, anh đi thật chậm 3 phút đầu, chú ý vào vợ thay vì vào mình – thời gian tăng rõ mà không cần mẹo gì đặc biệt.",
 vd="Bảng tự hỏi sau mỗi lần (không tự trách): Mình có lo trước không (1–10)? Mình có đi chậm 3 phút đầu không? Mình chú ý vào đâu – bản thân hay bạn đời? Điều gì làm tốt hơn lần trước?",
 vn=["**Chồng nhanh không phải lỗi của ai** – vợ chồng cùng gỡ áp lực thì nhanh cải thiện hơn.", "**Đừng dùng lời chê** khi người kia đang cố gắng – lời chê làm vòng lo âu chặt thêm."],
 bay=["Uống rượu cho 'lâu' – lâu dần hại cương và hại sức khoẻ.", "Cố nghĩ chuyện khác hoàn toàn (đếm số, nghĩ việc) liên tục – mất kết nối với bạn đời; chỉ dùng thoáng qua khi cần.", "Im lặng căng thẳng suốt."],
 pb=["Lo âu nặng, trầm cảm, mâu thuẫn vợ chồng kéo dài cần gặp chuyên gia tâm lý, tư vấn tình dục – kỹ thuật một mình không đủ.", "Một số video khuyên 'nghĩ chuyện khác' – có ích ngắn hạn nhưng nếu lạm dụng sẽ làm mất cảm xúc, mất kết nối."],
 ad=["Nói với bạn đời về nỗi lo của mình.", "Thử vài lần gần gũi không đặt mục tiêu mỗi tháng.", "Đi chậm nhất trong 3 phút đầu.", "Không dùng rượu bia làm 'thuốc'."],
 vs="Lo âu là chất xúc tác mạnh nhất của 'nhanh'; gỡ áp lực thành tích và chuyển sự chú ý sang bạn đời giải quyết được phần gốc mà kỹ thuật cơ học không chạm tới.",
 sl="tự trách sau mỗi lần; dùng rượu; im lặng gồng mình; cấm đoán và chê bai.",
 ng=NG + "; Masters & Johnson – sensate focus; Barlow 1986 (lo âu và chức năng tình dục)"),

dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 8 – Luyện tập một mình ở nhà: tập phản xạ có ý thức, bôi trơn đủ, không vội – và thể thao kèm đếm nhịp, thư giãn cơ",
 c="Nhiều video có bài tập ở nhà: tập dừng – tiếp một mình với bôi trơn để không bị đau rát; tập thể thao (chạy, nhảy dây) kèm đếm nhịp để rèn sự tập trung; bài thư giãn toàn thân (nằm, thả lỏng từng nhóm cơ, cảm nhận cơ thể). Ý chung đúng: luyện một mình giúp não học phanh khi không có áp lực. Nguyên tắc: chậm, có ý thức, nhận diện thang 10 điểm, dừng ở 6–7, không vội vàng lén lút. Một số điều trong video không cần thiết hoặc phóng đại (cấm xuất tinh tuyệt đối 1 tháng, 200 lần mỗi buổi, nước ấm 34–35 độ).",
 vis=dict(tl=[("Tuần 1–2", "3 buổi/tuần, 15 phút: tập nhận diện mức 5–7, dừng ở 6, đợi về 3–4, lặp 3 lần"), ("Tuần 3–4", "Thêm thở tam giác ở mức 5 và co cơ PC ở mức 6–7"), ("Tuần 5–6", "Kéo dài thời gian ở mức 5–6 mà không vượt; ít dừng hẳn hơn"), ("Tuần 7–8", "Áp dụng với bạn đời; luyện một mình 1 buổi/tuần để duy trì")], tl_t="🗓️ Lộ trình luyện một mình 8 tuần",
          wl=(["Riêng tư, thoải mái, không vội", "Đủ chất bôi trơn – tránh rát, sưng", "Nhận diện điểm, dừng ở 6–7", "Thể thao 30 phút/ngày, thư giãn cơ trước ngủ"], ["Vội vàng, lén lút – củng cố phản xạ nhanh", "Ma sát khô đến đau rát", "Nhìn hình ảnh kích thích mạnh liên tục", "Đặt mục tiêu con số phóng đại (200 lần, 20 phút trong 7 ngày)"]), wl_t="⚖️ Luyện tập đúng – sai"),
 kn="Đây là phiên bản tự tập của liệu pháp hành vi mà bác sĩ nam học hướng dẫn: luyện dừng – tiếp một mình trước, sau đó mới áp dụng với bạn đời. Kèm theo: tập thể dục đều và thư giãn cơ tiến dần (progressive muscle relaxation) để giảm lo âu nền.",
 co="Não học bằng lặp lại có ý thức: mỗi buổi tập dừng ở mức 6–7 là một lần 'ghi đè' đường mòn phản xạ nhanh. Không có người khác nên không có áp lực thành tích – học nhanh hơn. Thể thao đều đặn cải thiện tuần hoàn, hormone, giảm lo âu; đếm nhịp khi tập rèn khả năng chú ý vào hơi thở, nhịp.",
 pha=["Chọn thời gian riêng tư, không vội, 15 phút.", "Dùng chất bôi trơn đủ, bắt đầu chậm.", "Tự hỏi mức mấy; dừng ở 6, thở, đợi về 3–4, tiếp tục; lặp 3 lần.", "Từ tuần 3 thêm thở và co cơ PC.", "Mỗi ngày: thể thao 30 phút (chạy, nhảy dây, bơi) và 5 phút thư giãn cơ trước ngủ.", "Không cần cấm tuyệt đối việc kết thúc – sau buổi tập kết thúc bình thường là được."],
 mau=[("Câu tự nhắc khi tập", "Chậm. Mấy điểm? Sáu – dừng, thở."), ("Ghi chép sau buổi tập", "Hôm nay dừng 3 lần, lần 2 nhận ra muộn (mức 7). Lần sau dừng sớm hơn.")],
 cc="(Minh họa) Anh Khoa từ thời sinh viên quen kiểu vội vàng, lén lút. Bác sĩ giải thích thói quen đó có thể củng cố phản xạ nhanh, và hướng dẫn anh tập ngược lại: chậm, có ý thức, dừng ở mức 6, dùng bôi trơn. Kèm chạy bộ mỗi sáng. Sau 8 tuần, anh nhận ra mức 6 rất rõ và kiểm soát tốt hơn hẳn với vợ.",
 vd="Bài thư giãn cơ 5 phút (theo video, chỉnh lại): nằm thoải mái, nhắm mắt → thở bụng 1 phút → lần lượt nắm chặt bàn tay 3 giây rồi thả, quắp ngón chân 3 giây rồi thả, gồng bụng 3 giây rồi thả → cảm nhận sự thả lỏng lan khắp người → thở chậm 1 phút.",
 vn=["**Có thể nói với vợ rằng mình đang tập** – nhiều người vợ ủng hộ khi hiểu mục đích.", "**Giữ riêng tư, lành mạnh** – không dùng nội dung bạo lực, phi pháp."],
 bay=["Tập vội vàng như thói quen cũ.", "Ma sát khô gây sưng, rát – video cũng cảnh báo phải dùng bôi trơn.", "Mục tiêu con số quá cao, nản khi không đạt."],
 pb=["Một số video khuyên 'tuyệt đối không xuất tinh 1 tháng' – không cần thiết; điều quan trọng là luyện phản xạ chậm, có ý thức.", "Mẹo 'tắm nước ấm 34–35 độ để quen nhiệt' không có bằng chứng – không cần."],
 ad=["3 buổi luyện tập/tuần theo lộ trình 8 tuần.", "Luôn dùng đủ chất bôi trơn.", "Thể thao 30 phút mỗi ngày.", "Thư giãn cơ 5 phút trước khi ngủ."],
 vs="Luyện một mình không áp lực giúp não học phanh nhanh nhất; cộng thể thao và thư giãn để giảm lo âu nền.",
 sl="tập vội; không bôi trơn; tin các con số phóng đại.",
 ng=NG + "; Jacobson – thư giãn cơ tiến dần; EAU – liệu pháp hành vi"),

dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 9 – Nền thể lực: máu lưu thông, ngủ, tập, ăn uống – cảnh giác thuốc 'tăng testosterone gấp 10', 'bí quyết vua chúa'",
 c="Các video nói: sinh lý phụ thuộc vào lưu thông máu (oxit nitric, L-arginine, chất chống oxy hoá) và hormone testosterone (kẽm, ngủ trước 11 giờ, tập thể thao); kể chuyện vua Càn Long xoa bóp, ăn uống điều độ. Ý nền đúng: cương cứng là chuyện mạch máu – cái gì tốt cho tim mạch thì tốt cho sinh lý. Nhưng các con số 'gấp 10 lần', 'công thức thần kỳ' là quảng cáo; chuyện vua chúa là giai thoại. Đường đi chắc chắn: ngủ đủ, tập đều, giữ cân, ăn đủ chất, bỏ thuốc lá, hạn chế rượu, khám bệnh mạn tính.",
 vis=dict(bar=dict(t="💪 Thứ có bằng chứng tốt cho sinh lý nam (mức độ tương đối, minh hoạ)", d=[("Tập thể dục đều (tim mạch + sức mạnh)", 9, "#0f766e"), ("Giảm mỡ bụng, giữ cân", 8, "#0f766e"), ("Ngủ đủ 7–8 giờ", 8, "#0f766e"), ("Bỏ thuốc lá, hạn chế rượu", 8, "#0f766e"), ("Ăn đủ đạm, kẽm, rau quả", 6, "#1d6fb8"), ("Thực phẩm chức năng 'tăng sinh lý' quảng cáo", 2, "#c8102e")], u="/10", note="Thang minh hoạ dựa trên mức bằng chứng chung; thực phẩm chức năng không rõ nguồn có thể chứa thuốc ẩn nguy hiểm."),
          ch=[("Tim mạch khoẻ", "máu lưu thông tốt → cương cứng ổn định, bền"), ("Hormone cân bằng", "ngủ đủ, tập sức mạnh, giữ cân → testosterone ổn định"), ("Thần kinh bình ổn", "ít căng thẳng, ít rượu → phản xạ dễ kiểm soát"), ("Sức bền", "thể lực tốt → không mệt, không vội"), ("Kết quả", "kỹ thuật kiểm soát phát huy hiệu quả")], ch_t="🔗 Nền thể lực đỡ cho kỹ năng"),
 kn="Testosterone giảm dần khoảng 1% mỗi năm sau tuổi 30–40, nhưng thiếu ngủ, béo bụng, ít vận động làm giảm nhanh hơn nhiều. Rối loạn cương thường là dấu hiệu sớm của bệnh tim mạch, tiểu đường – nên là lý do đi khám.",
 co="Cương cứng cần mạch máu giãn tốt (nhờ oxit nitric) để máu dồn vào và giữ lại. Xơ vữa, huyết áp cao, tiểu đường, thuốc lá làm hỏng lớp nội mạc mạch máu. Tập thể dục cải thiện chức năng nội mạc; ngủ sâu là lúc cơ thể tiết testosterone nhiều nhất.",
 pha=["Tập 150 phút/tuần tim mạch + 2 buổi sức mạnh (bài chân, lưng ở mục Sức khoẻ).", "Ngủ 7–8 giờ, trước 23 giờ.", "Giữ vòng bụng dưới 90 cm (nam, người châu Á).", "Ăn đủ đạm (trứng, thịt nạc, cá, đậu), rau xanh, trái cây; hải sản, các loại hạt cho kẽm.", "Bỏ thuốc lá, hạn chế rượu bia.", "Khám định kỳ: huyết áp, đường huyết, mỡ máu; khám nam khoa nếu cương yếu."],
 mau=[("Rủ vợ cùng thay đổi", "Mình cùng đi bộ buổi tối, ngủ sớm hơn nhé – vừa khoẻ vừa có thời gian cho nhau."), ("Từ chối mời mua thuốc trôi nổi", "Cảm ơn, có vấn đề gì tôi sẽ hỏi bác sĩ.")],
 cc="(Minh họa) Anh Tâm 45 tuổi mua 'thuốc bổ thận tráng dương' trên mạng, uống thấy 'hiệu quả' nhưng hay đau đầu, tim đập nhanh. Đi khám mới biết loại đó có thể trộn thuốc cường dương không công bố, nguy hiểm với người huyết áp cao như anh. Bác sĩ cho anh bỏ thuốc, điều trị huyết áp, giảm 6 kg, chạy bộ, bỏ thuốc lá – 4 tháng sau sinh lý cải thiện rõ mà không cần thuốc trôi nổi.",
 vd="Chuyện vua Càn Long sống thọ, khoẻ đến già là giai thoại lịch sử khó kiểm chứng. Bài học dùng được: vận động, xoa bóp, ăn uống điều độ, ngủ nghỉ – chính là những thói quen y học hiện đại khuyên.",
 vn=["**Vợ chồng cùng tập, cùng ăn lành mạnh** vừa tốt cho sinh lý vừa tốt cho tình cảm.", "**Cương yếu ở tuổi 40–50** nên khám tim mạch, tiểu đường – đừng chỉ tìm thuốc."],
 bay=["Mua thực phẩm chức năng, 'thuốc gia truyền' trôi nổi – có thể chứa thuốc ẩn gây tụt huyết áp, đột quỵ.", "Tự dùng thuốc cường dương khi có bệnh tim hoặc đang dùng nitrat.", "Tin các công thức 'gấp 10 lần'."],
 pb=["Một số người thiếu testosterone thật (xét nghiệm) cần điều trị theo bác sĩ – không tự bổ sung hormone.", "Thuốc cường dương kê đơn an toàn khi bác sĩ chỉ định; nguy hiểm khi tự dùng."],
 ad=["Tập 150 phút/tuần + 2 buổi sức mạnh.", "Ngủ 7–8 giờ, trước 23 giờ.", "Bỏ thuốc lá, hạn chế rượu.", "Khám huyết áp, đường huyết, mỡ máu; không mua thuốc sinh lý trôi nổi."],
 vs="Sinh lý là chuyện mạch máu và hormone; thói quen sống tốt cho tim mạch là 'thuốc' bền và an toàn nhất, kỹ thuật kiểm soát đứng trên nền đó.",
 sl="tìm thuốc thần kỳ; bỏ qua ngủ, tập, cân nặng; tin giai thoại.",
 ng=NG + "; Hội Tiết niệu Hoa Kỳ (AUA) – rối loạn cương; Cục Quản lý Dược Việt Nam – cảnh báo thực phẩm chức năng trộn chất cấm"),

dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 10 – Bạn đời mới là trung tâm: điều phụ nữ thật sự cần không chỉ là thời gian – hỏi, lắng nghe, dạo đầu, quan tâm vùng nhạy cảm riêng",
 c="Nhiều video có phần 'làm bạn gái hạnh phúc'. Ý đúng và quan trọng nhất trong đó: **mỗi người phụ nữ khác nhau**, phải trò chuyện để biết vùng nào nhạy cảm, thích gì, theo thứ tự ưu tiên nào; dạo đầu đủ và nhẹ nhàng; vệ sinh tay, cắt móng tay; không bắt chước phim. Nghiên cứu cho thấy phần lớn phụ nữ cần sự kích thích vùng nhạy cảm bên ngoài (âm vật) để đạt khoái cảm – chỉ thời gian dài là không đủ. Vì vậy, người chồng biết quan tâm, hỏi và lắng nghe thường làm vợ thoả mãn hơn người chỉ 'lâu'.",
 vis=dict(bar=dict(t="💗 Phụ nữ cần gì để thoả mãn (theo khảo sát Herbenick 2018, minh hoạ)", d=[("Chỉ cần giao hợp là đủ", 18, "#6b7280"), ("Cần thêm kích thích vùng nhạy cảm bên ngoài", 37, "#c8102e"), ("Kích thích bên ngoài giúp tốt hơn", 36, "#e0a100"), ("Khác / không đạt", 9, "#1d6fb8")], u="%", note="Khảo sát hơn 1.000 phụ nữ Mỹ: chỉ khoảng 18% nói giao hợp đơn thuần là đủ. Bài học: quan tâm, hỏi và chăm sóc quan trọng hơn số phút."),
          ch=[("Trò chuyện", "hỏi thích gì, không thích gì – ngoài giờ gần gũi, không phán xét"), ("Chuẩn bị", "vệ sinh, tay sạch, móng cắt ngắn; không gian riêng tư, ấm áp"), ("Dạo đầu", "ôm, hôn, vuốt ve chậm rãi; ưu tiên vùng cô ấy thích"), ("Lắng nghe khi gần gũi", "để ý hơi thở, phản ứng; hỏi 'thế này được không?'"), ("Sau đó", "ôm, nói chuyện – phần nhiều phụ nữ nhớ nhất")], ch_t="💞 Năm bước quan tâm bạn đời"),
 kn="Với người chồng 'nhanh', có một chiến lược thông minh mà video cũng gợi ý: dành nhiều thời gian dạo đầu tập trung vào vợ (bằng tay, bằng sự âu yếm) để cô ấy được thoả mãn – trong khi bản thân không bị kích thích quá nhiều. Như vậy không cần 'lâu' mới làm vợ hạnh phúc.",
 co="Khoái cảm của phụ nữ gắn chặt với cảm giác an toàn, được quan tâm, không vội và sự kích thích đúng vùng nhạy cảm – mỗi người một khác. Hỏi và lắng nghe là cách duy nhất để biết. Sự đồng thuận và thoải mái là điều kiện của mọi thứ.",
 pha=["Chọn lúc thoải mái (không phải trên giường) để hỏi vợ: em thích gì, điều gì làm em không thoải mái.", "Cắt móng tay, rửa tay sạch, giữ vệ sinh trước khi gần gũi.", "Dạo đầu chậm, đủ lâu, ưu tiên những gì vợ thích.", "Hỏi nhẹ nhàng trong lúc gần gũi; dừng ngay khi cô ấy không thoải mái.", "Sau khi xong: ôm, trò chuyện, cảm ơn."],
 mau=[("Hỏi vợ (ngoài giờ gần gũi)", "Anh muốn em thấy thoải mái và hạnh phúc hơn. Em thích anh làm gì nhất? Có gì em không thích, cứ nói anh nhé."), ("Hỏi trong lúc gần gũi", "Thế này em thấy dễ chịu không?"), ("Sau khi gần gũi", "Anh thích lúc ôm em thế này.")],
 cc="(Minh họa) Anh Phong luôn tự ti vì 'không lâu' và mua đủ thứ thuốc. Một hôm vợ anh nói thật: cô ít quan tâm số phút, chỉ buồn vì anh 'vào việc' ngay và xong là quay lưng ngủ. Anh đổi cách: dạo đầu lâu hơn, hỏi vợ thích gì, sau đó ôm và nói chuyện. Vợ anh nói đó là thời gian hạnh phúc nhất từ khi cưới – dù thời gian 'chính' của anh gần như không đổi.",
 vd="Danh sách 'bản đồ riêng' (cùng nhau lập, giữ kín): những vùng em thích được chạm; tốc độ em thích (chậm/nhanh); điều em không thích; lời nói em thích nghe; điều em muốn sau khi xong.",
 vn=["**Đồng thuận là trên hết:** mọi điều đều cần cả hai thoải mái, có thể dừng bất cứ lúc nào.", "**Sau sinh, mệt mỏi, căng thẳng:** nhu cầu của vợ thay đổi – hỏi lại, kiên nhẫn."],
 bay=["Bắt chước phim người lớn – thô bạo, nhanh, không hỏi.", "Tay bẩn, móng dài – gây đau, viêm nhiễm.", "Coi thời gian là thước đo duy nhất.", "Xong là quay lưng ngủ."],
 pb=["Mỗi phụ nữ khác nhau – không có 'công thức chung' cho tất cả, kể cả số liệu khảo sát.", "Đau khi gần gũi kéo dài, khô rát nhiều: vợ nên khám phụ khoa – có thể có nguyên nhân cần điều trị."],
 ad=["Hỏi vợ điều cô ấy thích – ngoài giờ gần gũi.", "Giữ vệ sinh, cắt móng tay.", "Dạo đầu chậm, đủ lâu, tập trung vào vợ.", "Sau khi xong: ôm và trò chuyện."],
 vs="Sự thoả mãn của phụ nữ đến từ an toàn, quan tâm và đúng điều cô ấy thích – hỏi và lắng nghe làm được nhiều hơn mọi mẹo kéo dài thời gian.",
 sl="chỉ lo thời gian; bắt chước phim; không hỏi; quên chăm sóc sau đó.",
 ng=NG + "; Herbenick và cộng sự 2018 (Journal of Sex & Marital Therapy); Emily Nagoski – Come As You Are"),

dict(cat=C, sub=S, kind="tool", vn_t=VN,
 t="Bài 11 – Khi nào cần gặp bác sĩ, các cách điều trị y khoa, và lộ trình 8 tuần tổng hợp",
 c="Phần lớn trường hợp cải thiện được bằng luyện tập (bài 2–8), thể lực (bài 9) và sự quan tâm của hai vợ chồng (bài 10). Nhưng cần gặp bác sĩ nam học/tiết niệu khi: từ lần đầu đã kết thúc trong khoảng 1 phút; mới nhanh gần đây một cách đột ngột; kèm cương yếu, đau, tiểu buốt, tiết dịch lạ; hoặc tập đều 3 tháng không đỡ. Bác sĩ có thể kê thuốc uống, thuốc xịt hoặc kem gây tê tại chỗ, điều trị nguyên nhân (viêm tiền liệt tuyến, tuyến giáp, rối loạn cương), và kết hợp liệu pháp tâm lý – hiệu quả cao hơn tự tập một mình.",
 vis=dict(tl=[("Tuần 1–2", "Đọc bài 1–2; tự theo dõi; tập thở 5 phút/ngày; bắt đầu Kegel; luyện một mình 3 buổi/tuần (nhận diện mức 5–7)"), ("Tuần 3–4", "Bộ phanh 3 tầng khi luyện một mình; nói chuyện với vợ; thử vài lần 'không đặt mục tiêu'"), ("Tuần 5–6", "Áp dụng với vợ: đi chậm 3 phút đầu, phanh tầng 1–2, bôi trơn, bao đúng cỡ; dạo đầu tập trung vào vợ"), ("Tuần 7–8", "Ít cần phanh tầng 3; duy trì Kegel, thể thao, ngủ; đánh giá cùng vợ"), ("Sau 8–12 tuần", "Không cải thiện, hoặc có dấu hiệu bất thường: gặp bác sĩ nam học")], tl_t="🗓️ Lộ trình 8 tuần tổng hợp",
          wl=(["Bác sĩ nam học, tiết niệu ở bệnh viện có chuyên khoa", "Thuốc kê đơn có nghiên cứu, theo chỉ định", "Kết hợp thuốc + liệu pháp hành vi + tư vấn tâm lý", "Khám cả bệnh nền (tim mạch, tiểu đường, tuyến giáp)"], ["Phòng khám 'chữa yếu sinh lý' quảng cáo cam kết khỏi 100%", "Thuốc, rượu ngâm, 'bí phương' trôi nổi", "Khoá học online hứa '20 phút trong 7 ngày'", "Tự dùng thuốc kê đơn không qua khám"]), wl_t="⚖️ Tìm giúp đỡ đúng chỗ"),
 kn="Các lựa chọn điều trị theo hướng dẫn y khoa (EAU, AUA): liệu pháp hành vi (dừng – tiếp, bóp, tập sàn chậu); thuốc gây tê tại chỗ dạng xịt/kem; thuốc uống kê đơn làm chậm phản xạ (như dapoxetine hoặc một số thuốc chống trầm cảm liều thấp – chỉ khi bác sĩ chỉ định vì có tác dụng phụ, tương tác thuốc); điều trị rối loạn cương đi kèm; tư vấn tâm lý – tình dục cho cả cặp.",
 co="Xuất tinh sớm có liên quan đến chất dẫn truyền thần kinh serotonin – vì vậy một số thuốc tác động lên serotonin làm chậm phản xạ. Thuốc tê tại chỗ giảm tín hiệu cảm giác. Kết hợp thuốc với luyện tập giúp vừa có kết quả sớm vừa học được kỹ năng để giảm phụ thuộc thuốc về sau.",
 pha=["Ghi lại tình trạng: bắt đầu từ khi nào, thường bao lâu, có kèm cương yếu, đau, tiểu buốt không.", "Chọn bác sĩ nam học/tiết niệu ở bệnh viện có chuyên khoa.", "Nói thẳng, đầy đủ – bác sĩ gặp chuyện này hằng ngày.", "Hỏi rõ tác dụng phụ, cách dùng thuốc, tương tác với thuốc đang dùng.", "Tiếp tục luyện tập và tham gia tư vấn cùng vợ nếu được."],
 mau=[("Mở lời với bác sĩ", "Thưa bác sĩ, tôi muốn khám về chuyện kết thúc quá sớm khi gần gũi – tình trạng này từ khoảng ... và thường chỉ khoảng ... phút."), ("Rủ vợ cùng đi tư vấn", "Anh muốn mình cùng đi gặp bác sĩ tư vấn – để hai đứa hiểu nhau hơn, không phải lỗi của ai.")],
 cc="(Minh họa) Anh Minh tự tập nhiều tháng nhưng vẫn chỉ khoảng 1 phút từ lần đầu tiên. Bác sĩ nam học chẩn đoán xuất tinh sớm bẩm sinh, kê thuốc uống trước khi gần gũi kèm hướng dẫn luyện tập dừng – tiếp. Sau 3 tháng, anh kiểm soát được và bác sĩ giảm dần thuốc. Anh tiếc vì đã mất 2 năm và nhiều tiền cho 'thuốc gia truyền' trước đó.",
 vd="Phiếu chuẩn bị đi khám: Từ khi nào? Thường bao lâu? Có kiểm soát được chút nào? Cương có tốt không? Có đau, tiểu buốt, tiết dịch? Đang dùng thuốc gì? Có bệnh tim, huyết áp, tiểu đường, tuyến giáp? Vợ có phiền lòng không?",
 vn=["**Đi khám không có gì xấu hổ** – đó là chăm lo cho hạnh phúc gia đình.", "**Vợ có thể đi cùng** – nhiều bác sĩ khuyến khích tư vấn cho cả cặp."],
 bay=["Ngại, trì hoãn nhiều năm.", "Tin quảng cáo 'cam kết khỏi 100%', 'không cần thuốc, không tái phát'.", "Tự mua thuốc kê đơn trên mạng."],
 pb=["Thuốc có thể có tác dụng phụ (buồn nôn, chóng mặt...) và tương tác – chỉ dùng theo bác sĩ.", "Mục tiêu điều trị là cả hai thoả mãn, kiểm soát được – không phải đạt một con số thời gian nhất định."],
 ad=["Theo lộ trình 8 tuần tổng hợp.", "Chuẩn bị phiếu thông tin trước khi khám.", "Gặp bác sĩ nam học nếu có dấu hiệu bất thường hoặc 3 tháng không cải thiện.", "Không mua thuốc, 'bí phương' trôi nổi."],
 vs="Luyện tập giải quyết được phần lớn trường hợp; phần còn lại có điều trị y khoa hiệu quả – đi đúng chỗ thì nhanh hơn, rẻ hơn và an toàn hơn tự mò.",
 sl="ngại đi khám; tin quảng cáo; tự dùng thuốc kê đơn.",
 ng=NG + "; AUA/SMSNA – Disorders of Ejaculation guideline (2020); EAU Guidelines on Sexual and Reproductive Health"),
]
