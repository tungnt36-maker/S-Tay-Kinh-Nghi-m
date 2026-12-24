# -*- coding: utf-8 -*-
# Mục r_tuduy, nhóm Chu kỳ: (1) Không để mất tiền; (2) Hai ông có siêu phàm không. Thêm vào cuối mảng T, chạy lại thì thay bài cũ.
import json
from m24_ly_gia_thanh_buffett import INDEX, DO, XANH, TIM, LAM, vien, khung, ul, bang, so_do

MO = '<div style="display:flex;flex-direction:column;gap:16px;font-size:16.5px;line-height:1.65;color:var(--ink);text-align:left">'


def rut_ra(y, *hoi):
    return ('<div style="background:rgba(255,190,0,.18);border-radius:10px;padding:12px 14px"><div style="font-weight:700;margin-bottom:4px">🌱 Điều rút ra</div>'
            f'<div style="font-weight:600">{y}</div><div style="margin-top:10px;font-weight:700">Tự hỏi mình:</div>'
            '<ul style="margin:4px 0 0;padding-left:20px;font-style:italic">' + "".join(f'<li style="margin:4px 0">{x}</li>' for x in hoi) + "</ul></div>")


def cuoi(x):
    return f'<div style="font-size:14px;color:var(--mute)">{x}</div>'


h1 = MO + "".join([
    so_do((TIM, "🎯 Bản chất", "Không để mất tiền nghĩa là không mất vốn vĩnh viễn, và không để một cú sai loại mình khỏi cuộc chơi"),
          (DO, "❌ Hay sai", "Hiểu thành không bao giờ được lỗ: ôm mã hỏng không dám cắt, hoặc giữ tiền mặt mãi không dám mua"),
          (XANH, "✅ Làm đúng", "Mua rẻ → không vay → không dồn một mã → sai thì sửa sớm"),
          (LAM, "💡 Vì sao hiệu quả", "Lỗ càng sâu càng khó gỡ, còn vốn thì lãi kép mới chạy tiếp được")),
    khung(DO, "🧮 Lỗ bao nhiêu thì phải lãi bao nhiêu mới về vốn", bang(["Lỗ", "100 triệu còn", "Phải lãi"], [
        ["10%", "90 triệu", "11%"], ["20%", "80 triệu", "25%"], ["50%", "50 triệu", "100%"], ["80%", "20 triệu", "400%"], ["100%", "0", "Hết cơ hội"]])),
    vien(TIM, "🧠 Hai kiểu “mất” rất khác nhau", ul(
        "<b>Giá giảm tạm thời:</b> mua 40 đô, xuống 30, doanh nghiệp vẫn tốt, mình không nợ. Khó chịu nhưng còn cơ hội hồi.",
        "<b>Mất thật:</b> doanh nghiệp hỏng, mua quá đắt, hoặc vay nợ nên bị ép bán ở đáy. Đây mới là thứ phải tránh.")),
    vien(LAM, "📌 Dẫn chứng thực tế",
         "Buffett nổi tiếng với quy tắc số 1 là đừng để mất tiền. Vậy mà cổ phiếu Berkshire từng giảm 48,7% trong năm 1974, và vụ mua công ty giày Dexter năm 1993 giá 433 triệu đô sau này thành con số không. Ông vẫn đứng vững vì không cú nào đủ to để giết cả công ty."),
    khung(XANH, "🛡️ Bốn lớp bảo vệ vốn", bang(["Lớp", "Làm gì", "Chống được điều gì"], [
        ["Mua rẻ", "Trả thấp hơn giá trị mình tính", "Tính sai một chút vẫn chưa chết"],
        ["Không vay", "Chỉ dùng tiền nhàn rỗi", "Bị ép bán ở đáy"],
        ["Chia nhỏ", "Không dồn hết vào một mã, mua nhiều lần", "Một cú sai kéo sập tất cả"],
        ["Sửa sai sớm", "Ghi sẵn lý do mua; lý do hỏng thì bán", "Ôm mã hỏng tới 0"]])),
    vien(DO, "🔄 Lật lại vấn đề: sợ quá cũng mất tiền",
         "Giữ tiền mặt mãi thì lạm phát ăn mòn mỗi năm, cũng là mất, chỉ là mất chậm. Hai ông rất thận trọng, nhưng khi gặp giá rẻ thì dám mua lớn. Thận trọng là để dành sức cho lúc đó, không phải để đứng ngoài cả đời."),
    rut_ra("Chấp nhận lỗ nhỏ, tránh lỗ chết người, và dám mua khi giá thật sự rẻ.",
           "Khoản nào của mình nếu về 0 thì mình gục luôn?",
           "Mã đang lỗ này, nếu hôm nay chưa có thì mình có mua không?",
           "Mình giữ tiền mặt vì đang chờ giá rẻ, hay chỉ vì sợ?"),
    cuoi("Bài ghi lại cách nghĩ, không phải lời khuyên mua bán mã nào."),
]) + "</div>"

