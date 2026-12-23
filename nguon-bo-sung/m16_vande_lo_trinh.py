# -*- coding: utf-8 -*-
# Bài ĐẦU TIÊN của sổ tay: lộ trình đọc theo nhu cầu – mỗi nhu cầu dẫn tới 2–4 bài 'bản đồ' (bấm để mở, nhờ data-ttl).
import html

e = lambda s: html.escape(str(s), quote=True)

NHU_CAU = [
 ("🧭", "Gặp chuyện khó, không biết bắt đầu từ đâu", [("Công thức 4 bước xử lý mọi vấn đề", "Cách dùng mục này · Công thức 4 bước"), ("Bản đồ cuộc đời 3 giai đoạn", "Bản đồ cuộc đời · Toàn cảnh"), ("Sáu trụ cột cuộc đời", "Sáu trụ cột cuộc đời · Bánh xe")]),
 ("⚖️", "Giảm cân, khoẻ lưng, khoẻ chân", [("Công thức giảm cân: calo + đạm + 10.000 bước", "Giảm cân · Công thức giảm cân"), ("Lưng khoẻ nhờ cơ core", "Lưng khoẻ · "), ("Bài tập chân trên giường", "Bài tập chân · "), ("Ăn để sống lâu tuổi trung niên", "Nguyên tắc · Ăn để sống lâu")]),
 ("🗣️", "Nói hay, giọng khoẻ, tự tin trước đám đông", [("Giọng nói & thở bụng – bản chất", "Giọng nói & thở bụng – bản chất · Bản đồ"), ("Lộ trình 21 ngày luyện giọng", "Giọng nói & thở bụng – bản chất · Bài 10")]),
 ("💰", "Kiếm tiền, tiết kiệm, đầu tư", [("Tư duy kiếm tiền: 7 cách", "Tư duy kiếm tiền · Kiếm tiền là"), ("Trả cho mình trước", "Nền tảng · Trả cho mình trước"), ("Bảo hiểm & nghỉ hưu", "Bảo hiểm · "), ("Tư duy Lý Gia Thành", "Lý Gia Thành · Ông là ai")]),
 ("🤝", "Bán hàng, tìm khách, chốt đơn", [("Bán hàng giá trị cao trong 1 trang", "Bắt đầu từ đây · Bán hàng giá trị cao"), ("Khách mua lời giải, không mua sản phẩm", "Hiểu khách · Khách không mua")]),
 ("🎥", "Làm video, thương hiệu cá nhân, livestream", [("Thương hiệu cá nhân trong 1 trang", "Bắt đầu từ đây · Thương hiệu cá nhân"), ("Chọn chủ đề & kịch bản 4 bước", "Chủ đề & bản chất · Bản đồ"), ("Video gây chú ý & thảo luận", "Ghi chép thực chiến · Kiểm nghiệm"), ("Livestream nói gì để chốt", "Livestream nói gì để chốt · ")]),
 ("🌍", "Hiểu vĩ mô, vàng – đô la – dầu, chu kỳ", [("Bức tranh vĩ mô trong 1 trang", "Bắt đầu từ đây · Bức tranh vĩ mô"), ("Liên thị trường vàng – đô la – dầu", "Liên thị trường vàng – đô la – dầu · Bản đồ")]),
 ("📜", "Pháp luật: nhà đất, thừa kế, thuế, lao động", [("Bản đồ pháp lý một đời người", "Bắt đầu từ đây · Bản đồ pháp lý"), ("Thuế thu nhập cá nhân từ 2026", "Lương · Lương bao nhiêu")]),
 ("👨‍👩‍👧", "Vợ chồng, con cái, gia đình", [("Nhân + duyên = quả", "Nguyên lý · Nhân + duyên"), ("Con tuổi teen", "Con tuổi teen · "), ("Hẹn hò & chọn người", "Hẹn hò & chọn người · "), ("Kỹ năng chăn gối – bản chất", "Kỹ năng chăn gối – bản chất & luyện tập · Bản đồ")]),
 ("🧠", "Hiểu người, giữ cảm xúc, tránh bị thao túng", [("Ai cũng hành động vì lợi ích", "Trục chính: lợi ích · "), ("Cơn giận bốc lên", "Cảm xúc của mình · "), ("Hiểu người ái kỷ", "Hiểu đúng · Người ái kỷ"), ("Mọi chiêu lừa đánh vào cảm xúc", "Hiểu đúng · Mọi chiêu lừa")]),
 ("🛑", "Cờ bạc, forex, nghiện – thoát ra", [("Dopamine là chất THÈM", "Bản chất · Dopamine")]),
 ("📚", "Học nhanh, dạy con học, dùng AI", [("Học để hiểu bản chất", "Học để hiểu bản chất · Học không phải"), ("Học có bằng chứng", "Cách học có bằng chứng · "), ("Bản đồ dùng AI", "① Hiểu AI · Bản đồ"), ("AI làm SEO web", "⑧ AI làm SEO web · Bản đồ"), ("AI làm sổ tay, giáo án", "⑨ AI làm sổ tay, sách, giáo án · Bản đồ"), ("Làm video TikTok bằng Claude", "⑪ Làm video TikTok bằng Claude · Bản đồ"), ("Skill của Claude", "⑫ Skill của Claude · Bản đồ")]),
 ("🏠", "Nhà cửa, nấu ăn, xe cộ, điện thoại", [("Nhà gọn không mất cuối tuần", "Dọn dẹp · "), ("Bốn trụ cột của món ngon", "Bí quyết đầu bếp · Bốn trụ cột"), ("Tai nạn ô tô đến từ 3 nguyên nhân", "Hiểu gốc · Tai nạn"), ("Bảo vệ điện thoại – tài khoản", "Hiểu gốc · Điện thoại")]),
]


