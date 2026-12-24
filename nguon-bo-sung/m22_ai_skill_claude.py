# -*- coding: utf-8 -*-
# Mục Dùng AI (ai): chùm "⑫ Skill của Claude" – copy đối thủ → bản thô → ép lên chuyên gia → sửa lỗi → nâng điểm,
# đội tác nhân (viết bài, đăng tin, tổng kiểm tra), đóng gói thành Skill thật (SKILL.md). Ghi chép 12/2026.
import html as _h

C = "ai"
S = "⑫ Skill của Claude"
VN = "🎯 Áp vào việc thật (phần mềm, web, video, bài đăng)"
NG = "Ghi chép riêng của người viết sổ tay khi làm phần mềm, web, video cùng Claude (12/2026)"
NG_SKILL = NG + "; Claude Docs – Create custom skills; Claude Help Center – How to create custom skills (xem 12/2026)"


def D(**kw):
    d = dict(cat=C, sub=S, vn_t=VN, co_t="⚙️ Vì sao hiệu quả – bản chất")
    d.update(kw)
    return d


def _khung(title, inner, note=""):
    nt = f'<div style="font-size:13px;color:var(--mute);margin-top:6px">{_h.escape(note)}</div>' if note else ""
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px;background:var(--card)">'
            f'<div style="font-weight:700;margin-bottom:8px">{_h.escape(title)}</div>{inner}{nt}</div>')


def _bang(title, head, rows, note=""):
    e = lambda s: _h.escape(str(s), quote=True)
    th = "".join(f'<th style="border:1px solid var(--line);padding:6px 7px;text-align:left;background:var(--bg)">{e(x)}</th>' for x in head)
    tr = "".join("<tr>" + "".join(f'<td style="border:1px solid var(--line);padding:6px 7px;vertical-align:top{";font-weight:700" if j == 0 else ""}">{e(c)}</td>' for j, c in enumerate(r)) + "</tr>" for r in rows)
    return _khung(title, f'<div style="overflow-x:auto"><table style="border-collapse:collapse;font-size:14.5px;line-height:1.45;width:100%"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>', note)


def _chat(title, lines, note=""):
    """Dựng lại đoạn trò chuyện: ("toi", câu) bên phải, ("ai", câu) bên trái."""
    o = ""
    for who, s in lines:
        me = who == "toi"
        o += (f'<div style="display:flex;justify-content:{"flex-end" if me else "flex-start"};margin:6px 0"><div style="max-width:86%;'
              f'background:{"rgba(29,111,184,.12)" if me else "var(--bg)"};border:1px solid var(--line);border-radius:{"12px 12px 2px 12px" if me else "12px 12px 12px 2px"};'
              f'padding:7px 11px;font-size:15px;line-height:1.45"><span style="display:block;font-size:12.5px;font-weight:700;color:var(--mute)">{"Tôi" if me else "Claude"}</span>{_h.escape(s)}</div></div>')
    return _khung(title, o, note)


SKILL_MD = """---
name: copy-doi-thu
description: Dùng khi tôi gửi web, video quảng cáo, bộ cài hoặc hướng dẫn của một sản phẩm và muốn làm bản tương tự tốt hơn.
---

# Copy đối thủ rồi làm hơn

1. Xem hết thứ tôi gửi. Liệt kê tính năng, luồng dùng, điểm hay, điểm dở.
   Phần nào không xem được thì nói rõ, không đoán.
2. Tự viết bản thô có đủ tính năng chính. Tự chọn thiết kế.
   Không lấy mã nguồn, hình, logo, câu chữ của họ.
3. Tự chạy thử, tìm lỗi, sửa hết lỗi nặng.
4. Chấm thang 10 từng hạng mục. Điểm trừ nào cũng kèm lỗi cụ thể.
   Chưa thử thật thì ghi "chưa kiểm chứng", không cho điểm cao.
5. Sửa 3 điểm yếu nhất rồi chấm lại. Lặp tối đa 3 vòng.
6. So với bản gốc: hơn ở đâu, thua ở đâu.
7. Giao sản phẩm, kèm việc tôi phải tự thử trên máy thật."""