B1 = ["r_tuduy", "Chu kỳ · Không để mất tiền: quy tắc số 1 hiểu cho đúng – chấp nhận lỗ nhỏ, tránh lỗ chết người",
      "“Đừng để mất tiền” không có nghĩa là không bao giờ lỗ. Nó nghĩa là không mất vốn vĩnh viễn và không để một cú sai nào loại mình khỏi cuộc chơi. Lỗ 20% thì cần lãi 25% là về vốn, nhưng lỗ 80% thì phải lãi 400%. Còn vốn thì còn cơ hội.",
      ["Trước khi mua: viết ra lý do mua, giá trị mình tính, và điều gì xảy ra thì coi như mình sai.",
       "Giới hạn mỗi mã ở mức mà nếu mất hết, cuộc sống và phần vốn còn lại vẫn ổn.",
       "Không vay, không dùng tiền sẽ cần trong vài năm tới.",
       "Khi giá giảm: hỏi doanh nghiệp có hỏng không. Không hỏng thì giữ hoặc mua thêm theo kế hoạch. Hỏng thì bán, dù đang lỗ.",
       "Khi có cơ hội thật sự rẻ: dám mua theo từng phần, đừng đứng nhìn."],
      "Lỗ và lãi không cân nhau: mất một nửa thì phải nhân đôi mới hoà. Giữ được vốn thì lãi kép không bị đứt, và lúc thị trường hoảng loạn mình vẫn còn tiền để mua.",
      "Sai lầm hay gặp: không chịu nhận lỗ nên ôm mã hỏng tới cùng; bình quân giá xuống với doanh nghiệp đang chết; sợ quá nên giữ tiền mặt cả đời.",
      "Ghi chép riêng – Tư duy Lý Gia Thành & Buffett; bảng lãi lỗ hằng năm trong Thư cổ đông Berkshire Hathaway; The Wealth Advisor – các sai lầm của Buffett (xem 12/2026)", h1]

