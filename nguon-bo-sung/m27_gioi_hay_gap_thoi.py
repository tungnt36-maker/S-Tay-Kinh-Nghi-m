# -*- coding: utf-8 -*-
# Mục r_tuduy, nhóm Chu kỳ: bài "Giỏi hay gặp thời" – phòng rủi ro nghề nghiệp, vĩ mô, nợ. Thêm cuối mảng T, chạy lại thì thay bài cũ.
import json
from m24_ly_gia_thanh_buffett import INDEX, DO, XANH, TIM, LAM, vien, khung, ul, bang, so_do
from m25_khong_mat_tien_huyen_thoai import MO, rut_ra, cuoi

NAU = "#b5651d"
h = MO + "".join([
    so_do((TIM, "🎯 Bản chất", "Nghề nào cũng có thời. Thu nhập lúc đỉnh thường gồm hai phần: tài của mình và sóng của ngành"),
          (DO, "❌ Hay sai", "Tưởng thu nhập đỉnh là mãi mãi, nên nâng mức sống, vay lớn, mua tài sản giá cao"),
          (XANH, "✅ Làm đúng", "Lúc thịnh: cất tiền, giảm nợ, học thêm nghề. Coi phần thu nhập do sóng là tiền tạm"),
          (LAM, "💡 Vì sao hiệu quả", "Hết sóng thì ai cũng giảm thu nhập, nhưng chỉ người nợ nhiều và không có đệm mới gục")),
    khung(DO, "⛓️ Chuỗi 5 bước đưa người đang thắng về vạch xuất phát", bang(["Bước", "Chuyện xảy ra", "Lúc đó mình nghĩ"], [
        ["1. Vào sóng", "Ngành hút tiền, ai làm cũng có lãi", "“Mình có duyên với nghề này”"],
        ["2. Tự tin", "Thu nhập tăng gấp mấy lần", "“Mình giỏi, sang năm còn hơn”"],
        ["3. Vay lớn", "Mua nhà, xe, đất, mở rộng ở vùng giá cao", "“Trả góp thế này dư sức”"],
        ["4. Vĩ mô đổi chiều", "Lãi suất tăng, khách ít đi, công nghệ mới tới", "“Chắc vài tháng là qua”"],
        ["5. Đứt dòng tiền", "Lương giảm hoặc mất việc, nợ vẫn phải trả, tài sản khó bán", "“Giá mà hồi đó…”"]]) +
        '<div style="margin-top:8px">Nhiều người gục ở bước 5 vì <b>hết tiền mặt</b>, chưa hẳn vì kém. Lãi tăng, thu nhập giảm và tài sản mất giá hay đến <b>cùng một lúc</b>.</div>'),
    vien(LAM, "📌 Chuyện thật: nghề công nghệ thông tin và AI", ul(
        "<b>Lúc thịnh:</b> công ty tranh nhau tuyển, người mới học xong cũng dễ có việc, người giỏi thu nhập rất cao.",
        "<b>Việt Nam 2026:</b> theo JobOKO, tin tuyển IT – phần mềm giảm khoảng 18% so với năm trước. Nhóm dưới một năm kinh nghiệm giảm 26%. Lương trung vị người mới còn 8–14 triệu, năm trước là 10–15 triệu.",
        "<b>Nhưng cũng trong năm đó:</b> tin tuyển lập trình viên AI tăng gần 85%. Nghề không chết, nó <b>đổi hình</b>.",
        "<b>Ở Mỹ:</b> nghiên cứu của Đại học Stanford thấy việc làm của nhóm 22–25 tuổi trong các nghề dễ bị AI tác động nhất (như lập trình, chăm sóc khách hàng) giảm tương đối 13%. Người nhiều kinh nghiệm cùng nghề thì ổn định hoặc tăng.")),
    vien(LAM, "📌 Chuyện thật: nghề sale bất động sản", ul(
        "<b>Lúc sốt đất:</b> có người một thương vụ bằng cả năm lương. Cả nước có hơn 300.000 người làm môi giới.",
        "<b>Năm 2023:</b> lãi suất cao, thị trường đóng băng. Hội Môi giới bất động sản Việt Nam ước tính số người còn hoạt động giảm khoảng 70%.",
        "<b>Lưu ý:</b> cú này do <b>chu kỳ</b>, không phải do AI. Hai kiểu hết thời này khác nhau, cách xử lý cũng khác.")),
    khung(TIM, "🔬 Ba kiểu “hết thời”, ba cách xử lý", bang(["Kiểu", "Dấu hiệu", "Nên làm"], [
        ["<b>Chu kỳ:</b> rồi sẽ quay lại", "Khách vẫn cần, chỉ đang thiếu tiền. Ví dụ: nhà đất, xây dựng, chứng khoán", "Thu nhỏ, giữ tiền, giữ khách, chờ được thì chờ"],
        ["<b>Đổi hình:</b> nghề còn, cách làm khác", "Việc cũ ít đi, tin tuyển đòi kỹ năng mới. Ví dụ: lập trình, thiết kế, viết lách, sale", "Học cách làm mới ngay, dùng AI để làm phần mà AI một mình chưa làm nổi"],
        ["<b>Biến mất:</b> không quay lại", "Khách chuyển hẳn sang thứ khác, nhiều năm liền đi xuống", "Rút sớm, mang kỹ năng và mối quan hệ sang nghề khác"]]) +
        '<div style="margin-top:8px">Nguy hiểm nhất là nhầm kiểu 3 thành kiểu 1: ngồi chờ một thứ không bao giờ quay lại, và vay tiền để chờ.</div>'),
    khung(DO, "⚠️ Nghề nào cũng có rủi ro, chỉ khác loại", bang(["Nhóm nghề", "Rủi ro chính", "Phòng trước"], [
        ["Công nghệ, thiết kế, nội dung", "AI làm được phần việc cơ bản", "Đi sâu vào hiểu bài toán, khách hàng, chịu trách nhiệm kết quả"],
        ["Sale nhà đất, chứng khoán, bảo hiểm", "Thu nhập theo sóng, có năm gần như bằng 0", "Tính chi tiêu theo năm xấu, giữ danh sách khách cũ"],
        ["Bán hàng online, chạy theo xu hướng", "Sàn đổi luật, tăng phí, hết xu hướng", "Có khách riêng, không phụ thuộc một kênh"],
        ["Xây dựng, nội thất", "Theo chu kỳ nhà đất, bị nợ tiền công", "Thu tiền theo đợt, không ứng vốn quá sức"],
        ["Văn phòng lặp đi lặp lại", "Tự động hoá, tinh giản", "Học thêm kỹ năng gần với khách hoặc với quyết định"],
        ["Nghề “ổn định”", "Quen tay quá lâu, khó đổi khi buộc phải đổi", "Vẫn cập nhật nghề, vẫn có quỹ dự phòng"]]) +
        '<div style="margin-top:8px">Bảng này là nhận định chung để tự soi, không phải lời phán nghề nào tốt, nghề nào xấu.</div>'),
    khung(XANH, "👥 Hai người cùng nghề, cùng lương, hai kết cục", "Số giả định. An và Bình cùng thu nhập 100 triệu mỗi tháng trong 4 năm ngành thịnh. Sau đó cả hai cùng mất việc." +
          bang(["", "An", "Bình"], [
              ["Chi tiêu mỗi tháng", "55 triệu", "35 triệu"], ["Trả góp mỗi tháng", "45 triệu", "0"], ["Để dành sau 4 năm", "0", "3,12 tỷ"],
              ["Khi mất việc", "Mỗi tháng vẫn phải lo 45 triệu tiền nợ", "Sống được hơn 7 năm với mức chi cũ"],
              ["Lựa chọn", "Bán tháo tài sản, nhận bất cứ việc gì", "Thong thả học nghề mới, có tiền mua lúc giá rẻ"]]) +
          '<div style="margin-top:8px">Hai người <b>giỏi như nhau</b>. Khác nhau ở việc làm gì với tiền lúc còn thịnh.</div>'),
    vien(TIM, "🪞 Tự hỏi: mình giỏi hay mình gặp thời?", ul(
        "Người làm dở trong ngành có đang lãi không? Có thì phần lớn là nhờ sóng.",
        "Mình đã làm qua một đợt ngành đi xuống chưa? Chưa thì chưa biết mình giỏi tới đâu.",
        "Bỏ công ty, bỏ sàn, bỏ thương hiệu sau lưng, mình còn kiếm được bao nhiêu?",
        "Hôm nay phải đi xin việc lại từ đầu, ai sẽ trả mình mức này?")),
    khung(XANH, "🧯 Thử sức chịu đựng khi còn đang thuận", "Giả sử ba chuyện đến <b>cùng lúc</b>: thu nhập giảm một nửa, lãi vay tăng thêm 5 điểm phần trăm, tài sản 12 tháng không bán được." + ul(
        "Ví dụ nợ 3 tỷ: lãi 8% là 20 triệu mỗi tháng, lãi 13% là <b>32,5 triệu</b>, chưa kể tiền gốc.",
        "Trụ được 12 tháng: ổn.", "Trụ được 6 tháng: giảm nợ dần.", "Dưới 3 tháng: bán bớt, trả nợ <b>ngay lúc này</b>, vì lúc thuận mới dễ bán.")),
    khung(XANH, "🛡️ Bảy việc nên làm lúc nghề đang thịnh", '<ol style="margin:0;padding-left:20px">' + "".join(f'<li style="margin:4px 0">{x}</li>' for x in (
        "<b>Sống theo lương năm xấu,</b> không theo lương năm đẹp.",
        "<b>Cất ít nhất một nửa phần thu nhập tăng thêm.</b> Lương tăng 20 triệu thì cất 10 triệu.",
        "<b>Quỹ dự phòng 6 tháng;</b> nghề theo sóng thì 12 tháng trở lên.",
        "<b>Giữ tiền trả nợ mỗi tháng dưới khoảng 30% thu nhập của năm xấu.</b>",
        "<b>Không đầu tư hết vào chính ngành mình.</b> Làm sale nhà đất mà tiền cũng nằm hết trong đất thì khi sập là mất cả hai.",
        "<b>Mỗi năm học một kỹ năng mang đi được:</b> bán hàng, quản lý, ngoại ngữ, dùng AI.",
        "<b>Giữ quan hệ và chữ tín,</b> vì lúc khó, việc mới thường đến từ người quen cũ.")) + "</ol>"),
    vien(NAU, "🆘 Nếu đang ở giữa cơn rồi", ul(
        "Tính ngay số tháng còn sống được: tiền mặt chia cho chi tiêu và trả nợ mỗi tháng.",
        "Gọi ngân hàng <b>trước khi</b> trễ hạn để xin giãn nợ, cơ cấu lại.",
        "Bán thứ bán được trước, đừng cố giữ tất cả rồi mất tất cả.",
        "Không vay nóng, không “gỡ” bằng đầu tư mạo hiểm.",
        "Nhận việc tạm để có dòng tiền. Đó là chiến thuật, không phải thất bại.",
        "Nói thật với gia đình. Giấu một mình vừa nặng đầu, vừa dễ quyết định sai.")),
    vien(DO, "🔄 Lật lại vấn đề", ul(
        "<b>Đừng đổ hết cho thời.</b> Cùng một cơn sóng, có người trụ, có người gục. Thời quyết định sóng lớn hay nhỏ, mình quyết định vay bao nhiêu.",
        "<b>Đừng sợ quá mà bỏ lỡ thời.</b> Có sóng thì cứ làm hết sức. Chỉ đừng tưởng sóng kéo dài mãi.",
        "<b>Không ai biết chắc AI sẽ thay nghề nào, khi nào.</b> Chính nhóm nghiên cứu Stanford cũng nói số liệu có thể chịu ảnh hưởng của yếu tố khác ngoài AI. Vì vậy hãy chuẩn bị thay vì đoán.",
        "<b>Ngã rồi vẫn làm lại được,</b> nhưng thường mất nhiều năm, tuổi càng cao càng khó. Phòng trước rẻ hơn nhiều.")),
    rut_ra("Có thời thì làm hết sức, nhưng luôn sắp xếp để khi hết thời, mình vẫn còn vốn, còn sức và còn chữ tín.",
           "Nếu tháng sau mất việc, mình sống được mấy tháng?", "Bao nhiêu phần thu nhập của mình là do sóng?", "Kỹ năng nào của mình 10 năm nữa vẫn có người trả tiền?"),
    cuoi("Số liệu việc làm lấy theo nguồn cuối bài, xem tháng 12/2026. Các ví dụ An, Bình và khoản nợ 3 tỷ là giả định."),
]) + "</div>"

