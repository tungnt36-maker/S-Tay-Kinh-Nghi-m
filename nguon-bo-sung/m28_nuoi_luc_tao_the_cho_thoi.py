# -*- coding: utf-8 -*-
# Mục r_tuduy, nhóm Chu kỳ: bài "Nuôi lực – Tạo thế – Chờ thời" (đòn bẩy, bốn mùa dòng tiền). Thêm cuối mảng T, chạy lại thì thay bài cũ.
import json
from m24_ly_gia_thanh_buffett import INDEX, DO, XANH, TIM, LAM, vien, khung, ul, bang, so_do
from m25_khong_mat_tien_huyen_thoai import MO, rut_ra, cuoi

NAU = "#b5651d"
h = MO + "".join([
    so_do((TIM, "🎯 Bản chất", "Rủi ro lớn nhất không phải là đoán sai, mà là bị ép rời cuộc chơi trước khi mình kịp đúng"),
          (DO, "❌ Hay sai", "Chỉ canh thời. Không có lực thì thời tới cũng đứng nhìn, có lực mà sai thế thì đốt vốn"),
          (XANH, "✅ Làm đúng", "Nuôi lực (tiền mặt, ít nợ) → Tạo thế (nợ khớp với tài sản) → Chờ thời (có mốc rõ mới ra tay)"),
          (LAM, "💡 Vì sao hiệu quả", "Không ai ép mình bán được thì mình có quyền chờ. Quyền chờ là lợi thế lớn nhất")),
    khung(TIM, "🏯 Ba lớp của sáu chữ", bang(["Lớp", "Là gì", "Tự kiểm tra"], [
        ["<b>1. Nuôi lực</b>", "Tiền mặt thật, ít nợ, thu nhập đều, đầu óc tỉnh táo. Không ai nhìn thấy phần này trên bảng giá", "Mất thu nhập thì sống được mấy tháng?"],
        ["<b>2. Tạo thế</b>", "Danh mục gọn, hạn trả nợ khớp với lúc tài sản ra tiền, có tiền để dành cho lúc giá rẻ", "Biến cố tới, mình là người mua hay người bị ép bán?"],
        ["<b>3. Chờ thời</b>", "Không cần ngày nào cũng mua bán. Rẻ hẳn mới ra tay, xong lại thu quân", "Mình đã viết sẵn mốc ra tay chưa?"]]) +
        '<div style="margin-top:8px">Thứ tự này không đảo được. Đa số làm ngược: thấy thời là lao vào, rồi mới lo thế, cuối cùng mới biết mình hết lực.</div>'),
    khung(DO, "💣 Đòn bẩy giết người ở đúng một cú hụt tiền", "Người ít tiền thường gục vì thiếu vốn. Người nhiều tiền thường gục vì quá tự tin cộng với đòn bẩy." +
          bang(["Mua gấp mấy lần vốn", "Giá giảm 20% thì mất", "Giá giảm bao nhiêu là hết vốn"], [
              ["1 lần (không vay)", "20% vốn", "Chỉ khi giá về 0"], ["1,5 lần", "30% vốn", "67%"], ["2 lần", "40% vốn", "50%"], ["3 lần", "60% vốn", "33%"], ["5 lần", "Hết vốn", "20%"]]) +
          '<div style="margin-top:8px">Chưa tính lãi vay và phí. Ngoài đời còn bị bán ép <b>trước</b> khi tới mức hết vốn.</div>'),
    vien(DO, "🔗 Bốn lý do người có nền tảng vẫn ngã", ul(
        "<b>Bán ép kéo theo bán ép.</b> Ví dụ có 1 tỷ, vay 1 tỷ, mua 2 tỷ cổ phiếu. Giá giảm 20%, còn 1,6 tỷ, trừ nợ thì vốn còn 600 triệu, tức 37,5%. Muốn đưa về lại 50% phải bán 400 triệu ngay lúc giá thấp. Nhiều người cùng bán như vậy thì giá lại rơi tiếp.",
        "<b>Lúc hoảng loạn, nhiều thứ rơi cùng nhau.</b> Ngày thường đất, cổ phiếu, vàng trông như không liên quan. Khi ai cũng cần tiền mặt, cái gì bán được là bị bán.",
        "<b>Chuỗi thắng làm mình liều hơn.</b> Càng thắng nhiều trong thời tiền rẻ càng dám vay lớn, cho tới khi gặp cú chưa từng gặp.",
        "<b>Vay ngắn nuôi tài sản dài.</b> Đất, dự án cần nhiều năm mới ra tiền, còn nợ thì vài tháng một kỳ, lãi lại thả nổi.")),
    khung(NAU, "🍂 Bốn mùa của dòng tiền: mùa nào việc nấy", bang(["Mùa", "Dấu hiệu", "Nên làm", "Hay sai"], [
        ["🌱 <b>Xuân</b>", "Lãi suất bắt đầu giảm, vay dễ dần, mọi người vẫn nghi ngờ", "Gom dần tài sản tốt", "Còn sợ nên đứng ngoài"],
        ["☀️ <b>Hạ</b>", "Tiền nhiều, giá tăng khắp nơi, ai cũng khoe lãi", "Giữ tài sản, <b>không</b> tăng nợ", "Vay tối đa vì tưởng không thể thua"],
        ["🍁 <b>Thu</b>", "Giá đã cao, lãi suất nhích lên, bán chậm dần", "Chốt bớt, trả nợ, gom tiền mặt", "Tham thêm một nhịp nữa"],
        ["❄️ <b>Đông</b>", "Lãi cao, khó vay, giao dịch đóng băng", "Giữ tiền mặt và tài sản lõi, nghỉ", "Gồng vị thế cũ, cố chứng minh mình đúng"]]) +
        '<div style="margin-top:8px"><b>Hai lỗi đắt nhất:</b> tưởng Hạ là Xuân nên mua vào ở giá cao, và vay để gồng qua Đông.</div>'),
    khung(DO, "⚡ Vì sao lãi cao gặp nợ lớn thì gãy", "Ba thứ cùng lúc <b>lãi cao + nợ lớn + tài sản khó bán</b> thì thường chết vì hết tiền mặt trước khi chết vì định giá sai." + ul(
        "<b>Bị ép hai đầu:</b> giá tài sản giảm, còn tiền lãi vẫn chạy mỗi ngày.",
        "<b>Tài sản thành máy hút tiền:</b> nợ 2 tỷ, lãi 8% là khoảng 13,3 triệu mỗi tháng, lãi 12% là <b>20 triệu</b>, chưa kể tiền gốc.",
        "<b>Mất quyền chờ:</b> người không nợ ngủ đông được qua mùa xấu. Người nợ lớn phải bán đúng lúc rẻ nhất.")),
    khung(XANH, "🔒 Khóa an toàn cho đòn bẩy", '<ol style="margin:0;padding-left:20px">' + "".join(f'<li style="margin:4px 0">{x}</li>' for x in (
        "<b>Hỏi “có sống sót không” trước khi hỏi “lãi bao nhiêu”.</b> Thử với cú giảm đã từng xảy ra: VN-Index mất khoảng 80% từ đỉnh 2007 tới đáy 2009, và khoảng 40% từ đỉnh tới đáy trong năm 2022.",
        "<b>Tách lõi và phần đánh.</b> Lõi (nhà ở, cổ phiếu giữ lâu) không vay hoặc vay rất ít. Phần đánh có thua hết cũng không đụng tới lõi.",
        "<b>Thị trường càng giật mạnh thì vào càng nhỏ.</b> Không giữ cứng một mức vay cho mọi lúc.",
        "<b>Lãi tăng thêm 3–5 điểm phần trăm vẫn trả nổi.</b> Không trả nổi thì đang nợ quá sức.",
        "<b>Đo bằng số tháng sống sót,</b> không đo bằng phần trăm lãi. Mục tiêu: thu nhập chững lại 6–12 tháng vẫn không phải bán gì.")) + "</ol>"),
    khung(LAM, "🚦 Chờ có mốc, không phải ngồi yên", "Chờ mà không có mốc thì dễ thành trì trệ. Đủ cả ba đèn xanh mới ra tay:" + bang(["Đèn", "Xanh khi"], [
        ["<b>1. Tiền</b>", "Lãi suất ngừng tăng hoặc bắt đầu giảm, vay dễ thở hơn"],
        ["<b>2. Giá</b>", "Giá thấp hơn hẳn giá trị mình tự tính, người bán đã nản"],
        ["<b>3. Mình</b>", "Có sẵn tiền, hiểu rõ tài sản, pháp lý sạch, không phải đi vay gấp"]]) +
        '<div style="margin-top:8px">Thiếu đèn 3 thì dừng, dù hai đèn kia xanh. Đèn 3 cũng là đèn duy nhất mình tự bật được, nên hãy lo nó trước.</div>'),
    vien(DO, "🔄 Lật lại vấn đề", ul(
        "<b>Không ai biết chắc đang là mùa nào.</b> Nhìn lại thì dễ, đang ở trong thì mờ. Vì vậy chia tiền ra mua nhiều đợt, đừng cược hết vào một lần đoán mùa.",
        "<b>Đất và cổ phiếu có thể lệch mùa nhau.</b> Cổ phiếu thường phản ứng nhanh, nhà đất chậm hơn.",
        "<b>Chờ cũng tốn.</b> Tiền mặt mất giá dần theo lạm phát. Chờ lâu quá mà không có mốc thì cũng là thua.",
        "<b>Nợ không phải lúc nào cũng xấu.</b> Lý Gia Thành cũng dùng vốn người khác, nhưng là vốn rẻ, dài hạn, không bị đòi gấp. Cái giết người là nợ ngắn, lãi thả nổi, vay sát trần.")),
    rut_ra("Nuôi lực để không bị loại, tạo thế để không bị ép, chờ thời để ra tay lúc dễ thắng.",
           "Điểm yếu nhất của mình là nợ quá nhiều, hay hạn trả nợ lệch với lúc có tiền?", "Mình đang gồng vị thế cũ, hay đang mua vì tưởng mùa mới bắt đầu?", "Mình đang ở bước nào: nuôi lực, tạo thế hay chờ thời?"),
    cuoi("“Nuôi lực – Tạo thế – Chờ thời” là câu đúc kết trong ghi chép này, không phải lời trích của Lý Gia Thành. Các ví dụ tiền bạc là giả định; mức giảm VN-Index là số làm tròn."),
]) + "</div>"

