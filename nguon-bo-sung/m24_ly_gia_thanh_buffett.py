# -*- coding: utf-8 -*-
# Mục "Tư duy doanh nhân – Lý Gia Thành" (r_tuduy), nhóm Chu kỳ: bài Lý Gia Thành & Buffett.
# Chạy: python3 nguon-bo-sung/m24_ly_gia_thanh_buffett.py  → thêm vào CUỐI mảng T của index.html
# (để link #meo-N của các bài cũ không đổi). Chạy lại thì thay bài cũ cùng tiêu đề.
import json
from pathlib import Path

INDEX = Path(__file__).resolve().parent.parent / "index.html"
DO, XANH, TIM, LAM = "#c8102e", "#0f766e", "#7b2cbf", "#1d6fb8"


def vien(mau, tieu_de, than):
    return (f'<div style="border-left:4px solid {mau};padding:2px 0 2px 12px"><div style="font-weight:700;color:{mau};margin-bottom:4px">{tieu_de}</div>{than}</div>')


def khung(mau, tieu_de, than):
    return (f'<div style="background:var(--card);border:1.5px solid {mau};border-radius:12px;padding:10px 12px"><div style="font-weight:800;color:{mau};margin-bottom:6px">{tieu_de}</div>{than}</div>')


def p(*a):
    return "".join(f'<p style="margin:0 0 8px">{x}</p>' for x in a)


def ul(*a):
    return '<ul style="margin:4px 0 0;padding-left:20px">' + "".join(f'<li style="margin:4px 0">{x}</li>' for x in a) + "</ul>"


def bang(dau, dong):
    o = "border:1px solid var(--line);padding:6px 7px;vertical-align:top;"
    h = "<tr>" + "".join(f'<th style="{o}font-weight:700;text-align:left">{x}</th>' for x in dau) + "</tr>"
    for r in dong:
        h += "<tr>" + "".join(f'<td style="{o}{"font-weight:700;" if i == 0 else ""}">{x}</td>' for i, x in enumerate(r)) + "</tr>"
    return f'<div style="overflow-x:auto"><table style="border-collapse:collapse;font-size:14.5px;line-height:1.45;min-width:100%">{h}</table></div>'


def so_do(*o):
    ds = []
    for mau, nhan, chu in o:
        ds.append(f'<div class="sdb" style="--c:{mau}"><i>{nhan}</i><p>{chu}</p></div>')
    return '<div data-sodo="1" class="sd"><b>🧭 Sơ đồ 1 phút – nhìn ra bản chất</b>' + '<div class="sda">▼</div>'.join(ds) + "</div>"


HINH = f'''<svg viewBox="0 0 340 215" role="img" aria-label="Giá đi từ 100 xuống 40 rồi về 100 và lên 200" style="width:100%;max-width:520px;display:block;margin:0 auto" font-size="12" fill="currentColor">
<line x1="20" y1="185" x2="325" y2="185" stroke="currentColor" opacity=".35"/>
<line x1="20" y1="105" x2="325" y2="105" stroke="currentColor" opacity=".3" stroke-dasharray="4 4"/>
<polyline points="50,105 125,153 220,105 300,25" fill="none" stroke="{LAM}" stroke-width="3" stroke-linejoin="round"/>
<circle cx="50" cy="105" r="6" fill="{DO}"/><circle cx="125" cy="153" r="6" fill="{XANH}"/><circle cx="220" cy="105" r="5" fill="{LAM}"/><circle cx="300" cy="25" r="5" fill="{LAM}"/>
<text x="50" y="78" text-anchor="middle" font-weight="700">100 đô</text><text x="50" y="93" text-anchor="middle">người đu đỉnh</text>
<text x="125" y="174" text-anchor="middle" font-weight="700">40 đô: người chờ mua</text>
<text x="230" y="123" font-weight="700">về 100 đô</text><text x="230" y="138">đu đỉnh: hoà</text><text x="230" y="153">mua đáy: ×2,5</text>
<text x="288" y="22" text-anchor="end" font-weight="700">lên 200 đô</text><text x="272" y="38" text-anchor="end">đu đỉnh: ×2</text><text x="258" y="54" text-anchor="end">mua đáy: ×5</text>
<text x="50" y="203" text-anchor="middle">hưng phấn</text><text x="125" y="203" text-anchor="middle">hoảng loạn</text><text x="220" y="203" text-anchor="middle">hồi phục</text><text x="300" y="203" text-anchor="middle">sóng mới</text></svg>'''