BAI = ["r_tuduy", "Chu kỳ · Giỏi hay gặp thời? Nghề nào cũng có lúc hết thời – bài học từ IT, sale và AI, cách phòng khi còn đang kiếm được",
       "Lúc nghề đang thịnh, kiếm được vài chục, vài trăm triệu một tháng, ai cũng dễ tưởng mình tài. Rồi lãi suất tăng, thị trường đóng băng, AI xuất hiện, thu nhập tụt hoặc mất việc. Nếu đã vay nhiều và mua ở giá cao thì đứt dòng tiền, có khi mất cả chục năm mới gượng lại. Phòng rủi ro phải làm lúc đang thắng, không phải lúc đã ngã.",
       ["Hôm nay: tính số tháng mình sống được nếu mất thu nhập (tiền mặt chia cho chi tiêu cộng trả nợ).",
        "Tách thu nhập làm hai phần: phần do tay nghề và phần do sóng. Phần do sóng thì cất hoặc trả nợ, không nâng mức sống.",
        "Thử kịch bản xấu: thu nhập giảm một nửa, lãi vay tăng 5 điểm phần trăm, 12 tháng không bán được tài sản. Không trụ nổi thì giảm nợ ngay.",
        "Xác định nghề mình đang gặp kiểu nào: chu kỳ, đổi hình hay biến mất.",
        "Mỗi tuần dành vài giờ học một kỹ năng mang đi được, tập dùng AI cho chính việc của mình.",
        "Mỗi 6 tháng xem tin tuyển dụng nghề mình: người ta tuyển thêm hay bớt, đòi kỹ năng gì mới."],
       "Mình không điều khiển được lãi suất, công nghệ hay chu kỳ ngành. Mình điều khiển được mức nợ, mức chi tiêu, quỹ dự phòng và việc học. Người lo được bốn thứ này thì hết sóng vẫn đứng được, còn có tiền mua lúc giá rẻ.",
       "Sai lầm hay gặp: nâng mức sống theo tháng lương cao nhất; vay dài hạn dựa trên thu nhập ngắn hạn; dồn hết tiền vào chính ngành mình đang làm; thấy tin tuyển giảm mà vẫn nghĩ chắc trừ mình ra.",
       "Ghi chép riêng – Tư duy Lý Gia Thành & chu kỳ; VnExpress và Báo Mới dẫn báo cáo JobOKO (12/2026); Stanford Digital Economy Lab – Canaries in the Coal Mine? (2025); Hội Môi giới bất động sản Việt Nam (VARS, 2023) qua 24HMoney", h]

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