BAI = ["r_tuduy", "Chu kỳ · Nuôi lực – Tạo thế – Chờ thời: đòn bẩy, bốn mùa dòng tiền và cách không bị ép rời cuộc chơi",
       "Đòn bẩy không giết người lúc thắng, nó giết ở đúng một cú hụt tiền. Muốn đi đường dài thì làm theo thứ tự: nuôi lực (tiền mặt, ít nợ), tạo thế (nợ khớp với tài sản, có tiền để dành), rồi chờ thời (đủ mốc mới ra tay). Mùa nào làm việc nấy, đừng gieo hạt giữa mùa đông.",
       ["Tính số tháng sống sót: tiền mặt chia cho chi tiêu cộng trả nợ mỗi tháng. Dưới 6 tháng thì lo nuôi lực trước.",
        "Liệt kê từng khoản nợ: còn bao nhiêu, hạn nào, lãi cố định hay thả nổi. Khoản ngắn hạn đang nuôi tài sản dài hạn thì xử lý trước.",
        "Thử kịch bản xấu: tài sản giảm 40%, lãi tăng 3–5 điểm phần trăm, thu nhập chững 12 tháng. Phải bán ép thì giảm nợ ngay.",
        "Tách riêng tài sản lõi (không vay hoặc vay rất ít) và phần tiền để đánh.",
        "Viết ra giấy ba mốc ra tay: tiền, giá, mình. Đủ cả ba mới mua, và chia làm nhiều đợt."],
       "Người không bị ai ép bán thì có quyền chờ, và người có quyền chờ mới mua được lúc rẻ. Đòn bẩy quá tay lấy mất đúng cái quyền đó.",
       "Sai lầm hay gặp: vay tối đa lúc đang thắng; lấy nợ ngắn hạn nuôi đất, dự án dài hạn; tưởng mùa hạ là mùa xuân nên mua ở giá cao; gồng vị thế cũ để chứng minh mình đúng; chờ mà không có mốc nên lỡ luôn cơ hội.",
       "Ghi chép riêng – Tư duy Lý Gia Thành & chu kỳ: đòn bẩy, bốn mùa dòng tiền, Nuôi lực – Tạo thế – Chờ thời (12/2026)", h]

if __name__ == "__main__":
    s = INDEX.read_text(encoding="utf-8")
    i = s.index("const T=") + 8
    d, e = json.JSONDecoder().raw_decode(s[i:])
    k = next((n for n, t in enumerate(d) if t[1] == BAI[1]), None)
    if k is None:
        d.append(BAI); k = len(d) - 1
    else:
        d[k] = BAI
    INDEX.write_text(s[:i] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[i + e:], encoding="utf-8")
    print("bài", k, "tổng", len(d))