h2 = MO + "".join([
    so_do((TIM, "🎯 Bản chất", "Giỏi thật, nhưng không phải siêu nhân: cách làm đúng + kỷ luật + nguồn vốn rẻ + đúng thời + sống rất lâu trong cuộc chơi"),
          (DO, "❌ Hay sai", "Nghĩ hai ông có phép màu nên mình không học được, hoặc ngược lại, chép y hệt là giàu như họ"),
          (XANH, "✅ Làm đúng", "Học phần học được: mua rẻ, chọn chất lượng, ít bị ép bán, kiên nhẫn. Chấp nhận phần không chép được"),
          (LAM, "💡 Vì sao hiệu quả", "Mỗi thứ chỉ hơn người một chút, nhưng nhân với nhau suốt 60 năm thì thành khổng lồ")),
    khung(TIM, "⚖️ Trả lời thẳng: có quá siêu không?",
          "<b>Không siêu ở chỗ đoán đúng mọi thứ.</b> Trong 61 năm (1965–2025), Berkshire thua chỉ số S&amp;P 500 tới 21 năm. Từ 2003 đến 2025, tính bình quân còn kém chỉ số khoảng 0,7 điểm phần trăm mỗi năm.<div style=\"margin-top:8px\"><b>Siêu ở chỗ làm đúng một việc suốt mấy chục năm mà không gục.</b> Rất nhiều người từng có vài năm lãi lớn hơn Buffett. Gần như không ai giữ được bình quân 19,7% một năm suốt 61 năm.</div>"),
    khung(LAM, "🔬 Mổ xẻ Buffett: 5 thứ cộng lại", ul(
        "<b>Chọn đúng loại hàng.</b> Ba nhà nghiên cứu Frazzini, Kabiller và Pedersen mổ xẻ kết quả Berkshire và kết luận: không phải may, cũng không phải phép màu. Ông mua cổ phiếu rẻ, an toàn, chất lượng cao. Nhóm này vốn đã có xu hướng lãi tốt.",
        "<b>Có đòn bẩy, nhưng là loại hiền.</b> Cũng nghiên cứu đó ước tính ông dùng khoảng 1,7 đồng tài sản trên 1 đồng vốn. Một phần tiền đến từ phí bảo hiểm khách đóng trước, chi phí rất thấp và không ai gọi đòi gấp như vay ký quỹ.",
        "<b>Bắt đầu sớm, dừng muộn.</b> Mua cổ phiếu đầu tiên năm 11 tuổi, điều hành Berkshire tới 95 tuổi, mất ngày 1/12/2026 ở tuổi 96.",
        "<b>Chịu được lúc bị chê.</b> Năm 1999 chỉ số tăng 21%, Berkshire giảm gần 20%, ông vẫn không mua cổ phiếu công nghệ mình không hiểu.",
        "<b>Đúng nơi, đúng thời.</b> Sinh ở Mỹ và đầu tư đúng giai đoạn kinh tế Mỹ lớn mạnh hàng chục năm.")),
    khung(XANH, "⏳ Bí mật lớn nhất là thời gian", "Cùng tay nghề 19,7% một năm, chỉ khác số năm:" + bang(["Số năm", "19,7%/năm (Berkshire)", "10,5%/năm (chỉ số)"], [
        ["10", "×6", "×2,7"], ["20", "×36", "×7"], ["30", "×220", "×20"], ["40", "×1.330", "×54"], ["61", "≈ ×58.000", "≈ ×440"]]) +
        '<div style="margin-top:8px">Làm 61 năm thay vì 30 năm thì kết quả lớn gấp hơn 260 lần, dù tay nghề y nguyên. Khoảng 95% tài sản của Buffett có được <b>sau tuổi 65</b>. Nếu ông nghỉ hưu đúng tuổi, có lẽ ít người biết tới ông. (Bảng tính theo mức bình quân đã làm tròn.)</div>'),
    khung(LAM, "🏙️ Mổ xẻ Lý Gia Thành: 5 thứ cộng lại", ul(
        "<b>Dám mua lúc sợ nhất.</b> Năm 1967 bạo loạn, giá nhà đất lao dốc, ông tin chỉ là tạm thời và mua gom.",
        "<b>Biết giá trị thật.</b> Năm 1979 mua cổ phần Hutchison từ HSBC với giá chưa tới một nửa giá trị sổ sách.",
        "<b>Có chữ tín với ngân hàng.</b> Vụ đó HSBC cho ông trả trước 20%, phần còn lại trả chậm. Không có uy tín thì không ai cho điều kiện này.",
        "<b>Luôn nghĩ tới tình huống xấu.</b> Ông kể dành 90% thời gian nghĩ về năm sau, 5 năm sau, 10 năm sau, gồm cả kịch bản tệ nhất.",
        "<b>Đúng nơi, đúng thời.</b> Hồng Kông đất hiếm, dân đông lên, là một trong những đợt tăng giá nhà đất lớn nhất thế giới. Chính ông cũng thừa nhận thời điểm có thể là một yếu tố, dù cho rằng may mắn không đóng vai trò lớn.")),
    khung(TIM, "🧩 Phần nào học được, phần nào không", bang(["Yếu tố", "Mình học được?", "Làm thế nào"], [
        ["Mua dưới giá trị", "Được", "Học định giá, ghi sẵn giá muốn mua"],
        ["Không bị ép bán", "Được, ngay hôm nay", "Không vay, có quỹ dự phòng"],
        ["Kiên nhẫn", "Được, nhưng khó nhất", "Bớt xem giá, viết kế hoạch trước"],
        ["Thời gian dài", "Được một phần", "Bắt đầu sớm nhất có thể, đừng đứt giữa chừng"],
        ["Vốn rẻ, điều kiện riêng", "Hầu như không", "Đừng thay bằng vay ký quỹ"],
        ["Đúng nơi, đúng thời", "Không chọn được hết", "Chuẩn bị sẵn để khi thời tới thì nắm được"]])),
    vien(DO, "🔄 Lật lại vấn đề: ta chỉ thấy người sống sót", ul(
        "Năm 1967 không phải ai ở lại mua đất cũng thành tỷ phú. Người mua sai chỗ, vay quá tay thì không ai viết sách về họ.",
        "Nếu Hồng Kông đi hướng khác, cùng một quyết định có thể thành thảm hoạ. Quyết định tốt vẫn cần một phần may.",
        "Vậy nên đừng học <b>kết quả</b>, hãy học <b>cách làm khiến họ vẫn sống nếu mình sai</b>. Đó là phần không nhờ may.")),
    vien("#b5651d", "🏆 Vì sao thành huyền thoại mà người khác thì không", ul(
        "<b>Cách làm đơn giản nhưng ngược bản năng:</b> mua lúc sợ, ngồi yên lúc người khác khoe lãi.",
        "<b>Chán:</b> phần lớn thời gian không làm gì. Đa số không chịu nổi.",
        "<b>Chậm:</b> 10 năm đầu nhìn không có gì nổi bật. Đa số bỏ cuộc hoặc đổi cách trước khi lãi kép kịp phình to.",
        "<b>Không bị loại:</b> chỉ cần một lần cháy là chuỗi mấy chục năm đứt, dù trước đó giỏi tới đâu.")),
    rut_ra("Hai ông không có phép màu. Họ làm đúng những việc bình thường, trong thời gian dài bất thường, và không lần nào sai tới mức bị loại.",
           "Cách mình đang làm có thể lặp lại 20 năm mà không cháy không?",
           "Nếu bỏ phần may mắn đi, quyết định gần nhất của mình có còn đúng không?",
           "Mình đang cố giỏi hơn, hay đang cố ở lại lâu hơn?"),
    cuoi("Lợi nhuận quá khứ không bảo đảm tương lai. Bài ghi lại cách nghĩ, không phải lời khuyên mua bán mã nào."),
]) + "</div>"