ENTRIES = [
D(kind="map",
 t="Bản đồ: skill hay nhất của Claude là copy đối thủ – đưa web, video quảng cáo, bộ cài vào, làm bản thô rồi ép lên từng tầng",
 c="Skill hay nhất khi dùng Claude là copy đối thủ. Lấy một trang web, một phần mềm, một video hướng dẫn hay quảng cáo, một bộ cài rồi bảo Claude làm tính năng tương tự. Bản đầu cứ để thô. Sau đó ép dần: làm như chuyên gia, sửa lỗi, nâng điểm. Copy ở đây là học tính năng và cách làm rồi tự viết lại, không lấy mã nguồn, hình hay logo của họ.",
 vis=dict(ch=[("1 · Chọn đối thủ", "web, phần mềm, video quảng cáo, bộ cài đang có người dùng"),
              ("2 · Làm bản thô", "để Claude tự sáng tạo, chưa cần đẹp"),
              ("3 · Ép lên chuyên gia", "“tối ưu như một chuyên gia đầu ngành”"),
              ("4 · Bắt sửa lỗi", "tự rà soát lại chính sản phẩm của nó"),
              ("5 · Nâng điểm", "chấm điểm, hỏi thiếu gì, làm tiếp, chấm lại"),
              ("6 · Giao cho đội", "tác nhân viết bài, tác nhân đăng tin, một tổng kiểm tra"),
              ("7 · Đóng gói thành Skill", "lần sau gọi một câu là chạy lại cả quy trình")], ch_t="🧠 Từ copy đối thủ tới Skill riêng"),
 bd=["**Bài 1 – Copy đối thủ:** đưa gì vào, câu đầu tiên, được copy gì và không được copy gì.",
     "**Bài 2 – Ba câu ép lên đẳng cấp:** làm như chuyên gia, sửa lỗi, nâng điểm; kèm chuyện thật từ 6 lên 7 điểm.",
     "**Bài 3 – Đội tác nhân:** chia việc cho người viết, người đăng, tổng kiểm tra; bộ não vẫn là Claude.",
     "**Bài 4 – Đóng gói thành Skill thật:** file mẫu để chép, dùng lại mãi.",
     "**Bài 5 – Cách nghĩ này đúng tới đâu:** Claude tự nhận xét, bốn điều đúng, hai điều cần chỉnh, một điều còn thiếu.",
     "**Bài 6 – So sánh, chấm điểm, vượt đối thủ:** ba câu hỏi theo thứ tự, để Claude tự chỉ ra chỗ thua rồi sửa đúng chỗ đó."],
 noi=["Đối thủ cho mình cái khung đúng: tính năng nào khách đang cần, họ đã thử thay mình.",
      "Bản thô cho mình cái để chê. Chưa có gì trên tay thì không biết góp ý chỗ nào.",
      "Lặp đi lặp lại cùng ba việc (nâng, sửa, chấm) mới ra sản phẩm tốt, không phải một câu lệnh thần kỳ.",
      "Việc nào lặp lại nhiều lần thì đóng thành Skill hoặc giao cho một tác nhân."],
 khung=["1. Ai đang làm tốt thứ mình muốn làm?", "2. Mình có gì của họ để đưa Claude xem: link, video, bộ cài?",
        "3. Bản thô đã chạy được chưa?", "4. Điểm yếu nhất bây giờ là gì?", "5. Việc này có lặp lại không, có nên thành Skill không?"],
 vn=["**Tư duy người bình thường:** không cần biết lập trình. Chỉ cần biết đưa mẫu, biết chê, biết bắt làm lại.",
     "**Đọc cùng:** nhóm ⑩ Bài 12 có bảng hỏi yếu, hỏi mạnh và 6 câu lệnh chi tiết cho từng bước."],
 ad=["Chọn một đối thủ đang có người dùng.", "Đưa link, video, bộ cài cho Claude làm bản thô.", "Lặp ba câu: như chuyên gia, sửa lỗi, nâng điểm.", "Chia việc lặp lại cho đội tác nhân.", "Đóng quy trình thành Skill để dùng lại."],
 vs="Đối thủ đã trả tiền để biết khách cần gì; mình học cái khung đó, còn Claude lo phần làm và lặp lại cho tới khi tốt.",
 sl="ngồi nghĩ ý tưởng từ con số không; đòi 10 điểm ngay câu đầu; chép luôn mã, hình, logo của người ta.",
 ng=NG_SKILL),

D(kind="tool",
 t="Bài 1 – Copy đối thủ: đưa web, video, bộ cài và hướng dẫn cho Claude làm tính năng tương tự",
 c="Tả bằng lời thì Claude phải đoán. Đưa thẳng sản phẩm của đối thủ thì nó thấy ngay cần làm gì. Càng nhiều loại tài liệu càng tốt: trang web cho biết họ hứa gì, video cho biết dùng ra sao, bộ cài và hướng dẫn cho biết có những tính năng nào.",
 raw=[_bang("📦 Đưa gì cho Claude, nó lấy được gì", ["Đưa vào", "Claude học được", "Lưu ý"], [
        ["Link trang web", "Tính năng, giá, cách chào hàng", "Trang cần đăng nhập thì chụp màn hình gửi vào"],
        ["Video hướng dẫn, quảng cáo", "Luồng thao tác, nhịp dựng, bố cục", "Có file thì gửi file; không thì gửi ảnh chụp và lời thoại"],
        ["Bộ cài, file phần mềm", "Tên tính năng, thông tin công khai trong file", "File lạ đừng tự mở trên máy có tài khoản, dữ liệu quan trọng"],
        ["Bài hướng dẫn, lời khách khen chê", "Tính năng nào đáng làm trước", "Chỗ khách chê là chỗ mình vượt lên"]]),
      _chat("💬 Câu thật đã dùng", [
        ("toi", "[link trang sản phẩm + bộ cài] xem cái này làm sản phẩm tương tự và tối ưu hơn"),
        ("toi", "lấy tất cả bộ lọc hay tính năng của họ rồi tối ưu, làm như 1 chuyên gia đẳng cấp nhất đi"),
        ("ai", "Mình sẽ bám theo các tính năng họ công bố công khai và tự viết lại, không đụng vào mã trong file của họ.")],
        "Trích từ lần làm app lọc cổ phiếu 12/2026.")],
 vis=dict(wl=(["Tính năng, luồng dùng, cách sắp xếp", "Ý tưởng, nhịp video, kiểu mở đầu", "Chỗ khách của họ khen và chê", "Tự viết lại từ đầu, đặt tên mới"],
              ["Mã nguồn, file bẻ khoá", "Logo, tên, hình, nhạc, câu chữ", "Dữ liệu lấy sau lớp đăng nhập", "Làm giống tới mức khách nhầm hai bên"]), wl_t="⚖️ Nên copy – Không copy"),
 co="Sản phẩm đang sống được ngoài thị trường nghĩa là tính năng của nó đã có người cần. Học cái khung đó, mình bỏ qua được đoạn mò mẫm tốn thời gian nhất.",
 pha=["Tìm 1 đối thủ chính, thêm 1–2 đối thủ phụ để so.", "Gom link, video, ảnh chụp, bộ cài vào một cuộc trò chuyện.", "Bảo Claude liệt kê tính năng của họ trước khi làm.", "Chọn tính năng cần cho khách của mình, bỏ bớt phần thừa.", "Cho làm bản thô, chạy được là đạt."],
 mau=[("Câu đầu tiên", "[link, video, bộ cài] Xem kỹ cái này, liệt kê mọi tính năng họ có, rồi làm cho tôi một sản phẩm tương tự và tối ưu hơn. Tự viết lại hết, không dùng mã, hình, logo hay câu chữ của họ."),
      ("Lấy đủ tính năng", "So bản của mình với bản của họ: còn thiếu tính năng nào? Xếp theo mức khách cần rồi làm tiếp từ trên xuống."),
      ("Với video", "Xem video này, chỉ ra vì sao nó giữ người xem: câu mở đầu, nhịp cắt, chữ, nhạc. Rồi làm một video khác theo cách đó cho [sản phẩm của tôi].")],
 bay=["Copy nguyên giao diện và tên gọi: dễ bị khiếu nại, khách cũng thấy là hàng nhái.", "Lấy hết tính năng của họ dù khách mình không cần.", "Tin lời quảng cáo của đối thủ là thật mà không kiểm tra."],
 pb=["Ý tưởng, tính năng thường ai cũng làm được; mã nguồn, hình, chữ thì có bản quyền, tên và logo có thể đã đăng ký nhãn hiệu. Định bán lớn thì hỏi luật sư."],
 ad=["Gom link, video, bộ cài của đối thủ.", "Bảo Claude liệt kê tính năng của họ.", "Chọn phần khách mình cần.", "Tự viết lại, đặt tên và hình riêng.", "Có bản thô chạy được rồi mới nâng."],
 vs="Mẫu thật nói rõ hơn mọi lời tả, nên bản thô đầu tiên đã đi đúng hướng.",
 sl="chỉ tả bằng lời mà không đưa mẫu; bê nguyên mã, hình, tên của đối thủ.",
 ng=NG),

D(kind="tool",
 t="Bài 2 – Ba câu ép Claude lên đẳng cấp: “làm như chuyên gia”, “tự sửa lỗi”, “nâng điểm” – chuyện thật từ 6 lên 7 điểm",
 c="Bảo Claude làm ngay sản phẩm 8 hay 10 điểm thì khó. Cách của người bình thường: cứ để nó tự sáng tạo trước, rồi bắt nó tự rà soát lại chính sản phẩm của nó. Chỉ ba câu lặp đi lặp lại: làm như chuyên gia, sửa lỗi, nâng điểm. Có một điều phải nhớ: điểm nó tự chấm chỉ là la bàn, chạy thật mới biết.",
 raw=[_chat("💬 Các câu thật đã gõ", [
        ("toi", "có những cái này mày tối ưu như 1 chuyên gia đầu ngành đi"),
        ("toi", "chấm điểm"),
        ("ai", "Hiện tại: 6/10. Thiết kế và tính năng tốt, nhưng chưa chạy với dữ liệu thật lần nào nên chưa thể cho cao hơn."),
        ("toi", "tối ưu lên ở đẳng cấp chuyên gia đầu ngành"),
        ("ai", "Muốn lên đẳng cấp thật thì phải sửa điểm yếu nhất là độ tin cậy 3/10, không phải thêm nút bấm."),
        ("toi", "vẫn thấp quá, làm đẹp và tối ưu hơn so bản so sánh kia, làm như 1 chuyên gia hàng đầu"),
        ("toi", "làm tối ưu tất cả để lên 9/10"),
        ("ai", "Muốn lên 9 điểm thì phải chạy thử trên Windows thật.")],
        "App xem biểu đồ, lọc cổ phiếu, 12/2026. Đã rút gọn, sửa chính tả."),
      _bang("📈 Điểm qua từng vòng (Claude tự chấm)", ["Vòng", "Điểm", "Chuyện gì đã xảy ra"], [
        ["Bản 3.0", "6/10", "Nhìn đẹp, nhiều tính năng, nhưng độ tin cậy chỉ 3/10"],
        ["Bản 3.1", "6,5/10", "Đối chiếu dữ liệu thật, lòi ra lỗi thiếu số liệu khối ngoại của khoảng 800 mã. Sửa xong, độ tin cậy lên 5"],
        ["Bản 3.3", "khoảng 7/10", "Nhanh hơn, dễ đọc hơn, thêm xếp hạng bộ lọc. Chưa lên nữa vì chưa ai chạy trên máy Windows thật"]],
        "Bộ lọc từng được chấm 8 điểm trong lúc đang có lỗi mà chưa ai biết. Đó là lý do không tin điểm tự chấm.")],
 vis=dict(ch=[("Để nó sáng tạo", "không bó tay ngay từ đầu"), ("“Làm như chuyên gia”", "nâng chuẩn, nâng hình thức"), ("“Tự rà soát, sửa lỗi”", "tìm lỗi trong chính đồ nó làm"),
              ("“Chấm điểm”", "lộ ra điểm yếu nhất"), ("“Làm sao lên 9?”", "nó tự nói còn thiếu gì"), ("Mình chạy thử", "mang lỗi thật quay lại vòng sau")], ch_t="🔁 Vòng lặp, chạy tới khi hết lỗi nặng"),
 co="Lúc làm, Claude lo cho xong. Lúc bị bắt chấm, nó nhìn lại bằng con mắt người soi lỗi nên thấy thứ đã bỏ qua. Câu “làm sao lên 9 điểm” buộc nó nói ra việc cần làm tiếp, mình không cần biết kỹ thuật vẫn dẫn được.",
 pha=["Để Claude tự làm bản đầu, đừng góp ý vụn vặt.", "Gõ câu ép chuyên gia, xem kết quả.", "Gõ câu chấm điểm, đọc hạng mục thấp nhất.", "Bảo sửa hạng mục đó trước, không thêm tính năng.", "Tự mở lên dùng, chụp lỗi gửi lại.", "Chấm lại, lặp 2–4 vòng."],
 mau=[("Ép chuyên gia", "Tối ưu cái này như một chuyên gia đầu ngành. Chuyên gia sẽ chê 3 điểm nào nặng nhất? Sửa luôn 3 điểm đó."),
      ("Bắt sửa lỗi", "Tự rà soát lại chính sản phẩm em vừa làm. Chạy thử từng chức năng, liệt kê lỗi tìm được, sửa hết, rồi chạy lại để chắc đã hết."),
      ("Chấm điểm", "Chấm thang 10 từng hạng mục. Mỗi điểm trừ kèm lỗi cụ thể. Phần nào chưa thử thật thì nói rõ, đừng cho cao."),
      ("Nâng điểm", "Muốn lên 9/10 thì còn thiếu gì? Việc nào em làm được thì làm luôn, việc nào cần tôi thử trên máy thật thì ghi từng bước.")],
 bay=["Ép lên 9 điểm bằng lời: nó có thể chỉ sửa con số, sản phẩm không đổi.", "Vòng nào cũng thêm tính năng, không vòng nào sửa lỗi.", "Khen đẹp rồi đem dùng, chưa thử với dữ liệu thật."],
 pb=["Sản phẩm dính tới tiền, sức khoẻ, dữ liệu khách thì điểm bao nhiêu cũng phải có người thật kiểm lại."],
 ad=["Để Claude tự sáng tạo bản đầu.", "Ép: làm như chuyên gia đầu ngành.", "Bắt tự rà soát, sửa lỗi của chính nó.", "Chấm điểm, sửa hạng mục thấp nhất.", "Tự chạy thử thật rồi mới tin điểm."],
 vs="Tách lúc làm và lúc soi lỗi, rồi lặp lại nhiều vòng, thì sản phẩm tốt dần dù mình không biết kỹ thuật.",
 sl="đòi 10 điểm ngay câu đầu; tin điểm tự chấm; thêm tính năng thay vì sửa chỗ yếu nhất.",
 ng=NG),

D(kind="tool",
 t="Bài 3 – Đội tác nhân (AI agent): người viết bài, người đăng tin, một tổng kiểm tra – bộ não vẫn là Claude",
 c="Tác nhân AI nghe to tát nhưng bản chất là giao việc. Mỗi tác nhân giữ một việc lặp đi lặp lại: một người viết bài, một người đăng tin, một người tổng kiểm tra. Bộ não của cả đội vẫn là Claude, chỉ khác tờ giao việc. Cách làm giống hệt ba câu ở Bài 2, nhưng chạy thành dây chuyền.",
 raw=[_bang("👥 Tờ giao việc cho từng người", ["Vai", "Nhận vào", "Trả ra", "Không được làm"], [
        ["Người tìm mẫu", "Tên ngành, link đối thủ", "5 mẫu hay, vì sao hay", "Chép nguyên bài"],
        ["Người viết", "Mẫu, thông tin sản phẩm thật", "Bài nháp, 3 tiêu đề", "Tự bịa giá, khuyến mãi"],
        ["Tổng kiểm tra", "Bài nháp, bảng tiêu chí", "Đạt, hoặc trả lại kèm lỗi", "Tự sửa rồi tự cho đạt"],
        ["Người đăng", "Bài đã đạt và mình đã duyệt", "Bài lên kênh, báo cáo", "Đăng bài chưa duyệt"]])],
 vis=dict(ch=[("Mình", "đưa mục tiêu và mẫu"), ("Người viết", "ra bản nháp"), ("Tổng kiểm tra", "chưa đạt thì trả lại người viết"), ("Mình duyệt", "nhìn lần cuối, bấm đồng ý"), ("Người đăng", "đưa lên kênh, báo kết quả")], ch_t="🏭 Dây chuyền một bài đăng"),
 co="Một người ôm hết thì dễ quên và dễ tự khen. Tách người viết với người kiểm tra thì lỗi bị bắt trước khi lên kênh. Mỗi vai chỉ một việc nên tờ giao việc ngắn, dễ sửa.",
 pha=["Viết ra việc mình đang làm lặp lại mỗi ngày.", "Tự làm tay cùng Claude cho ra kết quả tốt đã.", "Tách thành 2–3 vai, viết tờ giao việc cho từng vai.", "Chạy thử vài ngày, bài nào cũng tự duyệt.", "Ổn rồi mới cho chạy theo lịch."],
 mau=[("Người viết", "Em là người viết bài cho [kênh]. Dựa trên thông tin sản phẩm này và 3 bài mẫu, viết 1 bài và 3 tiêu đề. Thiếu giá hay chính sách thì hỏi, không tự nghĩ ra."),
      ("Tổng kiểm tra", "Em là tổng kiểm tra, không phải người viết. Soi bài này theo: đúng sự thật, đúng giọng, có lý do để khách nhắn, không hứa quá. Chưa đạt thì trả lại kèm lỗi cụ thể."),
      ("Gộp cả đội", "Làm lần lượt ba vai: viết, kiểm tra, sửa theo lỗi. Lặp tới khi tổng kiểm tra cho đạt, tối đa 3 vòng, rồi đưa tôi duyệt. Đừng tự đăng.")],
 vn=["**Bắt đầu nhỏ:** hai vai viết và kiểm tra trong một cuộc trò chuyện là đủ dùng. Chưa cần phần mềm nối tự động.",
     "**Kết nối kênh:** muốn đăng tự động phải nối tài khoản Facebook, Zalo, web. Chỉ nối khi dây chuyền đã chạy ổn."],
 bay=["Dựng 10 tác nhân khi một tác nhân còn chưa làm tốt.", "Cho tự đăng, tự trả lời khách từ ngày đầu.", "Tổng kiểm tra không có tiêu chí nên bài nào cũng đạt."],
 pb=["Mọi vai cùng một bộ não thì có thể cùng sai một chỗ. Giá, số liệu, lời hứa với khách vẫn phải có người xem."],
 ad=["Chọn một việc lặp lại mỗi ngày.", "Làm tay cho tốt rồi mới chia vai.", "Tách người viết và người kiểm tra.", "Mình duyệt trước khi đăng.", "Chạy ổn mới tự động hoá."],
 vs="Tác nhân chỉ là tờ giao việc rõ ràng được lặp lại; tách người làm với người soi thì chất lượng đều hơn.",
 sl="làm quá nhiều tác nhân; bỏ khâu duyệt; để người viết tự chấm bài mình.",
 ng=NG),

D(kind="tool",
 t="Bài 4 – Đóng gói thành Skill thật trong Claude: file SKILL.md mẫu “copy đối thủ”, chép về dùng lại mãi",
 c="Skill trong Claude là một thư mục có file SKILL.md ghi cách làm một việc. Gặp đúng việc đó, Claude tự mở ra làm theo, mình khỏi gõ lại từ đầu. Ba câu ép ở Bài 2 và quy trình copy đối thủ ở Bài 1 gói lại được thành một Skill.",
 raw=[_khung("📄 SKILL.md mẫu – chép nguyên", '<pre style="margin:0;white-space:pre-wrap;overflow-wrap:anywhere;font-size:13.5px;line-height:1.5;background:var(--bg);border-radius:8px;padding:10px 11px;font-family:ui-monospace,Menlo,Consolas,monospace">' + _h.escape(SKILL_MD) + "</pre>",
        "Hai dòng name và description bắt buộc phải có. Claude nhìn description để biết khi nào dùng, nên viết rõ tình huống."),
      _bang("🧩 Phân biệt cho khỏi nhầm", ["Tên gọi", "Là gì", "Dùng khi"], [
        ["Câu lệnh", "Một lần gõ", "Việc làm một lần"],
        ["Skill", "Cách làm đã ghi sẵn", "Việc lặp lại, muốn lần nào cũng như nhau"],
        ["Tác nhân", "Người nhận việc, có thể dùng nhiều Skill", "Cả dây chuyền nhiều bước"]])],
 vis=dict(ch=[("Làm tay", "chạy quy trình 2–3 lần cho ra kết quả ưng"), ("Nhờ Claude viết", "“biến cách vừa làm thành Skill”"), ("Thêm vào Claude", "lưu Skill, bật lên"), ("Thử", "mở cuộc trò chuyện mới, đưa một đối thủ khác"), ("Sửa dần", "chỗ nào nó làm sai thì ghi thêm vào Skill")], ch_t="🛠️ 5 bước có Skill riêng"),
 co="Câu lệnh hay mà không lưu thì lần sau lại gõ thiếu. Ghi thành Skill thì mỗi lần sửa được giữ lại, càng dùng càng đúng ý.",
 pha=["Chọn quy trình đã chạy tốt, đừng viết Skill từ tưởng tượng.", "Nhờ Claude viết, hoặc chép mẫu ở trên.", "Tự thêm bằng file nén: tên thư mục trùng với name, bên trong có SKILL.md, nén cả thư mục thành ZIP.", "Bật phần chạy mã và tạo file trong Claude, vì Skill cần phần này.", "Thử với một đối thủ mới, sửa lại chỗ chưa ưng."],
 mau=[("Tạo Skill", "Biến quy trình mình vừa làm trong cuộc trò chuyện này thành một Skill tên copy-doi-thu, để lần sau tôi chỉ cần đưa link là em làm đủ các bước."),
      ("Sửa Skill", "Lần này em quên bước chạy thử. Thêm bước đó vào Skill, viết rõ là bắt buộc."),
      ("Dùng Skill", "Dùng skill copy-doi-thu với trang này: [link]. Khách của tôi là [ai].")],
 vn=["**Mỗi việc một Skill:** viết bài đăng, làm video, kiểm tra trước khi đăng nên là ba Skill riêng, đừng nhồi vào một."],
 bay=["Viết description chung chung nên Claude không biết lúc nào phải dùng.", "Ghi mật khẩu, khoá API vào Skill.", "Tải Skill lạ trên mạng về dùng mà không đọc bên trong."],
 pb=["Skill giữ được cách làm, không thay được mắt nhìn của mình. Kết quả vẫn phải xem lại.", "Màn hình và gói dùng của Claude có thể đổi; tìm “custom skills” ở trang trợ giúp để xem cách mới nhất."],
 ad=["Làm tay cho tốt 2–3 lần.", "Nhờ Claude viết thành Skill, hoặc chép mẫu.", "Viết rõ khi nào dùng ở dòng description.", "Thử với một đối thủ mới.", "Sai đâu ghi thêm vào Skill đó."],
 vs="Quy trình tốt được ghi lại thì lần sau chạy như lần trước, và mỗi lần sửa đều được giữ.",
 sl="viết Skill khi chưa làm tốt bằng tay; mô tả mơ hồ; để lộ mật khẩu trong Skill.",
 ng=NG_SKILL),

D(kind="tool",
 t="Bài 5 – Hỏi thẳng Claude: cách nghĩ này đúng tới đâu? Bốn điều đúng, hai điều cần chỉnh, một điều còn thiếu",
 c="Viết xong bốn bài trên, tôi hỏi thẳng Claude: tư duy này có đúng về mày không? Nó trả lời đúng phần lớn. Đưa mẫu, làm thô rồi soi lại, lặp nhiều vòng đều hợp với cách nó làm việc. Nhưng câu “làm như chuyên gia” không làm nó giỏi lên, và điểm nó tự chấm không phải bằng chứng. Cái còn thiếu là người thật dùng thử.",
 raw=[_bang("🔎 Claude nhận xét từng ý", ["Ý của mình", "Đúng tới đâu", "Vì sao"], [
        ["Đưa mẫu thay vì tả", "✅ Đúng", "Có web, video, bộ cài thì nó bớt phải đoán, bản đầu sát ý hơn"],
        ["Làm thô rồi bắt tự soi", "✅ Đúng", "Lúc làm hay bỏ sót, lúc bị bắt kiểm tra mới lòi ra lỗi"],
        ["Lặp nhiều vòng", "✅ Đúng", "Chất lượng đến từ các vòng sửa, không từ một câu lệnh hay"],
        ["Tác nhân là giao việc, bộ não vẫn là Claude", "✅ Đúng", "Khác nhau ở tờ giao việc, không khác ở bộ não"],
        ["“Làm như chuyên gia”", "⚠️ Cần chỉnh", "Chỉ nhắc nâng tiêu chuẩn. Nói rõ chỗ dở mạnh hơn nhiều"],
        ["“Nâng lên 9/10”", "⚠️ Cần chỉnh", "Nó có thể cho điểm cao hơn mà sản phẩm chẳng khác mấy"]],
        "Đây là lời Claude tự nhận xét, nên cũng chỉ để tham khảo; cứ thử rồi tự so."),
      _bang("💬 Đổi câu ép chung chung thành câu chỉ đúng chỗ", ["Thay vì", "Hãy gõ"], [
        ["Tối ưu nữa đi", "Bấm lọc phải chờ lâu, làm nhanh lên"],
        ["Làm đẹp hơn đi", "Chữ nhỏ khó đọc trên điện thoại, nút Lưu bị che"],
        ["Làm như chuyên gia", "Người mới mở lên không biết bấm gì đầu tiên, sửa chỗ đó"],
        ["Nâng lên 9 điểm", "Còn thiếu bằng chứng gì để được 9? Chỉ tôi cách thử"]])],
 vis=dict(ch=[("Claude làm", "ra một bản chạy được"), ("Mình mở lên dùng 5 phút", "làm đúng việc khách sẽ làm"), ("Chụp chỗ vướng", "lỗi, chậm, khó hiểu, khó đọc"),
              ("Gửi ảnh, nói rõ chỗ dở", "mỗi ảnh một lỗi"), ("Claude sửa, chạy lại", "rồi mới chấm điểm")], ch_t="🧪 Vòng lặp có người thật ở giữa"),
 co="Claude giỏi làm và giỏi sửa khi biết sai ở đâu. Nó không ngồi trước máy của khách, nên không thấy app mở chậm hay nút bị che. Mình bù đúng chỗ đó thì mỗi vòng đều tiến lên thật.",
 pha=["Sau mỗi vòng, tự mở sản phẩm dùng 5 phút trước khi gõ câu tiếp theo.", "Ghi lại chỗ mình phải dừng lại suy nghĩ.", "Chụp màn hình, gửi kèm một câu nói rõ chỗ dở.", "Đọc bảng điểm thì nhìn lý do trừ điểm, đừng nhìn con số.", "Nhờ thêm một người chưa biết sản phẩm dùng thử."],
 mau=[("Gửi lỗi thật", "[ảnh] Tôi vừa dùng thử. Ở màn hình này tôi không biết bấm gì tiếp. Sửa chỗ này trước, chưa thêm gì mới."),
      ("Hỏi bằng chứng", "Điểm này dựa vào đâu? Phần nào em đã chạy thử, phần nào em mới đoán? Tách riêng hai nhóm."),
      ("Nhờ lên bài thử", "Viết cho tôi 5 việc cần tự thử trên máy thật trong 5 phút, mỗi việc ghi rõ thấy gì là đạt."),
      ("Bắt nói thật", "Cách tôi đang dùng em có chỗ nào sai hoặc phí công không? Nói thẳng, đừng khen.")],
 vd_t="📖 Chuyện thật: vì sao điểm dừng ở 7",
 vd="App lọc cổ phiếu được ép nhiều vòng “như chuyên gia hàng đầu”, từ 6 lên khoảng 7 rồi dừng. Không phải vì thiếu tính năng, mà vì chưa ai chạy nó trên máy Windows thật. Gõ thêm câu lệnh cũng không thay được bước đó.",
 bay=["Gõ mười câu “tối ưu nữa” mà chưa mở sản phẩm lên lần nào.", "Thấy điểm tăng là mừng, không hỏi đã đổi gì.", "Hỏi Claude có đúng không theo kiểu chờ được khen."],
 pb=["Claude nhận xét về chính nó cũng có thể sai. Cách chắc nhất là làm một sản phẩm hai kiểu rồi tự so kết quả."],
 ad=["Giữ: đưa mẫu, làm thô, soi lại, lặp nhiều vòng.", "Đổi câu ép chung thành câu chỉ rõ chỗ dở.", "Hỏi bằng chứng đằng sau mỗi con điểm.", "Tự dùng 5 phút sau mỗi vòng, gửi ảnh lỗi.", "Nhờ người thật dùng thử trước khi bán."],
 vs="Claude lo phần làm và sửa, còn người thật cho biết sai ở đâu; thiếu một trong hai thì sản phẩm chỉ đẹp trên giấy.",
 sl="tin câu “làm như chuyên gia” là đủ; coi điểm tự chấm là kết quả; không tự dùng thử.",
 ng=NG),

D(kind="tool",
 t="Bài 6 – So sánh, chấm điểm rồi bảo Claude sửa chỗ thua: ba câu hỏi để tối ưu cho tới khi vượt đối thủ",
 c="Có bản đầu rồi thì đừng gõ “tối ưu đi” ngay. Hỏi theo thứ tự: so sánh hai cái, chấm điểm, rồi sửa mấy chỗ đang kém hơn. So sánh cho biết thua ở đâu, chấm điểm cho biết chỗ nào nặng nhất, câu cuối biến bảng đó thành việc phải làm. Mình không cần biết kỹ thuật vẫn ra được đề bài rõ ràng.",
 raw=[_chat("💬 Các câu thật đã gõ", [
        ("toi", "so sánh 2 cái"),
        ("ai", "Đối thủ hơn: sổ lệnh trong phiên, nhiều mã hơn, chạy được trên Mac và Linux. Tốc độ quét: ngang nhau. Cột của đối thủ lấy theo trang giới thiệu của họ, mình chưa dùng thử."),
        ("toi", "sửa mấy lỗi đang kém hơn đi để vượt"),
        ("ai", "Được. Bốn chỗ đang thua là: sổ lệnh trong phiên, số mã, Mac/Linux, và chưa chạy thật. Quan trọng nhất là sổ lệnh mà không cần key.")],
        "App lọc cổ phiếu, 24/12/2026. Lời Claude đã rút gọn. Chỉ một câu ngắn mà nó tự lập được danh sách việc, vì bảng so sánh nằm ngay phía trên."),
      _bang("🧩 Mỗi câu hỏi lấy về được gì", ["Thứ tự", "Câu gõ", "Nhận về", "Bỏ qua thì sao"], [
        ["1 · So sánh", "So sánh 2 cái", "Hơn, ngang, thua ở từng mục", "Tối ưu lung tung, sửa chỗ vốn đã hơn"],
        ["2 · Chấm điểm", "Chấm điểm từng mục", "Chỗ yếu nặng nhất, lý do bị trừ", "Biết thua nhưng không biết sửa gì trước"],
        ["3 · Sửa chỗ thua", "Sửa mấy chỗ đang kém hơn để vượt", "Danh sách việc và bản mới", "Chỉ có bảng đẹp, sản phẩm không đổi"],
        ["4 · So lại", "So lại đúng bảng cũ", "Mục nào đã lật từ thua sang hơn", "Không biết vòng vừa rồi có ích không"]]),
      _bang("🧭 Mỗi chỗ thua, chọn một trong bốn cách", ["Loại", "Dấu hiệu", "Bảo Claude"], [
        ["Sửa ngay", "Khách dùng hằng ngày, Claude tự làm được", "Làm luôn, chạy thử rồi báo"],
        ["Cần mình", "Thiếu key, tài khoản, máy thật", "Ghi từng bước tôi phải làm"],
        ["Bỏ qua", "Khách của mình không cần, ví dụ bản Mac khi khách toàn dùng Windows", "Ghi lại lý do, không làm"],
        ["Đi đường khác", "Họ quá mạnh, đuổi tốn sức", "Tìm thứ họ chưa có mà khách cần"]],
        "Vượt đối thủ không phải là thắng mọi dòng. Thắng ở những dòng khách của mình quan tâm là đủ.")],
 vis=dict(ch=[("So sánh", "cùng một bảng, cùng tiêu chí"), ("Chấm điểm", "chỗ thua nào nặng nhất"), ("Phân loại", "sửa ngay, cần mình, bỏ qua, đi đường khác"),
              ("Sửa", "mỗi vòng tối đa 3 chỗ"), ("Chạy thử thật", "chưa thử thì chưa tính là hơn"), ("So lại bảng cũ", "còn thua chỗ quan trọng thì lặp tiếp")], ch_t="🔁 Vòng so sánh – chấm điểm – sửa"),
 co="Câu “tối ưu đi” không có đích nên Claude hay thêm thứ dễ làm. Đặt đối thủ bên cạnh thì có thước đo: thua dòng nào, sửa dòng đó. Nó cũng khó tự khen hơn, vì mỗi mục phải nói rõ hơn hay thua cái gì.",
 pha=["Đưa sản phẩm đối thủ và bản của mình vào cùng một cuộc trò chuyện.", "Gõ câu so sánh, bắt ghi rõ nguồn của từng cột.", "Gõ câu chấm điểm, xem mục thấp nhất và lý do.", "Gạch bỏ những dòng khách không cần.", "Bảo sửa tối đa 3 chỗ thua nặng nhất.", "Tự mở lên thử, rồi bảo so lại đúng bảng cũ."],
 mau=[("Câu 1 – So sánh", "So sánh sản phẩm của mình với đối thủ tôi đã gửi. Lập bảng: tiêu chí, của mình, của họ, ai hơn, vì sao. Ghi rõ mục nào em đã thử, mục nào chỉ theo lời quảng cáo. Chỗ nào mình thua thì nói thẳng."),
      ("Câu 2 – Chấm điểm", "Chấm thang 10 từng tiêu chí trong bảng cho cả hai bên. Mỗi điểm trừ kèm lý do. Mục chưa thử thật thì ghi “chưa chấm”. Xếp các chỗ mình thua theo mức ảnh hưởng tới khách."),
      ("Câu 3 – Sửa để vượt", "Sửa 3 chỗ đang kém nhất để vượt họ. Chỗ nào em làm được thì làm luôn và chạy thử. Chỗ nào cần key, tài khoản hay máy thật thì ghi từng bước cho tôi. Giữ nguyên những phần đang hơn."),
      ("Câu 4 – So lại", "So lại đúng bảng lúc trước, cùng tiêu chí. Mục nào đã đổi từ thua sang hơn, bằng chứng là gì? Mục nào vẫn thua?"),
      ("Gộp một câu", "So sánh với đối thủ, chấm điểm từng mục, chọn 3 chỗ thua nặng nhất, sửa, chạy thử, rồi so lại đúng bảng cũ. Lặp tối đa 3 vòng. Cuối cùng nói rõ còn thua ở đâu và tôi phải tự thử gì.")],
 vd_t="📖 Chuyện thật: cùng một app, điểm lên nhờ đâu",
 vd="App lọc cổ phiếu đứng ở khoảng 7 điểm dù đã thêm nhiều tính năng. Khi được chạy trên Windows với dữ liệu thật mới lộ ra bản trước không tải được giá. Sửa xong, giá và khối lượng khớp 881/881 mã có giao dịch, Claude chấm khoảng 8,5. Hai phần chưa thử thật thì nó để “chưa chấm”.",
 bay=["Tin cột của đối thủ là thật: đó thường là lời quảng cáo.", "So tốc độ khi hai bên đo ở hai điều kiện khác nhau.", "Mỗi vòng đổi một bộ tiêu chí, nên vòng nào cũng thấy tiến bộ.", "Đuổi theo mọi tính năng của họ, sản phẩm thành nặng và rối.", "Mải sửa chỗ thua mà làm hỏng chỗ đang hơn."],
 pb=["Học tính năng thì được, không lấy mã nguồn, hình, logo của họ và không bẻ khoá bộ cài.", "Muốn quảng cáo “hơn đối thủ” thì phải tự thử cả hai và có bằng chứng. Bảng Claude lập chỉ để mình dùng nội bộ."],
 ad=["So sánh trước, tối ưu sau.", "Chấm điểm để chọn chỗ thua nặng nhất.", "Mỗi vòng sửa tối đa 3 chỗ, giữ phần đang hơn.", "Chạy thử thật rồi mới tính là hơn.", "So lại đúng bảng cũ, còn thua chỗ quan trọng thì lặp."],
 vs="Đối thủ là thước đo có sẵn: đặt cạnh nhau là thấy thua ở đâu, và mỗi chỗ thua là một việc rõ ràng để giao cho Claude.",
 sl="gõ “tối ưu đi” khi chưa so sánh; tin lời quảng cáo của đối thủ; cố thắng mọi dòng thay vì thắng dòng khách cần.",
 ng=NG),
]
