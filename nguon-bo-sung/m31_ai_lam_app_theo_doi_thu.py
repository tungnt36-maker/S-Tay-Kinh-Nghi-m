# -*- coding: utf-8 -*-
# Mục Dùng AI (ai): Bài 13 nhóm "⑩ Tư duy đặt câu hỏi cho AI" – chọn app giỏi nhất làm mẫu rồi nâng cấp cho hơn (ca thật: app dạy học lớp 3–4, mẫu VioEdu).
# Bài nằm CUỐI mảng T để link #meo-N của bài cũ không đổi; mảng XEP trong index.html đưa nó về ngay sau Bài 12.
# Chạy: python3 nguon-bo-sung/m31_ai_lam_app_theo_doi_thu.py  (chạy lại thì thay bài cũ), rồi tach_file.py --don
import json
from m24_ly_gia_thanh_buffett import INDEX, DO, XANH, TIM, LAM, vien, khung, ul, p, bang, so_do
from m25_khong_mat_tien_huyen_thoai import MO, rut_ra
from m29_ai_ong_chu_chuyen_gia import lenh


def cau(ten, *dong):
    return f'<div style="margin:12px 0 6px"><b>{ten}</b></div>' + lenh(*dong)


h = MO + "".join([
    so_do((TIM, "🎯 Bản chất", "Tìm thằng giỏi nhất, học theo nó, rồi nâng cấp cho hơn nó"),
          (DO, "❌ Hay sai", "Bảo AI “làm cho tao cái app dạy học” rồi ngồi chờ. Không có mẫu, không có thước đo, nên ra bản sơ sài"),
          (XANH, "✅ Làm đúng", "Nói nhu cầu → chọn mẫu tốt nhất → làm tương tự → chấm điểm → so với mẫu → bù chỗ kém → tự dùng thử → đưa lên điện thoại"),
          (LAM, "💡 Vì sao hiệu quả", "AI có rất nhiều dữ liệu. App mẫu cho nó biết phải nhắm vào đâu, và cho mình cái thước để đo")),
    vien(TIM, "🧠 Tư duy: vì sao phải chọn thằng giỏi nhất", p(
        "App đứng đầu đã bỏ nhiều năm và nhiều tiền để biết khách cần gì. Mình bắt đầu từ chỗ nó đang đứng, không bắt đầu từ số 0.",
        "Chọn mẫu xoàng thì vượt được nó cũng vẫn là xoàng. Chọn mẫu giỏi nhất thì chỉ cần tới gần đã là tốt, và lúc nào cũng thấy rõ mình còn kém chỗ nào.",
        "Mình cũng không cần thắng toàn diện. Chọn một nhóm khách nhỏ, rồi làm hơn nó ở đúng thứ nhóm đó cần.")),
    khung(XANH, "🪜 Tám bước và câu lệnh – chép về dán vào AI",
        cau("1 · Nói nhu cầu, hỏi xem ai đang giỏi nhất", "Tao muốn làm app [dạy toán] cho [bé lớp 3, 4, 5].",
            "Tìm các app đang có, app nào mạnh nhất, mỗi app hay và dở ở đâu, có nguồn.") +
        cau("2 · Chọn mẫu, bảo làm tương tự", "Làm cái tương tự [tên app mạnh nhất]: học tính năng và cách dùng của nó.",
            "Giao diện, hình, tên, câu hỏi phải là của mình. Làm luôn bản dùng thử được.") +
        cau("3 · Thu hẹp lại cho đúng người dùng", "Giờ chỉ làm cho [lớp 3 kỳ 2 và lớp 4], [3 môn: Toán, Tiếng Việt, Tiếng Anh].",
            "Tra chương trình sách trước rồi soạn bài cho khớp.") +
        cau("4 · Bắt chấm điểm", "Chấm điểm app này thang 10: đúng nhu cầu, dễ dùng, hình thức, độ ổn định, độ tin cậy.",
            "Trừ điểm chỗ nào phải chỉ ra lỗi cụ thể. Chỗ nào chưa thử thì nói là chưa thử.") +
        cau("5 · Bắt nâng cấp", "Nâng lên 9/10. Sửa đúng những chỗ vừa bị trừ điểm, làm xong thử lại rồi chấm lại theo tiêu chí cũ.") +
        cau("6 · So với app mạnh nhất, bù chỗ kém", "So với [tên app mẫu]: nó hơn mình chỗ nào, mình hơn nó chỗ nào, dựa vào đâu mà biết?",
            "Chọn 3 chỗ kém đáng sửa nhất, làm bổ sung luôn.") +
        cau("7 · Tự dùng, thấy vướng thì chụp màn hình gửi", "(Gửi ảnh) Nút chuyển giữa các trang không linh hoạt. Nút đóng khó bấm. Giọng đọc chán, không cảm xúc.",
            "Tìm nguyên nhân gốc, sửa, rồi kiểm tra các trang khác có bị giống vậy không.") +
        cau("8 · Đưa lên GitHub và lên điện thoại", "Đóng gói app để đưa lên GitHub Pages, cài được ra màn hình chính iPhone và Android, mở được khi mất mạng.",
            "Chỉ tao từng bước bấm.")),
    khung(LAM, "📱 Chuyện thật: app dạy học lớp 3–4, lấy VioEdu làm mẫu", bang(["Mình nói", "AI làm ra"], [
        ["“Có app nào hay không?”", "Tìm ra VioEdu, BimBim, Đậu Lém, Monkey Math, Prodigy. Chọn VioEdu vì mạnh nhất"],
        ["“Làm cái tương tự được không?”", "Bản chơi thử: 18 chủ đề Toán lớp 3, 4, 5, tự tăng giảm độ khó"],
        ["“Sơ sài quá, làm đẳng cấp đi”", "Lên 30 chủ đề, có bài giảng động và thi thử"],
        ["“Chỉ làm kỳ 2 lớp 3 và lớp 4, 3 môn”", "60 bài học soạn theo sách Kết nối tri thức"],
        ["“Ít bài thế, phải ngang tầm chứ”", "150 bài học, thêm đề giữa kỳ, cuối kỳ"],
        ["“Chấm điểm”", "7,3/10, thấp hơn lần trước dù nhiều bài hơn, vì phần chữ AI tự soạn chưa có giáo viên soát"],
        ["“Nâng lên 9/10”", "Chỉ được 8,1. Nhưng lòi ra một lỗi thật: nút Thoát bấm không ăn"],
        ["“So với VioEdu xem”", "Hơn vài chỗ cho bé tự học ở nhà. Còn thua về video, thi đấu và đội ngũ"],
        ["“Bài giảng đủ chưa?”", "Đủ 215/215 bài, nhưng 28 bài còn mỏng, soạn bù thêm"],
        ["Tự dùng rồi chê: tiếng Anh không rõ, nút khó bấm, giọng chán", "Sửa giọng đọc, thêm nút nghe chậm, làm lại đường đi giữa các trang, đưa nút đóng lên góc trên"]])),
    vien(LAM, "🔎 Nhìn lại thì thấy gì", ul(
        "<b>Câu nói của mình rất ngắn.</b> “Sơ sài quá”, “chấm điểm”, “so với nó xem” là đủ, miễn là nói đúng lúc.",
        "<b>Nhiều bài hơn chưa chắc điểm cao hơn.</b> Thêm số lượng mà không ai soát thì độ tin cậy lại giảm.",
        "<b>Không sửa gì thì điểm phải đứng yên.</b> Chấm lại lần nữa vẫn 8,1. AI mà tự dưng tăng điểm là đang nịnh.",
        "<b>Lỗi khó chịu nhất là do mình bấm mới thấy.</b> Nút đóng khó bấm, giọng đọc chán: phải có người dùng thật mới chê ra được.")),
    khung(TIM, "👆 Bảng tự bấm thử (cầm điện thoại, 10 phút)", ul(
        "Mở app lần đầu, không ai chỉ, có biết bấm vào đâu không?",
        "Đang ở giữa bài, có lùi lại, bỏ qua, thoát ra được không? Vào lại có mất bài đang làm không?",
        "Nút có to, đều, nằm trong tầm ngón cái không? Có nút nào bị che không?",
        "Bật tiếng lên: có rõ, có đúng, có muốn nghe tiếp không?",
        "Đưa cho đứa bé dùng, mình ngồi im nhìn. Nó dừng ở đâu thì sửa ở đó.")),
    khung(XANH, "🚀 Đưa lên điện thoại: chọn đường nào", bang(["Cách", "Hợp khi nào"], [
        ["Trang web trên GitHub Pages, thêm ra màn hình chính", "Nên làm trước. Miễn phí, sửa xong là mọi máy có bản mới. iPhone: mở bằng Safari → Chia sẻ → Thêm vào MH chính. Android: mở bằng Chrome → menu ⋮ → Thêm vào màn hình chính"],
        ["File APK cho Android", "Muốn gửi file cho người quen cài. Máy sẽ hỏi quyền cài ứng dụng từ nguồn ngoài"],
        ["App Store, Google Play", "Khi đã có người dùng đều. Phải có tài khoản nhà phát triển trả phí và chờ duyệt. App cho trẻ em bị xét kỹ hơn"]])),
    vien(DO, "⚠️ Chỗ phải cẩn thận", ul(
        "<b>Học cách làm, không bê đồ của người ta.</b> Tính năng, cách sắp xếp thì học được. Mã nguồn, logo, nhân vật, hình, câu hỏi, bài giảng thì phải tự làm.",
        "<b>App dạy trẻ con mà sai là dạy sai.</b> Nhờ giáo viên hoặc phụ huynh soát đáp án, câu chữ trước khi cho nhiều bé dùng.",
        "<b>Trang GitHub Pages ai có link cũng xem được.</b> Không để họ tên, trường lớp, ảnh của bé trong app.",
        "Giọng đọc, phông chữ, hình lấy ở ngoài phải xem giấy phép có cho dùng không.")),
    rut_ra("Tìm thằng giỏi nhất, làm tương tự, bắt AI chấm điểm và so với nó, kém đâu bù đó, rồi tự tay bấm thử tới khi thấy sướng.",
           "App mình chọn làm mẫu đã phải là giỏi nhất chưa?", "Mình đang hơn nó ở chỗ nào, cho nhóm khách nào?", "Mình đã tự dùng hết một lượt chưa, hay mới nghe AI báo điểm?"),
]) + "</div>"