B2 = ["r_tuduy", "Chu kỳ · Lý Gia Thành và Buffett có quá siêu không? Mổ xẻ phần giỏi, phần may và phần mình học được",
      "Hai ông giỏi thật, nhưng không siêu phàm. Buffett thua chỉ số 21 trong 61 năm và có những vụ sai lớn. Thứ làm nên huyền thoại là nhiều lợi thế vừa phải nhân với nhau: mua rẻ hàng tốt, vốn rẻ không bị đòi gấp, kỷ luật, đúng nơi đúng thời, và ở lại cuộc chơi hơn 60 năm không bị loại. Khoảng 95% tài sản của Buffett có được sau tuổi 65.",
      ["Tách ba phần khi học người giỏi: cách làm (học được), điều kiện riêng (không chép), may mắn (không trông vào).",
       "Bắt đầu từ việc dễ nhất: không vay để đầu tư và lập quỹ dự phòng.",
       "Chọn một cách làm mình theo nổi 20 năm, đừng đổi theo người đang lãi nhiều nhất năm nay.",
       "Mỗi năm xem lại: quyết định nào đúng nhờ cách làm, quyết định nào đúng nhờ may.",
       "Nếu không có thời gian học định giá, cân nhắc quỹ chỉ số chi phí thấp. Chính Buffett khuyên phần đông nhà đầu tư như vậy."],
      "Lãi kép cần hai thứ: mức lãi khá và thời gian dài không bị đứt. Đa số chỉ chăm chăm thứ nhất. Hai ông thắng nhờ thứ hai.",
      "Sai lầm hay gặp: thần tượng hoá rồi chép thương vụ; đổ hết cho may mắn nên không học gì; muốn giàu trong 3 năm bằng cách mà hai ông mất cả đời mới thành.",
      "Ghi chép riêng – Tư duy Lý Gia Thành & Buffett; Frazzini, Kabiller, Pedersen – Buffett’s Alpha (2018); bảng 1965–2025 trong Thư cổ đông Berkshire Hathaway; Fortune (12/2026); Entrepreneur dẫn Barron’s (8/2025); Our China Story; Fortune/Bloomberg (2018); Forbes Japan (2017); Daily Mirror – Lý Gia Thành", h2]

if __name__ == "__main__":
    s = INDEX.read_text(encoding="utf-8")
    i = s.index("const T=") + 8
    d, e = json.JSONDecoder().raw_decode(s[i:])
    for b in (B1, B2):
        k = next((n for n, t in enumerate(d) if t[1] == b[1]), None)
        if k is None:
            d.append(b); k = len(d) - 1
        else:
            d[k] = b
        print("bài", k)
    INDEX.write_text(s[:i] + json.dumps(d, ensure_ascii=False) + s[i + e:], encoding="utf-8")
    print("tổng", len(d))