def bang():
    rows = []
    for ic, nc, links in NHU_CAU:
        a = "".join(f'<a href="#" data-ttl="{e(p)}" style="display:inline-block;margin:3px 6px 3px 0;padding:4px 10px;border-radius:999px;'
                     f'background:var(--bg);border:1px solid var(--line);color:#1d6fb8;font-weight:600;font-size:14px;text-decoration:none">{e(n)}</a>' for n, p in links)
        rows.append(f'<div style="padding:8px 0;border-bottom:1px solid var(--line)"><b style="font-size:15.5px">{ic} {e(nc)}</b><span style="display:block;margin-top:3px">{a}</span></div>')
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px 12px 6px;background:var(--card)">'
            '<b style="display:block;margin-bottom:4px">🗺️ Bạn đang cần gì? Bấm vào để mở bài bản đồ</b>' + "".join(rows) + "</div>")


ENTRIES = [
dict(cat="vande", sub="Bắt đầu đọc sổ tay", dau=True,
 t="Lộ trình đọc theo nhu cầu: gần 4.000 mẹo – chọn đúng việc mình đang cần, bấm vào là tới bài bản đồ",
 c="Sổ tay có gần 4.000 mẹo trong 15 nhóm, đọc tuần tự sẽ bị ngợp. Cách đọc hiệu quả: chọn đúng vấn đề mình đang gặp trong bảng dưới, bấm vào bài 'bản đồ' của chủ đề đó – mỗi bản đồ tóm tắt cả chủ đề trong 1 trang và chỉ thứ tự đọc tiếp. Trong mỗi mẹo luôn có: bản chất vấn đề, sơ đồ 1 phút, câu chuyện, các bước làm, sai lầm hay gặp và nguồn. Cuối nhiều mẹo có khung '🔗 Đọc tiếp' dẫn sang bài cùng chủ đề ở mục khác.",
 ad=["Chọn 1 nhu cầu đang cấp thiết nhất trong bảng, bấm vào bài bản đồ.", "Đọc bài bản đồ trước, rồi đọc tiếp theo thứ tự bài đó gợi ý.", "Bấm ☆ lưu những mẹo muốn làm theo, mở lại trong mục Đã lưu.", "Mỗi tuần chỉ áp dụng 1–2 mẹo – làm được quan trọng hơn đọc nhiều.", "Dùng ô tìm kiếm khi cần một việc cụ thể (ví dụ: 'đặt cọc', 'mất ngủ', 'tỷ giá')."],
 vs="Đọc theo vấn đề đang gặp thì nhớ lâu và làm được ngay; bài bản đồ cho bức tranh toàn cảnh trước khi đi vào chi tiết.",
 sl="đọc lan man từ đầu đến cuối rồi bỏ; lưu thật nhiều mà không làm mẹo nào.",
 ng="Hướng dẫn sử dụng sổ tay (cập nhật 12/2026)",
 nn="Sổ tay lớn dần qua nhiều năm ghi chép, mỗi nhóm được viết theo một khuôn: bản chất – cách làm – vì sao đúng – sai lầm – nguồn. Người đọc mới thường không biết bắt đầu từ đâu, nên cần một trang 'cửa vào' dẫn theo nhu cầu thật.",
 cc="(Minh họa) Anh Tuấn mở sổ tay lần đầu, kéo mãi không biết đọc gì. Anh chọn dòng 'Giảm cân, khoẻ lưng', bấm vào bài công thức giảm cân, rồi bài lưng khoẻ. Ba tháng sau anh giảm 6 kg và hết đau lưng – chỉ nhờ 4 bài, làm đều mỗi ngày.",
 vis=dict(raw=[bang()])),
]