NHOM = "⑩ Tư duy đặt câu hỏi cho AI · "
BAI = ["ai", NHOM + "Bài 13 – Tìm app giỏi nhất, làm tương tự rồi nâng cấp cho hơn: chuyện thật làm app dạy học lớp 3–4 theo mẫu VioEdu",
       "AI có rất nhiều dữ liệu, nhưng phải có đích để nhắm. Muốn làm app gì thì tìm app tốt nhất trên thị trường, bảo AI làm cái tương tự, bắt nó chấm điểm và nâng cấp, rồi so với chính app đó để lòi ra chỗ mình kém mà bù. Xen giữa là tự tay dùng thử: nút bấm, bố trí, giọng đọc. Cuối cùng đưa lên GitHub và ra màn hình điện thoại. Có sẵn 8 câu lệnh để chép.",
       ["Nói nhu cầu, nhờ AI tìm app mạnh nhất để làm mẫu.",
        "Bảo làm tương tự, rồi thu hẹp cho đúng người dùng của mình.",
        "Bắt chấm điểm, nâng cấp đúng chỗ bị trừ.",
        "So với app mẫu, bù những chỗ còn kém.",
        "Tự dùng thử, chụp màn hình chỗ vướng gửi AI sửa.",
        "Đưa lên GitHub, thêm ra màn hình chính iPhone, Android."],
       "App giỏi nhất vừa là mẫu để học, vừa là thước để đo; mỗi vòng so sánh chỉ ra đúng chỗ kém nên nâng cấp không bị lan man.",
       "Sai lầm hay gặp: không đưa mẫu nên ra bản sơ sài; tin điểm AI tự chấm mà không tự dùng; bê nguyên hình, câu hỏi của app mẫu; ham nhiều bài mà không ai soát.",
       "Ghi chép riêng của người viết sổ tay khi làm app dạy học cùng Claude (12/2026)", h]

XEP_THEM = '["%sBài 13","%sBài 12"]' % (NHOM, NHOM)

if __name__ == "__main__":
    s = INDEX.read_text(encoding="utf-8")
    i = s.index("const T=") + 8
    d, e = json.JSONDecoder().raw_decode(s[i:])
    dau, duoi = s[:i], s[i + e:]
    if XEP_THEM not in duoi:
        assert duoi.count("const XEP=[") == 1
        duoi = duoi.replace("const XEP=[", "const XEP=[" + XEP_THEM + ",")
    k = next((n for n, t in enumerate(d) if t[1].startswith(NHOM + "Bài 13")), None)
    if k is None:
        d.append(BAI); k = len(d) - 1
    else:
        d[k] = BAI
    INDEX.write_text(dau + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + duoi, encoding="utf-8")
    print("bài", k, "tổng", len(d))