html = '<div style="display:flex;flex-direction:column;gap:16px;font-size:16.5px;line-height:1.65;color:var(--ink);text-align:left">' + "".join([
    so_do((TIM, "🎯 Bản chất", "Mua tài sản tốt dưới giá trị thật lúc người khác hoảng, mua bằng tiền của mình, rồi để thời gian và lãi kép làm việc"),
          (DO, "❌ Hay sai", "Đu đỉnh vì sợ lỡ, lướt sóng bằng tiền vay: thắng 10 lần, thua 1 lần là cháy tài khoản"),
          (XANH, "✅ Làm đúng", "Biết định giá → có sẵn tiền mặt → chờ hoảng loạn → mua nhiều phần → giữ 5 năm trở lên"),
          (LAM, "💡 Vì sao hiệu quả", "Giá mua thấp nên xuống thêm vẫn chịu được, lên lại thì lãi gấp nhiều lần người mua đỉnh")),
    khung(LAM, "📈 Cùng một cổ phiếu, hai số phận", HINH + ul(
        "Người mua <b>100 đô</b>: chờ 5 năm giá mới về bờ. Muốn nhân 2 thì giá phải lên 200.",
        "Người mua <b>40 đô</b>: giá về 100 là đã <b>×2,5</b>. Giá lên 200 là <b>×5</b>.",
        "Cùng doanh nghiệp, cùng ngày bán. Khác nhau đúng một chỗ: <b>giá mua</b>.")),
    khung(XANH, "🧮 Tính cho đúng: lãi bao nhiêu một năm?",
          "Ví dụ mua 40 đô, cổ tức 4 đô mỗi năm (bằng 10% giá mua; người mua 100 đô chỉ được 4%). Giá về 100 đô sau:" +
          bang(["Giá hồi sau", "Tổng nhận về", "Lãi kép mỗi năm"], [
              ["2 năm", "×2,7", "≈ 66%"], ["3 năm", "×2,8", "≈ 43%"], ["5 năm", "×3,0", "≈ 27%"], ["10 năm", "×3,5", "≈ 17%"]]) +
          '<div style="margin-top:8px">Mức <b>50% một năm</b> chỉ có khi giá hồi nhanh, khoảng 2–3 năm. Hồi sau 5 năm thì khoảng 27% một năm, vẫn rất cao. Người mua đỉnh 100 đô, sau 5 năm về bờ, chỉ được 4% một năm tiền cổ tức.</div>'),
    vien(TIM, "🧠 Điểm chung của hai ông", ul(
        "<b>Mua khi hoảng loạn.</b> Lúc đó hàng tốt cũng bị bán tháo, nên vừa rẻ vừa mua được số lượng lớn.",
        "<b>Mua dưới giá trị thật.</b> Tài sản và lợi nhuận đáng giá hơn số tiền bỏ ra. Phần chênh là đệm đỡ khi mình tính sai.",
        "<b>Không để nợ ép bán.</b> Không ai gọi đòi tiền thì mới chờ được 5 năm, 10 năm.",
        "<b>Khác sân chơi.</b> Buffett mua cổ phiếu và doanh nghiệp Mỹ. Lý Gia Thành mua đất Hồng Kông, nơi đất hiếm và người đông. Ai cũng chọn thứ mình hiểu và định giá được.")),
    vien(LAM, "📌 Dẫn chứng thực tế", ul(
        "<b>Lý Gia Thành, 1967:</b> Hồng Kông bạo loạn, nhiều người bán tháo nhà đất để rời đi. Ông tin khủng hoảng chỉ là tạm thời nên mua gom giá thấp.",
        "<b>Lý Gia Thành, 1979:</b> mua cổ phần Hutchison Whampoa từ ngân hàng HSBC giá 7,1 đô Hồng Kông một cổ phiếu. Chủ tịch Hutchison khi đó phản đối, cho rằng đáng 14,4 đô. Nếu tính như ông này thì Lý Gia Thành mua khoảng nửa giá trị, dù vẫn cao hơn giá trên sàn lúc đó.",
        "<b>Buffett, 2008:</b> vài ngày sau khi Lehman Brothers sụp, ông rót 5 tỷ đô vào Goldman Sachs, nhận cổ tức ưu đãi 10% một năm kèm quyền mua cổ phiếu giá 115 đô.",
        "<b>Sức mạnh lãi kép:</b> cổ phiếu Berkshire tăng bình quân 19,7% một năm suốt 1965–2025, chỉ số S&amp;P 500 gồm cổ tức là 10,5%. Hơn nhau chưa tới gấp đôi mỗi năm, nhưng sau 61 năm thành khoảng 61.000 lần so với khoảng 460 lần.")),
    khung(TIM, "🔎 Thế nào là rẻ thật? 6 câu hỏi trước khi mua", bang(["Câu hỏi", "Đạt", "Bỏ qua"], [
        ["Vì sao giá giảm?", "Cả thị trường hoảng loạn", "Chính doanh nghiệp hỏng, gian lận"],
        ["P/B so với chính nó", "Thấp hơn mức trung bình 5–10 năm của chính nó (chỉ xem với ngành hợp P/B, bảng dưới)", "Thấp vì tài sản ảo, hàng tồn, nợ khó đòi"],
        ["Tài sản có thật không?", "Tiền, nhà xưởng, đất, sau khi trừ nợ vẫn hơn vốn hoá", "Tài sản chỉ đẹp trên giấy"],
        ["Nợ vay", "Không vay hoặc vay ít, trả lãi thoải mái", "Sống nhờ đảo nợ"],
        ["Ngành 10 năm nữa còn không?", "Người ta vẫn phải dùng: điện, nước, thực phẩm, cảng", "Dễ bị công nghệ khác thay thế"],
        ["Tiền về tay mình", "Có lãi và trả cổ tức tiền mặt nhiều năm", "Lãi trên giấy, không có tiền"]]) +
        '<div style="margin-top:8px"><b>P/B</b> là giá cổ phiếu chia cho giá trị sổ sách mỗi cổ phiếu. Giá 40 đô, sổ sách 50 đô thì P/B = 0,8: trả 40 đồng để có 50 đồng tài sản. Nên xem kèm lợi nhuận, vì P/B thấp mà làm ăn thua lỗ thì vẫn là bẫy.</div>'),
    khung(LAM, "🏦 Ngành nào dùng P/B, ngành nào không", bang(["Ngành", "Dùng P/B?", "Lưu ý"], [
        ["Ngân hàng, chứng khoán", "Hợp nhất", "Tài sản chủ yếu là tiền, khoản vay, chứng khoán. Phải trừ nợ xấu chưa lộ"],
        ["Thép, hoá chất, xi măng", "Hợp", "Lãi thất thường nên P/E dễ lừa, thường thấp ở đỉnh chu kỳ. So P/B với quá khứ của chính nó"],
        ["Bất động sản, khu công nghiệp", "Dùng được, chưa đủ", "Đất ghi theo giá mua cũ. Nên định giá lại quỹ đất (RNAV)"],
        ["Bán lẻ, hàng tiêu dùng", "Ít ý nghĩa", "Tiền đến từ thương hiệu, vòng quay hàng. Xem P/E, dòng tiền"],
        ["Công nghệ", "Gần như không", "Máy móc, công nghệ cũ mất giá nhanh; phần mềm, thương hiệu tự xây phần lớn không nằm trong sổ. Xem tăng trưởng, lợi nhuận, dòng tiền"]]) +
        '<div style="margin-top:8px">P/B phải đi kèm <b>ROE</b> (lãi trên vốn). Ngân hàng P/B 1,5 mà ROE 20% có thể rẻ hơn ngân hàng P/B 0,8 mà ROE 6%.<br><b>Cách nhớ:</b> tài sản đẻ ra tiền thì xem P/B kèm ROE; thương hiệu, con người, công nghệ đẻ ra tiền thì xem P/E và dòng tiền.</div>'),
    khung(XANH, "❄️ Đời người chỉ cần 5–10 cú như vậy", bang(["Số cú ×2,5 liên tiếp", "Vốn thành", "100 triệu thành"], [
        ["1", "×2,5", "250 triệu"], ["3", "×15,6", "1,56 tỷ"], ["5", "×98", "9,8 tỷ"], ["7", "×610", "61 tỷ"]]) +
        '<div style="margin-top:8px">Đây là phép tính lý tưởng: cú nào cũng thắng và dồn hết vốn. Mỗi cú thường mất 5 năm trở lên, nên 5 cú là khoảng 25 năm. Đời thật sẽ thấp hơn. Bài học nằm ở chỗ khác: đây là phép <b>nhân</b>, chỉ cần một lần nhân với 0 là mất hết các cú trước. Vì vậy <b>không cháy</b> quan trọng hơn thắng to.</div>'),
    khung(DO, "🎢 Vì sao lướt sóng thắng 10 lần vẫn cháy", bang(["", "Đu đỉnh, lướt sóng, vay nợ", "Mua rẻ, giữ lâu"], [
        ["10 lần thắng", "Mỗi lần +20% thành ×6,2, nhìn rất nhanh", "Mấy năm liền có vẻ không làm gì"],
        ["1 lần thua", "Vay để mua gấp 5 lần vốn, giá giảm 20% là <b>mất sạch</b>", "Giá giảm thêm 20%, vẫn còn cổ phiếu, vẫn nhận cổ tức"],
        ["Ai quyết định lúc bán", "Công ty chứng khoán, ngân hàng", "Chính mình"],
        ["Thời gian", "Là kẻ thù, lãi vay chạy mỗi ngày", "Là bạn, lãi kép chạy mỗi năm"]])),
    vien("#b5651d", "🚧 Biết vậy, sao ít người làm được", ul(
        "<b>Không biết định giá.</b> Giá 100 xuống 40 mà không biết giá trị là 80 hay 20 thì không dám mua, hoặc mua nhầm.",
        "<b>Không hiểu chu kỳ.</b> Lúc sốt tưởng lên mãi, lúc sập tưởng hết đời.",
        "<b>FOMO theo đám đông.</b> Thấy người ta khoe lãi thì mua đuổi, đúng lúc đắt nhất.",
        "<b>Hết tiền đúng lúc cần.</b> Tiền đã nằm hết ở đỉnh thì hàng rẻ mấy cũng chỉ đứng nhìn.")),
    vien(DO, "🔄 Lật lại vấn đề: “không thể thua” là chưa đúng", ul(
        "<b>Khó thua, không phải không thể thua.</b> Buffett từng mất gần như trắng vụ công ty giày Dexter, và bán tháo cổ phiếu hàng không giữa dịch năm 2020. Ông thắng vì cú sai không đủ to để giết mình.",
        "<b>Phải chịu được lúc giá xuống.</b> Cổ phiếu Berkshire giảm 48,7% năm 1974 và 31,8% năm 2008.",
        "<b>40 đô vẫn có thể xuống 20 đô.</b> Không ai biết đâu là đáy. Có thứ rơi từ 100 rồi không bao giờ về lại.",
        "<b>Hai ông có dùng tiền người khác.</b> Vụ Hutchison, Lý Gia Thành chỉ trả trước 20%, phần còn lại trả chậm. Buffett đầu tư bằng cả tiền phí bảo hiểm khách đóng trước. Điểm hơn người là nguồn tiền đó rẻ, dài hạn, không ai đòi gấp. Khác hẳn vay ký quỹ.",
        "<b>Mình không phải Buffett.</b> Ông được mời những điều kiện riêng mà người thường không có. Học cách nghĩ, đừng chép thương vụ.")),
    '<div style="background:rgba(255,190,0,.18);border-radius:10px;padding:12px 14px"><div style="font-weight:700;margin-bottom:4px">🌱 Điều rút ra</div><div style="font-weight:600">Giàu bền không nhờ thắng nhiều lần, mà nhờ vài lần mua đúng thứ tốt lúc giá rẻ, và không lần nào để mình bị cháy.</div><div style="margin-top:10px;font-weight:700">Tự hỏi mình:</div><ul style="margin:4px 0 0;padding-left:20px;font-style:italic"><li style="margin:4px 0">Thứ mình định mua đáng giá bao nhiêu, và mình tính con số đó từ đâu?</li><li style="margin:4px 0">Nếu mua xong giá giảm thêm một nửa, mình mua thêm, ngồi yên hay bị ép bán?</li><li style="margin:4px 0">Mình mua vì nó rẻ, hay vì thấy người khác đang lãi?</li></ul></div>',
    '<div style="font-size:14px;color:var(--mute)">Số 100 – 40 – 200 đô là giả định để minh hoạ. Bài này ghi lại cách nghĩ, không phải lời khuyên mua bán mã nào.</div>',
]) + "</div>"

