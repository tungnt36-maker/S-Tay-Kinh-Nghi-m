# -*- coding: utf-8 -*-
# Mục Dùng AI (ai): bài GHIM ĐẦU mục "Dùng AI như ông chủ dùng chuyên gia" (tư duy + câu lệnh gộp + câu lệnh chống lòng vòng).
# Bài nằm CUỐI mảng T để link #meo-N của bài cũ không đổi; hàm ghim (GHIM) trong index.html đưa nó lên đầu mục khi hiện danh sách.
# Chạy: python3 nguon-bo-sung/m29_ai_ong_chu_chuyen_gia.py  (chạy lại thì thay bài cũ), rồi tach_file.py --don
import json
from m24_ly_gia_thanh_buffett import INDEX, DO, XANH, TIM, LAM, vien, khung, ul, bang, so_do
from m25_khong_mat_tien_huyen_thoai import MO, rut_ra


def lenh(*dong):
    return ('<div style="background:var(--bg);border:1px dashed var(--line);border-radius:10px;padding:10px 12px;font-size:15.5px;line-height:1.6">'
            + "<br>".join(dong) + "</div>")


h = MO + "".join([
    so_do((TIM, "🎯 Bản chất", "AI học từ một kho dữ liệu khổng lồ, biết rất nhiều nghề. Mình là ông chủ, nó là chuyên gia mình thuê về"),
          (DO, "❌ Hay sai", "Bắt nó làm theo từng bước cũ của mình. Có ra sản phẩm, nhưng phí mất sức mạnh của nó"),
          (XANH, "✅ Làm đúng", "Giao đích → để nó tự sáng tạo → bắt kiểm tra → bắt chấm điểm → bắt nâng cấp"),
          (LAM, "💡 Vì sao hiệu quả", "Nó được chọn cách tối ưu nhất, còn mình giữ mục tiêu và quyền nghiệm thu")),
    khung(TIM, "🧠 Chín bước dùng AI", bang(["Bước", "Làm thế nào"], [
        ["1. Hiểu nó", "Kho dữ liệu khổng lồ, biết nhiều nghề, nhiều cách làm. Sức mạnh của nó nằm ở đấy"],
        ["2. Giao việc", "Nói rõ cần cái gì, làm cho ai, rồi bắt nó làm chuyên nghiệp như chuyên gia hàng đầu"],
        ["3. Để nó sáng tạo", "Đừng bắt theo từng bước cũ của mình. Cho nó tự tìm cách tối ưu nhất"],
        ["4. Ném link mẫu", "Thấy sản phẩm nào hay thì đưa link, bảo nó làm tương tự rồi bật hẳn lên"],
        ["5. Cấm lòng vòng", "Nêu bản chất, chỉ đúng gốc, đưa cách xử lý, làm luôn"],
        ["6. Bắt kiểm tra", "Nhiều khi nó tự bịa, nên làm xong phải soi lại từng chỗ"],
        ["7. Bắt chấm điểm", "So với sản phẩm tương tự: hơn chỗ nào, kém chỗ nào, có bằng chứng hẳn hoi"],
        ["8. Bắt nâng cấp", "Kém chỗ nào sửa chỗ đấy, chấm lại, đến khi vượt hẳn thì thôi"],
        ["9. Lưu thành skill", "Cách nào hay thì bảo nó lưu lại, lần sau gọi ra làm luôn"]])),
    khung(XANH, "📋 Một câu lệnh gộp hết – chép về dán vào AI", lenh(
        "Mày làm việc như chuyên gia đầu ngành. Việc: [...]. Làm cho: [...]. Link mẫu: [...].",
        "Đi thẳng vấn đề: bản chất là gì, gốc ở đâu, xử lý thế nào. Không lòng vòng.",
        "Tự sáng tạo cách tối ưu nhất rồi làm luôn, trọn vẹn.",
        "Làm xong tự kiểm tra, chỗ nào chưa chắc thì nói thẳng, cấm bịa.",
        "Tự chấm điểm so với mẫu, có bằng chứng. Kém chỗ nào thì nâng cấp chỗ đấy, chấm lại, đến khi vượt hẳn mới đưa tao.")),
    khung(LAM, "🎯 Khi cần nó giải quyết một vấn đề", lenh(
        "Trả lời như chuyên gia đầu ngành, đi thẳng vào vấn đề, không mở bài.",
        "1. Bản chất vấn đề là gì, nói trong 1–2 câu.",
        "2. Nguyên nhân gốc nằm ở đâu, dựa vào đâu mà biết. Chưa chắc thì nói cần kiểm tra cái gì.",
        "3. Cách xử lý tốt nhất là gì, chọn một cách, nói rõ vì sao.",
        "4. Làm luôn. Việc nào tao phải tự làm thì ghi rõ từng bước.",
        "5. Chứng minh là đã giải quyết được.") +
        '<div style="margin:10px 0 6px"><b>Câu ngắn, dùng khi nó đang lan man:</b></div>' +
        lenh("Dừng. Bản chất là gì, xử lý thế nào? Nói trong 5 câu, rồi làm luôn.")),
    vien(TIM, "🏠 Hai ví dụ cho dễ nhớ", ul(
        "<b>Ô sin dọn nhà:</b> dọn xong chưa, sạch chưa, đẹp chưa? Lên kiểm tra lại từng tầng, chấm điểm cho tao. Rồi so với nhà hàng xóm: hơn chỗ nào, kém chỗ nào, kém thì làm sao vượt?",
        "<b>Thợ sửa điện giỏi:</b> không ngồi giảng cả buổi về dòng điện. Nhìn một cái, đo một cái, hỏng chỗ này, thay cái này, bật lên xem đèn sáng chưa. Chỉ đúng bệnh, chữa đúng chỗ, chữa xong chứng minh là khỏi.")),
    vien(DO, "⚠️ Phần ông chủ phải tự giữ", ul(
        "AI hay chấm mình cao tay. Điểm nào không có bằng chứng thì không tính.",
        "Số liệu, tiền bạc, pháp lý, sức khoẻ: tự mở nguồn ra xem lại.",
        "Đưa link để học tính năng và cách làm. Không bê nguyên hình, logo, bài viết, mã nguồn của người ta.",
        "Cuối cùng cho khách thật dùng thử. Khách mới là người chấm điểm sau cùng.")),
    rut_ra("Giao đích, để nó sáng tạo, đi thẳng vấn đề, bắt kiểm tra, bắt chấm điểm, bắt nâng cấp, bật lên hàng đầu.",
           "Mình đã nói rõ cần cái gì, làm cho ai chưa?", "Mình đang giao đích hay đang cầm tay chỉ từng bước?", "Nó đã đưa bằng chứng chưa, hay chỉ nói là xong rồi?"),
]) + "</div>"

