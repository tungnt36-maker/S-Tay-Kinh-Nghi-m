# -*- coding: utf-8 -*-
# Mục Dùng AI (ai): chùm "⑩ Tư duy đặt câu hỏi cho AI" – kinh nghiệm thật khi làm SEO chungkhoanso.com.vn (11–12/2026):
# không cần biết kỹ thuật, chỉ cần biết hỏi gì; vòng lặp đặt mục tiêu → chấm điểm → hỏi cách tối ưu → làm → đo → chấm lại.
import html as _h

C = "ai"
S = "⑩ Tư duy đặt câu hỏi cho AI"
VN = "🎯 Áp vào việc thật (SEO chungkhoanso.com.vn, web mới, sản phẩm mới)"
NG = ("Kinh nghiệm thực hành khi giao việc cho Claude làm SEO chungkhoanso.com.vn (11–12/2026); "
      "Google Search Central – SEO Starter Guide, hướng dẫn về nội dung hữu ích; Google Search Console Help")


def D(**kw):
    d = dict(cat=C, sub=S, vn_t=VN)
    d.update(kw)
    return d


def _bang(title, head, rows, note=""):
    e = lambda s: _h.escape(str(s), quote=True)
    th = "".join(f'<th style="border:1px solid var(--line);padding:6px 7px;text-align:left;background:var(--bg)">{e(x)}</th>' for x in head)
    tr = "".join("<tr>" + "".join(f'<td style="border:1px solid var(--line);padding:6px 7px;vertical-align:top{";font-weight:700" if j == 0 else ""}">{e(c)}</td>' for j, c in enumerate(r)) + "</tr>" for r in rows)
    nt = f'<div style="font-size:13px;color:var(--mute);margin-top:6px">{e(note)}</div>' if note else ""
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px;background:var(--card)">'
            f'<div style="font-weight:700;margin-bottom:8px">{e(title)}</div><div style="overflow-x:auto"><table style="border-collapse:collapse;font-size:14.5px;line-height:1.45;width:100%"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>{nt}</div>')


