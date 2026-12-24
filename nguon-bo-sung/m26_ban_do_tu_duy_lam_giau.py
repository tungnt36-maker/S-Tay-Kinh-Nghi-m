# -*- coding: utf-8 -*-
# Mục r_tuduy, nhóm Chu kỳ: bài tổng kết tư duy làm giàu của Lý Gia Thành & Buffett. Thêm cuối mảng T, chạy lại thì thay bài cũ.
import json
from m24_ly_gia_thanh_buffett import INDEX, DO, XANH, TIM, LAM, vien, khung, ul, bang, so_do
from m25_khong_mat_tien_huyen_thoai import MO, rut_ra, cuoi

NAU = "#b5651d"
h = MO + "".join([
    so_do((TIM, "🎯 Bản chất", "Người giỏi tìm cách thắng nhiều nhất. Hai ông tìm cách không bị loại, rồi chờ vài cơ hội lớn"),
          (DO, "❌ Hay sai", "Lo tìm mã thắng trong khi chưa có thu nhập dư, chưa có quỹ dự phòng, còn nợ lãi cao"),
          (XANH, "✅ Làm đúng", "Kiếm tiền tốt → để dành đều → không bị ép bán → mua thứ tốt lúc rẻ → giữ thật lâu"),
          (LAM, "💡 Vì sao hiệu quả", "Tài sản là phép nhân. Phép nhân sợ nhất số 0, và lớn nhất nhờ số năm")),
    khung(TIM, "💎 Luận điểm chính, gói trong một câu",
          "<b>Giàu lớn = tiền để ra × mức lãi khá × rất nhiều năm × không lần nào về 0.</b>"
          "<div style=\"margin-top:8px\">Đa số dồn hết sức vào “mức lãi”, thứ khó điều khiển nhất. Hai ông dồn sức vào ba thứ còn lại, thứ mình điều khiển được. Đó là lý do người không phải giỏi nhất lại đi xa nhất.</div>"),
    khung(DO, "🥊 Người giỏi hơn mà vẫn thua", "Số giả định để thấy rõ. <b>A</b> rất giỏi: lãi 30% mỗi năm, nhưng cứ 10 năm lại có một năm mất 80% vì vay cao. <b>B</b> bình thường: lãi đều 15% mỗi năm." +
          bang(["Sau", "A – giỏi, hay cháy", "B – khá, không cháy"], [["10 năm", "×2,1", "×4"], ["20 năm", "×4,5", "×16"], ["30 năm", "×9,5", "×66"]]) +
          '<div style="margin-top:8px">A hơn B trong 9 trên 10 năm, vậy mà 30 năm sau B giàu gấp gần 7 lần. Nhìn từng năm thì A là thiên tài. Nhìn cả đời thì B thắng.</div>'),
    vien(TIM, "🧠 7 nguyên lý chung của hai ông", ul(
        "<b>1. Có cỗ máy ra tiền trước, đầu tư sau.</b> Lý Gia Thành có xưởng nhựa từ năm 1950, rồi mới lấn sang đất. Buffett có công ty quản lý vốn, rồi bảo hiểm. Tiền mới chảy vào đều nên lúc hoảng loạn vẫn có đạn.",
        "<b>2. Sống sót là mục tiêu số một.</b> Trước mỗi quyết định, hỏi “sai thì sao” trước khi hỏi “đúng thì được bao nhiêu”.",
        "<b>3. Tiền không ai đòi gấp.</b> Vốn của mình hoặc vốn dài hạn, rẻ. Ai cầm quyền bắt mình bán thì người đó cầm số phận của mình.",
        "<b>4. Chỉ chơi trong vùng mình hiểu.</b> Vùng đó nhỏ cũng được, miễn biết rõ ranh giới ở đâu.",
        "<b>5. Ít quyết định, quyết định lớn.</b> Phần lớn thời gian đọc và chờ. Cả đời chỉ vài chục quyết định thật sự quan trọng.",
        "<b>6. Chữ tín là một loại vốn.</b> Người có tín được mời cơ hội tốt trước, được trả chậm, được tin lúc khó. Thứ này cũng tăng theo lãi kép, và cũng có thể về 0 sau một lần.",
        "<b>7. Tính bằng thập kỷ.</b> Người khác đua theo tháng, họ chơi cuộc chơi rất ít người đủ kiên nhẫn tham gia.")),
    khung(LAM, "🎓 Học được gì, bỏ lại gì", bang(["Học", "Đừng bắt chước"], [
        ["Cách hỏi trước khi mua", "Danh mục, thương vụ cụ thể"],
        ["Cách giữ mình không bị ép bán", "Đòn bẩy của họ. Mình không có nguồn vốn rẻ như vậy"],
        ["Thói quen đọc, ghi chép, tự soi sai", "Chờ một cú “1967” y hệt"],
        ["Giữ lời, chia phần cho người khác", "Dồn vốn lớn vào ít mã khi chưa biết định giá"]])),
    khung(XANH, "🧭 Lộ trình cho mình: đang ở chặng nào thì làm việc của chặng đó", bang(["Chặng", "Việc chính", "Xong khi"], [
        ["1. Thoát hiểm", "Trả nợ lãi cao, ngừng vay tiêu dùng", "Không còn nợ lãi cao"],
        ["2. Đệm an toàn", "Quỹ dự phòng, bảo hiểm y tế", "Đủ sống 6 tháng nếu mất việc"],
        ["3. Cỗ máy ra tiền", "Nâng tay nghề, tăng thu nhập, để dành đều", "Mỗi tháng dư ít nhất 20%"],
        ["4. Tích sản", "Đầu tư đều vào thứ mình hiểu, học định giá", "Có quy tắc viết ra giấy và theo được qua một lần thị trường sập"],
        ["5. Săn cơ hội", "Giữ sẵn tiền mặt, mua mạnh tay hơn khi hoảng loạn", "Tài sản tự sinh tiền đủ sống"],
        ["6. Giữ và trao lại", "Giảm rủi ro, dạy con, giúp người", "Ngủ ngon"]]) +
        '<div style="margin-top:8px"><b>Sai lầm phổ biến nhất là nhảy cóc:</b> đang ở chặng 1 mà đòi chơi chặng 5.</div>'),
    khung(XANH, "🌱 Vốn nhỏ thì tiền để dành quan trọng hơn tài đầu tư",
          "Có 100 triệu, giỏi hơn người khác 5% một năm thì được thêm <b>5 triệu</b>. Để dành thêm 2 triệu mỗi tháng thì được thêm <b>24 triệu</b>. Lúc đầu nên dồn sức vào nghề và thu nhập." +
          bang(["Để dành mỗi tháng", "Sau 10 năm", "Sau 20 năm", "Sau 30 năm"], [
              ["3 triệu", "@3_10", "@3_20", "@3_30"], ["5 triệu", "@5_10", "@5_20", "@5_30"], ["10 triệu", "@10_10", "@10_20", "@10_30"]]) +
          '<div style="margin-top:8px">Giả định lãi bình quân 10% một năm, chưa trừ lạm phát. Đời thật sẽ có năm lỗ, kết quả có thể thấp hơn nhiều.</div>'),
    khung(LAM, "🔮 Áp dụng cho 10–20 năm tới", bang(["Điều thay đổi", "Điều giữ nguyên", "Mình làm gì"], [
        ["AI làm nhiều nghề, nhiều ngành lạc hậu nhanh hơn", "Vẫn phải mua thứ người ta cần thật", "Hỏi kỹ hơn câu “10 năm nữa còn không?”. Dùng AI để nâng nghề của mình"],
        ["Tin tức nhanh, giao dịch chỉ một cú chạm", "Lòng tham và nỗi sợ y như cũ", "Lợi thế không còn ở tin nhanh, mà ở sự bình tĩnh"],
        ["Ai cũng có dữ liệu", "Ít người chịu đọc và chờ", "Đọc báo cáo, ghi nhật ký quyết định"],
        ["Lời khuyên, khoá học, lừa đảo tràn lan", "Lãi cao chắc chắn luôn là dấu hiệu nguy hiểm", "Không hiểu tiền lãi từ đâu ra thì không bỏ tiền"]])),
    khung(TIM, "🤝 Định hướng cho người khác: hỏi trước, khuyên sau", "Người giỏi không đưa mã, họ giúp người ta thấy mình đang ở đâu. Năm câu nên hỏi:" + ul(
        "Anh/chị có đang nợ lãi cao không?", "Mất việc thì sống được mấy tháng?", "Tiền này bao giờ cần dùng?", "Nếu giảm một nửa, anh/chị sẽ làm gì?", "Anh/chị hiểu rõ nhất ngành nào?") +
        '<div style="height:8px"></div>' + bang(["Người", "Hướng chính", "Tránh"], [
            ["Trẻ, mới đi làm", "Đầu tư vào nghề, để dành đều, tập với số tiền nhỏ", "Vay để chơi, nôn nóng theo bạn bè"],
            ["Có gia đình, thu nhập ổn", "Quỹ dự phòng, bảo hiểm, tích sản đều", "Dồn hết vào một căn đất hay một mã"],
            ["Chủ kinh doanh nhỏ", "Tách tiền nhà với tiền quán, giữ tiền mặt, giữ chữ tín", "Rút vốn kinh doanh đi lướt sóng"],
            ["Đang nợ", "Lập danh sách nợ, trả lãi cao nhất trước, tăng thu", "“Gỡ” bằng đầu tư mạo hiểm"],
            ["Gần nghỉ hưu", "Giữ vốn, thu nhập đều, dễ rút", "Sản phẩm lãi cao mình không hiểu"]]) +
        '<div style="margin-top:8px"><b>Ba điều giữ mình khi khuyên người:</b> nói rõ rủi ro trước lợi nhuận; nói rõ mình có hưởng lợi gì không; không hứa lãi. Khoản lớn thì khuyên họ gặp người có chuyên môn, có giấy phép.</div>'),
    khung(NAU, "📜 Bản cam kết một trang, chép ra dán lên tường", '<ol style="margin:0;padding-left:20px">' + "".join(f'<li style="margin:4px 0">{x}</li>' for x in (
        "Tôi không vay để đầu cơ.", "Tôi luôn có tiền sống 6 tháng để riêng.", "Tôi chỉ mua thứ tôi giải thích được trong 3 câu.",
        "Tôi viết lý do mua và điều kiện bán trước khi mua.", "Không khoản nào sai mà làm gia đình tôi khổ.", "Tôi chờ 48 giờ trước mọi quyết định lớn.",
        "Tôi giữ lời, kể cả khi thiệt.", "Mỗi năm tôi xem lại một lần: sai ở đâu, sửa gì.")) + "</ol>"),
    vien(DO, "🔄 Lật lại vấn đề", ul(
        "<b>“Thành công nhất” là theo thước đo tiền.</b> Có người giỏi ngang vậy mà chọn sống khác. Hãy tự định nghĩa thế nào là đủ.",
        "<b>Kiên nhẫn không cứu được lựa chọn dở.</b> Giữ lâu một doanh nghiệp tệ chỉ là lỗ chậm. Phải đúng thứ rồi mới lâu.",
        "<b>Làm đúng vẫn có thể không giàu lớn.</b> Cách này giúp phần đông sống vững và khá dần. Thành tỷ phú còn cần thời thế và may mắn.")),
    rut_ra("Đừng cố làm người giỏi nhất trong phòng. Hãy làm người vẫn còn ngồi trong phòng sau 30 năm, có tiền mặt, có chữ tín, và biết giá trị của thứ mình mua.",
           "Mình đang ở chặng nào trong 6 chặng?", "Điều gì có thể đưa mình về 0, và tháng này mình gỡ nó thế nào?", "Nếu chỉ được ra 20 quyết định tiền bạc cả đời, mình có làm quyết định này không?"),
    cuoi("Bài ghi lại cách nghĩ chung, các con số lãi là giả định. Không phải lời khuyên đầu tư cho trường hợp riêng của bạn."),
]) + "</div>"