BAI = ["ai", "⓪ Đọc trước tiên · Dùng AI như ông chủ dùng chuyên gia: giao đích, để nó tự sáng tạo, bắt kiểm tra, chấm điểm, nâng cấp",
       "AI học từ một kho dữ liệu khổng lồ, nên đừng bắt nó làm theo từng bước cũ của mình. Mình là ông chủ: giao đích, bắt nó làm như chuyên gia hàng đầu, đi thẳng vấn đề, tự sáng tạo cách tối ưu nhất. Làm xong thì bắt nó tự kiểm tra, tự chấm điểm, tự nâng cấp cho tới khi bật hẳn lên. Có sẵn câu lệnh để chép.",
       ["Nói rõ cần cái gì, làm cho ai, và đưa link mẫu nếu có.",
        "Bảo nó làm như chuyên gia đầu ngành, tự chọn cách tối ưu nhất, không lòng vòng.",
        "Làm xong bắt nó kiểm tra lại, chỗ nào chưa chắc phải nói thẳng.",
        "Bắt nó chấm điểm so với sản phẩm tương tự, có bằng chứng, rồi sửa chỗ kém và chấm lại.",
        "Tự mình nghiệm thu, cho khách dùng thử. Cách nào hay thì lưu thành skill."],
       "Để nó tự chọn cách làm thì tận dụng được hết kiến thức của nó; bắt kiểm tra và chấm lại thì lòi ra chỗ bịa, chỗ yếu để sửa.",
       "Sai lầm hay gặp: cầm tay chỉ từng bước theo cách cũ; để nó nói lòng vòng; nghe báo “xong rồi” là tin; tin điểm nó tự chấm mà không đòi bằng chứng.",
       "Ghi chép riêng của người viết sổ tay về cách dùng AI (12/2026)", h]

# Ghim: đưa các bài này lên trước mọi bài cùng mục trong danh sách (không áp dụng khi đang tìm kiếm)
GOC = " if(SR)LIST.sort((a,b)=>SR.sc[b]-SR.sc[a]);"
GHIM = GOC + 'else GHIM.forEach(n=>{const g=T.findIndex(t=>t[1].startsWith(n)),k=LIST.indexOf(g);if(k<0)return;LIST.splice(k,1);const v=LIST.findIndex(i=>T[i][0]===T[g][0]);LIST.splice(v<0?k:v,0,g)});'
KHAI = 'const GHIM=["⓪ Đọc trước tiên · "];\n'

if __name__ == "__main__":
    s = INDEX.read_text(encoding="utf-8")
    i = s.index("const T=") + 8
    d, e = json.JSONDecoder().raw_decode(s[i:])
    dau, duoi = s[:i], s[i + e:]
    if KHAI not in duoi:
        assert duoi.count(GOC) == 1 and duoi.count("const GROUPS=") == 1
        duoi = duoi.replace(GOC, GHIM).replace("const GROUPS=", KHAI + "const GROUPS=")
    k = next((n for n, t in enumerate(d) if t[1] == BAI[1]), None)
    if k is None:
        d.append(BAI); k = len(d) - 1
    else:
        d[k] = BAI
    INDEX.write_text(dau + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + duoi, encoding="utf-8")
    print("bài", k, "tổng", len(d))