ENTRIES = [
D(kind="map",
 t="Bản đồ: làm sản phẩm bằng câu hỏi – Đặt mục tiêu → nhờ AI chấm điểm → hỏi cách tối ưu → làm → đo bằng số liệu thật → chấm lại",
 c="Không cần học kỹ thuật vẫn làm được web, tool, video, bài viết tốt: chỉ cần biết **hỏi gì**, còn **làm thế nào** là việc của AI. Bí quyết là một vòng lặp: đặt mục tiêu, nhờ AI chấm điểm để biết chỗ yếu nhất, hỏi AI cách tối ưu, để AI tự làm, rồi đo bằng số liệu thật và chấm lại. Điểm AI chấm là la bàn để biết sửa chỗ nào trước; người chấm cuối cùng là người dùng thật – với SEO là Google và người tìm kiếm, với video là lượt xem.",
 vis=dict(ch=[("1 · Đặt mục tiêu", "muốn gì: lên top Google, thêm khách, thêm lượt xem? Mục tiêu khác thì tiêu chí chấm khác"),
              ("2 · Nhờ AI chấm điểm", "thang 10, chia hạng mục, theo một bộ tiêu chí cố định"),
              ("3 · Hỏi cách tối ưu", "từ mức hiện tại lên 7–8 cần gì, lên 9 cần gì; xếp việc theo hiệu quả"),
              ("4 · Làm", "AI tự làm phần kỹ thuật; người làm phần chỉ mình làm được"),
              ("5 · Đo bằng số liệu thật", "Search Console, lượt xem, số khách – không chỉ nhìn điểm AI"),
              ("6 · Chấm lại", "so với lần trước, chọn đợt việc tiếp theo")], ch_t="🔄 Vòng lặp làm sản phẩm cùng AI"),
 bd=["**Bài 1 – 7 câu hỏi làm SEO web từ số 0:** chép và hỏi, không cần biết kỹ thuật.",
     "**Bài 2 – Nhờ AI chấm điểm rồi tự đề xuất phương án:** mẫu câu hỏi dùng cho mọi sản phẩm.",
     "**Bài 3 – Hỏi AI phân tích đối thủ và đề xuất từ khoá hàng loạt:** học cách làm, không sao chép.",
     "**Bài 4 – Câu chuyện thật SEO chungkhoanso.com.vn bằng câu hỏi:** điểm 6 lên 7,8 và các bài học."],
 noi=["Mục tiêu (bước 1) quyết định chấm theo tiêu chí nào (bước 2).",
      "Điểm chấm chỉ ra chỗ yếu nhất để hỏi cách tối ưu (bước 3) đúng chỗ.",
      "Số liệu thật (bước 5) kiểm tra xem điểm AI chấm có đúng không.",
      "Vòng lặp càng đều, sản phẩm càng tốt dần – mỗi vòng sửa chỗ yếu nhất."],
 khung=["1. Mình muốn đạt điều gì, đo bằng con số nào?",
        "2. Hiện tại được mấy điểm, hạng mục nào yếu nhất?",
        "3. Muốn lên 8–9 điểm thì còn thiếu gì?",
        "4. Việc nào AI tự làm được, việc nào chỉ mình làm được?",
        "5. Sau khi làm, con số thật có tăng không?",
        "6. Đợt tiếp theo sửa gì?"],
 vn=["**Làm SEO web mới:** có thể đưa nguyên file tóm tắt SEO (cẩm nang đã làm cho chungkhoanso.com.vn) cho AI đọc trước, rồi bảo 'làm theo tài liệu này cho web mới'. Hoặc viết lại ngắn cho dễ hiểu để giữ tư duy đặt câu hỏi.",
     "**Dùng cho mọi sản phẩm:** video TikTok, bài Facebook, tool, sổ tay – chỉ đổi mục tiêu và tiêu chí chấm."],
 ad=["Viết một câu mục tiêu trước khi hỏi AI.", "Nhờ AI chấm điểm theo bộ tiêu chí cố định.", "Hỏi cách tối ưu, để AI tự làm phần làm được.", "Đo bằng số liệu thật rồi chấm lại."],
 vs="Không cần biết làm, chỉ cần biết hỏi đúng và hỏi đều: vòng lặp chấm điểm – tối ưu – đo – chấm lại là cách người không chuyên vẫn làm ra sản phẩm tốt.",
 sl="hỏi lan man không có mục tiêu; chỉ tin điểm AI chấm mà không nhìn số liệu thật; mỗi lần chấm một kiểu tiêu chí.",
 ng=NG),

D(kind="tool",
 t="Bài 1 – 7 câu hỏi làm SEO web từ số 0: chép và hỏi, AI tự vào web kiểm tra, tự sửa, tự đưa lên Google",
 c="Người không biết SEO vẫn làm được nếu hỏi theo đúng 7 câu dưới đây, theo thứ tự. Mỗi câu ngắn, AI tự vào web kiểm tra rồi trả lời kèm việc cần làm và tự làm. Bảy câu tạo thành một vòng lặp: chấm điểm, sửa, xem đối thủ, đưa lên Google, đo lại – SEO thực chất chính là vòng lặp này. Có bước 'không sao chép' và bước kiểm tra định kỳ nên đi lâu dài không bị lệch.",
 vis=dict(ch=[("1 · Chấm điểm", "Chấm điểm SEO web [tên web] theo bộ chấm cố định, so với lần trước."),
              ("2 · Tối ưu", "Tự tối ưu 3 chỗ yếu nhất vừa chấm, sửa xong kiểm tra lại và chấm lại."),
              ("3 · Xem đối thủ", "Tìm các web cùng loại đang lên top cho từ khoá [từ khoá]. Họ có gì mình chưa có? Tự làm cho web mình, không sao chép."),
              ("4 · Lên 8–9 điểm", "Muốn lên 8–9 điểm thì còn thiếu gì? Việc nào tự làm được thì làm luôn, việc nào cần tôi thì nói."),
              ("5 · Đưa lên Google", "Vào Search Console gửi lập chỉ mục các trang vừa làm, ưu tiên trang quan trọng."),
              ("6 · Tự động", "Đặt việc tự động mỗi sáng: kiểm tra web có lỗi không, gửi 10 trang lên Google, báo lại."),
              ("7 · Kiểm tra định kỳ", "Tuần này web tăng hay giảm? Từ khoá nào lên, từ khoá nào xuống, cần sửa gì?")], ch_t="❓ 7 câu hỏi – chép và hỏi theo thứ tự",
          wl=(["Chrome có tiện ích Claude in Chrome", "Chrome đã đăng nhập sẵn trang quản trị web", "Tài khoản Google trong Chrome có quyền Chủ sở hữu Search Console", "Làm trong cùng một dự án Claude để AI đọc lại việc cũ"], ["Đưa mật khẩu cho AI gõ", "Tài khoản Google không có quyền Search Console – AI không gửi được trang", "Mỗi lần hỏi ở một cuộc trò chuyện rời", "Hỏi chung chung 'làm SEO đi' không có mục tiêu"]), wl_t="⚖️ Chuẩn bị trước khi hỏi"),
 kn="Câu 5 là bước cuối của mỗi đợt: **AI tự làm** trong Google Search Console qua Chrome – gửi lại sitemap, bấm 'Yêu cầu lập chỉ mục' cho trang mới hoặc vừa sửa. Mỗi ngày Google chỉ nhận khoảng 10 yêu cầu, nên gửi trang quan trọng trước. Muốn AI làm được, tài khoản Google đang đăng nhập trong Chrome phải có quyền Chủ sở hữu trong Search Console của web.",
 co="Người không chuyên thường kẹt vì không biết bắt đầu từ đâu và không biết đã làm đúng chưa. Bảy câu hỏi giải quyết cả hai: câu 1 cho biết đang ở đâu, câu 2–4 cho biết làm gì tiếp, câu 5–7 đưa kết quả lên Google và đo lại. AI làm phần tay chân và kỹ thuật; người giữ mục tiêu và nhịp hỏi đều đặn.",
 pha=["Chuẩn bị 3 thứ: tiện ích Chrome, đăng nhập trang quản trị, quyền Search Console.", "Hỏi câu 1 để có điểm mốc.", "Hỏi câu 2, 3, 4 – mỗi đợt một câu, để AI làm xong mới hỏi tiếp.", "Kết thúc mỗi đợt bằng câu 5.", "Hỏi câu 6 một lần để AI chạy việc tự động hằng ngày.", "Mỗi tuần hoặc mỗi tháng hỏi câu 7."],
 mau=[("Làm SEO web mới – đưa tài liệu cũ cho AI đọc", "Đọc tài liệu SEO tôi đã làm cho chungkhoanso.com.vn (đính kèm/đường dẫn). Áp đúng tư duy và 7 câu hỏi đó cho web mới [tên web, lĩnh vực]: bắt đầu bằng chấm điểm, rồi đề xuất phương án, tự làm phần làm được, việc nào cần tôi thì nói rõ."),
      ("Muốn tạm dừng hoặc làm tiếp", "Tạm dừng việc này, để nguyên như cũ. / Làm nốt đi.")],
 cc="Khi làm SEO cho chungkhoanso.com.vn, người làm web không học kỹ thuật SEO. Chỉ hỏi những câu ngắn như 'chấm điểm seo google', 'mày làm để tăng seo google đi, tự làm để tối ưu cao nhất đi', 'gửi link để google tìm'. AI tự rà web, sửa mô tả cho 17 trang, tiêu đề, ảnh, dữ liệu cấu trúc, thẻ chia sẻ Zalo/Facebook, rồi gửi sitemap lên Search Console. Điểm từ khoảng 6 lên 7,5–7,8 trong vài đợt.",
 vd="Một đợt mẫu: hỏi câu 1 → AI chấm 6/10, yếu nhất là mô tả trang và uy tín → hỏi câu 2 → AI sửa xong, chấm lại 7,5 → hỏi câu 5 → AI gửi trang lên Google.",
 vn=["**Web mới hoặc web tương tự:** chỉ thay tên web và từ khoá trong ngoặc vuông.", "**Không chỉ SEO:** đổi câu 1 thành 'chấm điểm video/bài viết/tool này' là dùng được cho sản phẩm khác."],
 bay=["Hỏi câu 2 khi chưa có điểm mốc ở câu 1.", "Quên câu 5 – trang sửa xong nhưng Google chưa biết.", "Hỏi cả 7 câu cùng lúc – AI làm dàn trải, khó kiểm."],
 pb=["AI làm được phần trên web; phần cần tài khoản riêng (Search Console, mạng xã hội) phải được cấp quyền trước.", "Kết quả SEO cần vài tuần đến vài tháng mới rõ."],
 ad=["Chuẩn bị 3 thứ trước khi hỏi.", "Hỏi theo thứ tự 7 câu.", "Mỗi đợt kết thúc bằng gửi trang lên Google.", "Hỏi câu kiểm tra định kỳ đều đặn."],
 vs="Chỉ cần biết hỏi gì, còn làm thế nào là việc của AI – 7 câu hỏi là một vòng lặp SEO trọn vẹn cho người không chuyên.",
 sl="hỏi khi chưa chuẩn bị quyền truy cập; bỏ bước gửi Google; hỏi dồn nhiều việc một lúc.",
 ng=NG),

D(kind="tool",
 t="Bài 2 – Nhờ AI chấm điểm rồi tự đề xuất phương án tối ưu: mẫu câu hỏi cho mọi sản phẩm, và vì sao phải chấm theo bộ tiêu chí cố định",
 c="Khi cả người làm lẫn AI đều đang 'vừa làm vừa học', nhờ AI chấm điểm là la bàn tốt nhất: điểm chỉ ra chỗ yếu nhất để sửa trước. Nhưng la bàn phải cố định thì mới chỉ đúng hướng. Nếu mỗi lần chấm AI xem những trang khác nhau, dùng tiêu chí khác nhau, điểm sẽ lên xuống thất thường dù sản phẩm không đổi. Vì vậy cần một **bộ chấm điểm cố định** (hạng mục, trọng số, trang mẫu) và mỗi lần chấm kèm **số liệu thật**.",
 raw=[_bang("📏 Bộ chấm điểm SEO cố định (mẫu dùng cho chungkhoanso.com.vn)", ["Hạng mục", "Trọng số", "Chấm gì"], [
     ["Kỹ thuật", "10%", "trang mở được, không chặn Google, sitemap, tốc độ"],
     ["Tiêu đề, mô tả", "10%", "đúng từ khoá, độ dài vừa, không trùng"],
     ["Đúng ý người tìm", "15%", "người tìm thấy ngay thứ họ cần ở đầu trang"],
     ["Nội dung riêng", "15%", "có chữ do người viết, bài phân tích, bài kiến thức"],
     ["Liên kết nội bộ", "10%", "các trang dẫn qua lại, không link hỏng"],
     ["Uy tín", "15%", "trang Giới thiệu, người đứng tên, số liệu có nguồn"],
     ["Link từ bên ngoài", "15%", "web, báo, nhóm, kênh mạng xã hội dẫn về"],
     ["Người thật quay lại", "10%", "số khách thật mỗi ngày, sau khi lọc máy tự động"]],
     "Mỗi lần chấm: cùng hạng mục, cùng 6 trang mẫu, ghi kèm số từ khoá top 10, lượt bấm, số khách thật vào nhật ký điểm.")],
 vis=dict(
          wl=(["Một bộ tiêu chí dùng mãi", "Cùng trang mẫu mỗi lần", "Kèm số liệu Google", "Ghi nhật ký điểm để so sánh"], ["Mỗi lần hỏi 'chấm điểm' một kiểu", "Chỉ nhìn điểm AI, không nhìn số thật", "Đổi trang chấm mỗi lần", "Không ghi lại điểm lần trước"]), wl_t="⚖️ Chấm điểm đáng tin – chấm điểm thất thường"),
 kn="Điểm AI chấm là **ý kiến**, không phải điểm của Google. Nó chỉ đáng tin khi số liệu thật (số trang được lập chỉ mục, số từ khoá lọt top 10, lượt hiện, lượt bấm, số khách thật) tăng theo. Mục tiêu khác nhau thì tiêu chí khác nhau: muốn lên top Google chấm khác, muốn thêm khách mở tài khoản chấm khác.",
 co="Con người khó tự nhìn ra điểm yếu của sản phẩm mình làm. AI chấm theo hạng mục biến cảm giác 'chưa ổn' thành danh sách việc cụ thể xếp theo thứ tự. Bộ tiêu chí cố định biến các lần chấm thành một đường tiến bộ so sánh được, thay vì những con số rời rạc.",
 pha=["Đặt mục tiêu một câu.", "Nhờ AI lập bộ chấm điểm cố định cho mục tiêu đó, lưu vào tài liệu.", "Mỗi lần chấm: theo đúng bộ đó, kèm số liệu thật, ghi nhật ký.", "Hỏi AI đề xuất phương án lên 7–8 rồi lên 9 điểm.", "Để AI tự làm phần làm được; mình làm phần còn lại.", "Chấm lại sau mỗi đợt."],
 mau=[("Chấm điểm rồi đề xuất phương án (mọi sản phẩm)", "Chấm điểm [tên web/sản phẩm] trên thang 10, chia theo từng hạng mục. Sau đó tự đề xuất phương án tối ưu: từ mức hiện tại lên 7–8 điểm cần làm gì, lên 9 điểm cần làm gì. Xếp việc theo thứ tự hiệu quả nhất, việc nào tự làm được thì làm luôn, việc nào cần tôi thì nói rõ."),
      ("Lập bộ chấm cố định", "Lập bộ chấm điểm cố định cho [sản phẩm] với mục tiêu [mục tiêu]: 6–8 hạng mục, trọng số, cách chấm, trang/mẫu chấm cố định, số liệu thật cần ghi kèm. Từ nay mỗi lần tôi bảo 'chấm điểm' thì chấm đúng theo bộ này và ghi vào nhật ký."),
      ("Sau mỗi đợt", "Chấm lại điểm, so với lần trước, rồi đề xuất đợt tiếp theo.")],
 cc="Khi làm SEO chungkhoanso.com.vn, mỗi lần hỏi 'chấm điểm' ở các cuộc trò chuyện khác nhau ra một con số khác: 6, 6,5, 7,5, 7,8, rồi 5,5 – vì mỗi lần AI xem trang khác, dùng tiêu chí khác. Sau đó lập bộ chấm cố định 8 hạng mục, 6 trang mẫu, có nhật ký điểm; từ đó điểm chỉ đổi khi web thật sự đổi.",
 vd="Dòng nhật ký mẫu: 21/12/2026 – 5,5 điểm – khoảng 10 từ khoá top 10 – khoảng 12 khách Việt thật/ngày – mốc đầu tiên theo bộ chấm cố định.",
 vn=["**Video TikTok:** mục tiêu lượt xem và người theo dõi; hạng mục: móc câu 3 giây, nội dung, hình ảnh, giọng đọc, lời kêu gọi.", "**Tool, sổ tay:** hạng mục độ đúng, độ sâu, dễ hiểu, hình minh hoạ, tốc độ."],
 bay=["Tin điểm AI như điểm của Google.", "Đổi tiêu chí mỗi lần chấm.", "Không ghi điểm lần trước nên không biết tiến hay lùi."],
 pb=["Bộ chấm điểm nên xem lại khi đổi mục tiêu.", "Một số hạng mục (link bên ngoài, người dùng thật) tăng chậm, cần nhiều tháng."],
 ad=["Đặt mục tiêu trước.", "Lập bộ chấm điểm cố định.", "Chấm kèm số liệu thật, ghi nhật ký.", "Hỏi phương án lên 8–9 điểm sau mỗi lần chấm."],
 vs="Chấm điểm liên tục là la bàn khi chưa có chuyên gia – nhưng la bàn phải cố định và được kiểm bằng số liệu thật thì mới chỉ đúng đường.",
 sl="chấm mỗi lần một kiểu; chỉ nhìn điểm AI; không ghi nhật ký điểm.",
 ng=NG),

D(kind="tool",
 t="Bài 3 – Hỏi AI phân tích đối thủ và tự đề xuất từ khoá cho hàng loạt trang (ví dụ 1.600 mã cổ phiếu) – học cách làm, không sao chép",
 c="Muốn hơn đối thủ phải biết họ đang làm gì. Hỏi AI theo 3 bước: ai đang đứng top cho từ khoá của mình, họ có gì mình chưa có, rồi đề xuất cách làm hơn họ. Học **cách làm** (loại trang, tab, bố cục, bộ từ khoá), không chép **nội dung** (chữ, hình, số liệu của họ). Với web có hàng nghìn trang cùng loại (mã cổ phiếu, sản phẩm), có thể nhờ AI tự đề xuất bộ từ khoá cho toàn bộ và chia nhóm ưu tiên.",
 vis=dict(ch=[("Ai đang top", "Gõ thử từ khoá [từ khoá] trên Google thì web nào đứng top 10? Chia ra web ai cũng biết và web ít người để ý."),
              ("So sánh", "So trang [trang của mình] với 3 web đứng đầu: họ có mục, tab, thông tin gì mình chưa có? Mình có gì họ chưa có?"),
              ("Đề xuất & làm", "Đề xuất việc cần làm để hơn họ, tự làm luôn, không sao chép.")], ch_t="🔍 3 câu hỏi phân tích đối thủ",
          wl=(["Loại trang, tab, bố cục", "Cách đặt tiêu đề, bộ từ khoá", "Tính năng họ có (lịch cổ tức, khối ngoại từng mã)", "Số liệu lấy từ nguồn gốc"], ["Chép nguyên câu chữ, bài viết, hình", "Quét số liệu từ web đối thủ", "Dùng tên, logo, giao diện giống hệt", "Chỉ làm bằng họ mà không có gì riêng"]), wl_t="⚖️ Được học – không được làm"),
 kn="Với hàng nghìn trang cùng khuôn, mỗi trang nhắm một bộ từ khoá theo mẫu. Ví dụ web chứng khoán, mỗi mã: cổ phiếu + mã, giá cổ phiếu + mã hôm nay, cổ tức, báo cáo tài chính, định giá, tên công ty. Chia 3 nhóm ưu tiên theo số lần xuất hiện trên Google và mức quan tâm; trang đang ở vị trí 8–20 đẩy lên top 10 trước. Nhóm trang quan trọng nhất (khoảng 50–100) phải làm dày nội dung riêng, vì hàng nghìn trang giống nhau dễ bị Google đánh giá thấp.",
 co="Đối thủ đứng top là bằng chứng Google đang thưởng cho kiểu trang nào. Học cấu trúc của họ giúp không làm mò; làm bằng dữ liệu và góc nhìn riêng giúp vượt họ. Sao chép thì vừa vi phạm bản quyền, vừa bị Google coi là nội dung trùng.",
 pha=["Hỏi AI ai đang đứng top cho từ khoá chính.", "So trang của mình với 3 web đầu.", "Để AI đề xuất và tự làm phần thiếu, bằng số liệu gốc.", "Với trang hàng loạt: nhờ AI đề xuất bộ từ khoá và nhóm ưu tiên.", "Làm dày nhóm trang quan trọng nhất trước.", "Gửi trang lên Google và đo sau vài tuần."],
 mau=[("Đề xuất từ khoá hàng loạt", "Tự đề xuất bộ từ khoá SEO cho toàn bộ [loại trang, ví dụ mã cổ phiếu] trên web. Mỗi trang gồm: từ khoá chính, từ khoá phụ, tên thương hiệu. Chia thành 3 nhóm ưu tiên theo số lần hiện trên Google và mức độ quan tâm. Trang nào đang ở vị trí 8–20 thì đẩy lên top 10 trước. Lập bảng rồi tự áp lên từng trang."),
      ("Muốn hơn đối thủ", "Mình có gì mà đối thủ không có? Đề xuất cách làm nổi bật điểm đó trên trang để người tìm và Google thấy.")],
 cc="Khi làm chungkhoanso.com.vn, nhìn các web chứng khoán lớn đều có trang riêng cho từng mã, lịch cổ tức, khối ngoại từng mã, trang ngành. AI làm những loại trang đó cho web bằng dữ liệu gốc (Vietcap, VNDirect, HOSE), không chép chữ hay số của đối thủ. Từ khoá 'cổ phiếu + tên mã' cho khoảng 1.500 mã là hướng hay nhất vì ít đối thủ chăm, dữ liệu đổi mỗi phiên.",
 vd="Trang chứng.com chỉ có một trang bảng giá nhưng vẫn lên cho từ khoá 'chứng khoán hôm nay': người gõ từ khoá đó muốn xem bảng giá ngay, và họ mở lại mỗi ngày. Bài học: hiểu người tìm muốn gì trước khi làm trang.",
 vn=["**Web chứng khoán:** lợi thế riêng là Robot AI, độ rộng thị trường, nhận định của người làm môi giới – đối thủ không có.", "**Web bán hàng:** thay 'mã cổ phiếu' bằng 'sản phẩm', từ khoá: tên sản phẩm + giá, đánh giá, so sánh."],
 bay=["Chép nội dung đối thủ rồi bảo AI 'viết lại'.", "Hàng nghìn trang chỉ thay tên, không có gì riêng.", "Đuổi theo từ khoá quá rộng mà báo lớn đang chiếm."],
 pb=["Kết quả tìm kiếm AI thấy có thể khác Google tại Việt Nam – thứ hạng thật xem trong Search Console.", "Mã/sản phẩm lớn cạnh tranh cao, thường cần 6–12 tháng và link uy tín."],
 ad=["Hỏi ai đang top.", "So 3 web đầu.", "Để AI đề xuất và làm bằng dữ liệu gốc.", "Đề xuất từ khoá hàng loạt, làm dày nhóm ưu tiên trước."],
 vs="Nhìn đối thủ để biết Google thưởng kiểu trang nào, rồi làm bằng dữ liệu và góc nhìn riêng – học cách làm, không chép nội dung, mới vượt được họ.",
 sl="sao chép nội dung; trang hàng loạt không có gì riêng; chọn từ khoá quá rộng.",
 ng=NG),

D(kind="tool",
 t="Bài 4 – Câu chuyện thật: SEO chungkhoanso.com.vn bằng câu hỏi (11–12/2026) – điểm 6 lên 7,8, và 5 bài học",
 c="chungkhoanso.com.vn là web dữ liệu chứng khoán chạy WordPress, do một người làm. Không ai trong cuộc biết SEO bài bản – người làm web hỏi, AI làm, cả hai cùng 'vừa làm vừa học'. Toàn bộ quá trình đi bằng những câu hỏi ngắn: chấm điểm, hỏi cách tối ưu, giao làm, xem đối thủ, gửi lên Google, chấm lại. Kết quả sau vài tuần: điểm từ khoảng 6 lên 7,5–7,8; khoảng 1.500 trang mã, 112 trang ngành, sitemap gần 12.000 đường dẫn; từ khoá 'khối ngoại hôm nay' vào top 5–7.",
 vis=dict(tl=[("Mở đầu", "'mày làm seo google web này dc ko' → AI rà lỗi: tiêu đề dài, thiếu mô tả, H1 là 'Home'"),
              ("Chấm & sửa", "'chấm điểm' → 6/10; 'tự làm để tối ưu cao nhất' → mô tả 17 trang, ảnh, dữ liệu cấu trúc, thẻ chia sẻ → 7,5"),
              ("Xem đối thủ", "'web tương tự', 'so sánh với Simplize, WiChart' → học trang câu chuyện, lời khen thật, nêu rõ miễn phí"),
              ("Chọn từ khoá", "'cổ phiếu + tên mã' cho 1.500 mã → trang từng mã, cổ tức, khối ngoại, trang ngành"),
              ("Lên Google", "'gửi link để google tìm' → AI gửi sitemap, yêu cầu lập chỉ mục; việc tự động mỗi sáng 10 trang"),
              ("Chuẩn hoá", "lập bộ chấm điểm cố định, nhật ký điểm, cẩm nang 7 câu hỏi")], tl_t="🕰️ Hành trình SEO bằng câu hỏi"),
 kn="Năm bài học: (1) **điểm chấm phải theo bộ cố định** – không thì mỗi lần một số; (2) **số khách từ Mỹ tăng vọt phần lớn là máy tự động** (máy chủ Google, bot AI, công cụ SEO), không phải người đọc – xem số khách Việt thật mới đúng; (3) **bước cuối luôn là AI tự gửi trang lên Google**, cần tài khoản Google có quyền Search Console; (4) **hiểu người tìm muốn gì** – người gõ 'chứng khoán hôm nay' muốn thấy bảng giá ngay; (5) **phần chỉ người làm được** – link từ kênh TikTok, Facebook, trang Giới thiệu người thật, nhận định riêng – mới là thứ đưa lên 8–9 điểm.",
 co="Kỹ thuật lên nhanh vì AI làm giỏi; uy tín và người dùng thật lên chậm vì cần người thật và thời gian. Câu hỏi đúng giúp đi nhanh phần đầu; kiên nhẫn và kênh riêng quyết định phần sau.",
 pha=["Hỏi chấm điểm để có mốc.", "Giao AI sửa phần kỹ thuật, tiêu đề, mô tả.", "Xem đối thủ, chọn từ khoá dài ít cạnh tranh.", "Làm trang hàng loạt có dữ liệu thật.", "AI gửi trang lên Google, chạy việc tự động.", "Người làm web lo uy tín và kéo người thật từ kênh riêng."],
 mau=[("Câu hỏi đã dùng thật", "chấm điểm seo google / mày tối ưu dc lên 9 điểm k / mày làm để tăng seo google đi, tự làm để tối ưu cao nhất đi / số trang web tương tự / so sánh với simplize / làm thêm khối ngoại mua bán… để đẩy seo lên / gửi link để google tìm / tạm dừng cái này / làm nốt đi")],
 cc="Một buổi sáng, thống kê báo hơn 10.000 khách Mỹ trong 30 ngày, chỉ khoảng 350 khách Việt Nam. Hỏi AI 'sao dân Mỹ lại vào nhiều hơn', AI mở trang thống kê: gần như toàn bộ là 'Máy tính · Linux · Chrome', vào thẳng, xem 1 trang trong 4 giây lúc nửa đêm – máy tự động. Bài học: không chặn (vì có Google trong đó), chỉ lọc khỏi thống kê để thấy đúng người thật.",
 vd="Mốc 21/12/2026: 5,5 điểm theo bộ chấm cố định (chặt hơn các lần chấm cảm tính trước); kỹ thuật 8,5, tiêu đề 7,5, uy tín 2,5–3; khoảng 12 khách Việt thật mỗi ngày từ Google.",
 vn=["**Web mới:** đưa nguyên tài liệu tóm tắt SEO cho AI đọc, rồi đi lại đúng hành trình này.", "**Đi kèm thương hiệu cá nhân:** mỗi video, bài viết gắn link về trang liên quan trên web."],
 bay=["Mừng vì lượng khách tăng mà không xem là người hay máy.", "Nghĩ sửa kỹ thuật xong là lên top.", "Bỏ bước gửi trang lên Google."],
 pb=["Con số trong bài là mốc tại thời điểm 12/2026; thứ hạng thay đổi liên tục.", "Từ khoá lớn cần 6–12 tháng và link uy tín."],
 ad=["Đọc lại hành trình trước khi làm web mới.", "Lập bộ chấm cố định ngay từ đầu.", "Lọc máy tự động khỏi thống kê.", "Kéo người thật từ kênh riêng về web."],
 vs="Một người không chuyên vẫn làm SEO được bằng câu hỏi – AI lo phần kỹ thuật, người lo mục tiêu, uy tín và người dùng thật.",
 sl="tin số khách ảo; chấm điểm cảm tính; bỏ phần uy tín và kênh riêng.",
 ng=NG),
]