def fv(m, n, r=.10):
    q = (1 + r) ** (1 / 12) - 1
    return m * ((1 + q) ** (12 * n) - 1) / q


for m in (10, 5, 3):
    for n in (10, 20, 30):
        v = fv(m, n)
        h = h.replace(f"@{m}_{n}<", (f"{round(v / 10) * 10:.0f} triệu" if v < 995 else f"{v / 1000:.1f} tỷ".replace(".", ",")) + "<")
assert "@" not in h

BAI = ["r_tuduy", "Chu kỳ · Bản đồ tư duy làm giàu của Lý Gia Thành và Buffett: không cần giỏi nhất, chỉ cần không bị loại – áp dụng cho mình và định hướng cho người khác",
       "Người giỏi nhất tìm cách thắng nhiều nhất. Hai ông tìm cách không bao giờ bị loại, rồi chờ vài cơ hội lớn. Giàu lớn là phép nhân: tiền để ra × mức lãi khá × rất nhiều năm × không lần nào về 0. Bài này gom lại thành 7 nguyên lý, lộ trình 6 chặng, và cách định hướng cho từng kiểu người.",
       ["Tự xác định mình đang ở chặng nào trong 6 chặng, chỉ làm việc của chặng đó.",
        "Tháng này: liệt kê mọi thứ có thể đưa mình về 0 (nợ lãi cao, vay ký quỹ, dồn một chỗ) và gỡ thứ nguy hiểm nhất.",
        "Đặt lệnh để dành tự động ngay ngày nhận lương, bắt đầu nhỏ cũng được.",
        "Chép bản cam kết 8 điều, ký tên, dán chỗ dễ thấy.",
        "Mỗi tuần dành 2–3 giờ học một ngành mình hiểu nhất, tập định giá.",
        "Khi người khác hỏi: hỏi lại 5 câu trước, chỉ hướng theo chặng của họ, không đưa mã, không hứa lãi."],
       "Mức lãi là thứ khó điều khiển nhất. Tiền để dành, số năm và việc không bị cháy thì mình điều khiển được. Dồn sức vào thứ điều khiển được nên người bình thường cũng làm theo được.",
       "Sai lầm hay gặp: nhảy cóc từ đang nợ sang săn cơ hội; học thương vụ thay vì học cách nghĩ; khuyên người khác mua thứ mình đang cầm; kiên nhẫn với thứ vốn đã tệ.",
       "Ghi chép riêng – đúc kết từ các bài Tư duy Lý Gia Thành & Buffett trong mục này; các bảng tính là số giả định", h]

if __name__ == "__main__":
    s = INDEX.read_text(encoding="utf-8")
    i = s.index("const T=") + 8
    d, e = json.JSONDecoder().raw_decode(s[i:])
    k = next((n for n, t in enumerate(d) if t[1] == BAI[1]), None)
    if k is None:
        d.append(BAI); k = len(d) - 1
    else:
        d[k] = BAI
    INDEX.write_text(s[:i] + json.dumps(d, ensure_ascii=False) + s[i + e:], encoding="utf-8")
    print("bài", k, "tổng", len(d))