BAI = ["r_tuduy",
       "Chu kỳ · Vì sao Lý Gia Thành và Buffett thành huyền thoại: mua dưới giá trị thật lúc hoảng loạn, rồi để lãi kép làm việc",
       "Hai ông khác nghề nhưng chung một cách chơi: chờ lúc thị trường hoảng loạn, mua tài sản tốt với giá thấp hơn giá trị thật, ít bị nợ ép, rồi giữ nhiều năm. Cổ phiếu 100 đô rơi còn 40 đô, khi về lại 100 thì người mua đỉnh mới hoà vốn, còn người mua đáy đã có gấp 2,5 lần vốn, chưa kể cổ tức. Cả đời chỉ cần vài cú như vậy. Khó ở chỗ phải biết định giá, hiểu chu kỳ và không chạy theo đám đông.",
       ["Lúc thị trường bình thường: lập danh sách 5–10 tài sản tốt, tự tính giá trị và ghi sẵn giá muốn mua.",
        "Luôn để riêng một phần tiền mặt chờ cơ hội. Không dùng tiền sinh hoạt, không vay để mua.",
        "Khi cả thị trường hoảng loạn: hỏi đủ 6 câu (vì sao giảm, P/B so với 5–10 năm, tài sản thật, nợ, ngành, cổ tức). Trượt câu nào thì tìm hiểu lại hoặc bỏ.",
        "Chia tiền mua 3–4 lần, không dồn một lần, không dồn vào một mã.",
        "Giữ khi doanh nghiệp còn tốt, dùng cổ tức mua thêm. Bán khi giá vượt xa giá trị, hoặc khi lý do mua ban đầu đã sai.",
        "Bán xong thì quay về giữ tiền mặt, chờ chu kỳ sau."],
       "Mua rẻ thì được lợi hai lần: giá có giảm tiếp cũng lỗ ít hơn người mua đỉnh, giá hồi thì lãi nhiều hơn. Không bị nợ ép thì có thời gian, mà lãi kép chỉ cần thời gian và không bị đứt giữa chừng.",
       "Sai lầm hay gặp: thấy giảm 60% là tưởng rẻ mà không xem doanh nghiệp; chỉ nhìn P/B, quên nợ và lợi nhuận; vay để bắt đáy; tưởng “không thể thua” nên dồn hết vào một mã.",
       "Ghi chép riêng – Tư duy Lý Gia Thành & Buffett; Berkshire Hathaway – Thư cổ đông 2025 (bảng 1965–2025); Goldman Sachs – Lịch sử công ty, 2008; HK01 và Our China Story – Lý Gia Thành 1967, 1979 (xem 12/2026)",
       html]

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
