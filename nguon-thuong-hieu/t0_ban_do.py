# -*- coding: utf-8 -*-
import importlib.util
from pathlib import Path

_s = importlib.util.spec_from_file_location("ve_th", Path(__file__).resolve().parent / "ve_th.py")
V = importlib.util.module_from_spec(_s)
_s.loader.exec_module(V)

C = "th_bando"
CATS = [[C, "Bản đồ thương hiệu cá nhân – đọc trước"]]
NG = "Tổng hợp: Building a StoryBrand (Donald Miller), Influence (Robert Cialdini), Contagious (Jonah Berger), Jab, Jab, Jab, Right Hook (Gary Vaynerchuk), Known (Mark Schaefer), Đắc nhân tâm (Dale Carnegie); ghi chép riêng"

PHEU = V.pheu([
    ("Người lạ", "lướt qua, chưa biết bạn là ai", "video ngắn giải quyết 1 vấn đề phổ biến, bài viết góc nhìn dễ đọc"),
    ("Người quen", "theo dõi, nhớ mặt, nhớ tên bạn", "video phân tích sâu, chuỗi bài kể chuyện, livestream hỏi – đáp"),
    ("Người tin", "lưu bài, nhắn hỏi, xin tài liệu", "case study thật, quà tặng hữu ích (checklist, bảng tính), nhóm cộng đồng"),
    ("Khách hàng / cộng sự", "trả tiền, giới thiệu người khác", "tư vấn 1-1, sản phẩm, dịch vụ, lời mời hợp tác rõ ràng"),
], "🔻 Phễu thương hiệu cá nhân: người lạ → quen → tin → khách",
    "Mỗi tầng hẹp dần là bình thường. Việc của nội dung là đưa người ta xuống một tầng, không phải bán ngay cho người lạ.")

ENTRIES = [
dict(cat=C, kind="map", b="Bắt đầu từ đây",
 t="Thương hiệu cá nhân trong 1 trang: 4 bước – định vị, nội dung, phễu, kỷ luật",
 c="Xây thương hiệu cá nhân không phải là đăng vài video lộ mặt hay viết vài bài hay rồi chờ nổi tiếng. Nó là một hệ thống 4 bước: (1) định vị – mình là ai, giúp ai, giải quyết vấn đề gì, khác người khác ở đâu; (2) hệ thống nội dung – video lộ mặt tạo kết nối nhanh, bài viết giữ chân người đọc sâu; (3) phễu – dẫn người xem từ người lạ thành người quen, người tin, rồi khách hàng hoặc cộng sự; (4) kỷ luật và đo lường – làm đều, đo đúng chỉ số thật, giữ uy tín.",
 raw=[PHEU],
 vis=dict(ch=[("B1 · Định vị", "bạn là ai, giúp ai, khác ở đâu → một câu định vị rõ ràng"),
              ("B2 · Nội dung", "video lộ mặt (kết nối) + bài viết (chiều sâu), theo tỷ lệ giá trị – câu chuyện – lời mời"),
              ("B3 · Phễu", "người lạ → quen → tin → khách; mỗi tầng có loại nội dung riêng"),
              ("B4 · Kỷ luật & đo", "1–2 kênh mũi nhọn, lịch đăng cố định, đo giữ chân – lưu – tin nhắn – chuyển đổi"),
              ("Vòng lặp", "khách hài lòng kể về bạn → người lạ mới biết đến → phễu lớn dần")], ch_t="🔗 Bốn bước nối thành một vòng"),
 bd=["**B1 – Định vị (Foundation):** trả lời 3 câu: mình là ai và có lợi thế gì; mình giúp ai giải quyết vấn đề gì; điểm khác biệt (USP) là gì. Không định vị thì nội dung trôi dạt, nói cho 'tất cả mọi người' nghĩa là không ai nhớ.",
     "**B2 – Hệ thống nội dung:** video lộ mặt (TikTok, Reels, Shorts, YouTube) cho người ta thấy mặt, nghe giọng, tin nhanh hơn; bài viết (Facebook, LinkedIn, Zalo, blog) cho người ta thấy chiều sâu tư duy. Hai thứ bổ trợ nhau.",
     "**B3 – Phễu chuyển đổi:** tầng trên (thu hút) – tầng giữa (nuôi niềm tin) – tầng đáy (chuyển đổi). Không có phễu thì người xem lướt qua rồi quên.",
     "**B4 – Kỷ luật & đo lường:** chọn 1–2 kênh làm trước; đo tỷ lệ xem hết, bình luận chất lượng, lượt lưu và chia sẻ, tin nhắn hỏi sâu, khách thật – không chạy theo lượt xem ảo.",
     "**Cuối nhóm:** cách áp vào từng nghề (môi giới BĐS, bán ô tô, môi giới chứng khoán, chủ shop, người đi làm, chuyên gia) và ranh giới pháp luật khi quảng cáo trên mạng (Luật Quảng cáo sửa đổi, hiệu lực 1/1/2026)."],
 noi=["Định vị rõ (B1) thì mới biết làm nội dung gì (B2) – mỗi video, mỗi bài đều trả lời cùng một câu hỏi: 'cái này giúp người mình phục vụ điều gì?'.",
      "Nội dung đều (B2) đổ người vào phễu (B3); phễu biến người xem thành người tin – vì người ta mua từ người mình tin, không mua từ người mình chỉ biết mặt.",
      "Đo lường (B4) chỉ ra chỗ phễu bị thủng: nhiều view mà không ai nhắn → nội dung tầng giữa yếu; nhiều tin nhắn mà không chốt → tầng đáy hoặc kỹ năng bán (xem nhóm Bán hàng giá trị cao).",
      "Thương hiệu cá nhân và bán hàng giá trị cao là hai nửa: thương hiệu làm khách tự tìm đến (tìm khách 'ấm'), kỹ năng bán giúp chốt và giữ khách."],
 khung=["1. Mình muốn được nhớ đến với một câu nào? (ví dụ: 'môi giới nói thật về pháp lý căn hộ Hà Đông')",
        "2. Người mình phục vụ đang lo gì, sợ gì, muốn gì nhất?",
        "3. Mình có câu chuyện, kinh nghiệm, con số thật nào mà người khác không có?",
        "4. Người lạ lần đầu thấy mình sẽ thấy gì? Người quen quay lại sẽ nhận được gì thêm?",
        "5. Người đã tin thì bước tiếp theo rõ ràng là gì (nhắn tin, đặt lịch, tải tài liệu)?",
        "6. Mình làm được đều đặn bao nhiêu nội dung mỗi tuần trong 12 tháng – không phải 2 tuần?"],
 vn=["**Môi giới BĐS:** khách mua nhà sợ nhất là pháp lý và mua đỉnh → thương hiệu 'người nói thật, soi pháp lý kỹ' kéo khách tự tìm đến thay vì gọi điện lạnh.",
     "**Bán ô tô:** khách so giá 3–4 đại lý trên mạng → video lái thử thật, so sánh thẳng thắn, chia sẻ chi phí nuôi xe làm khách chọn bạn chứ không chọn đại lý.",
     "**Môi giới chứng khoán:** sản phẩm vô hình, pháp luật cấm cam kết lợi nhuận → thương hiệu phải xây bằng kiến thức, kỷ luật quản trị rủi ro, sự trung thực khi thua lỗ.",
     "**Chủ shop, quán:** khuôn mặt chủ quán, câu chuyện làm ra sản phẩm là thứ đối thủ lớn không sao chép được."],
 ad=["Viết câu trả lời cho 6 câu hỏi trong 'Khung câu hỏi' ra một trang giấy – đó là bản thiết kế thương hiệu của bạn.", "Đọc theo thứ tự B1 → B4; mỗi bước có bài 🔑 Key cả cuốn để hiểu gốc tư duy.", "Chọn trước 1 kênh video + 1 kênh bài viết, làm 90 ngày rồi mới đánh giá (lộ trình ở B4).", "Kết hợp với nhóm 'Bán hàng giá trị cao' cho phần nói chuyện và chốt với khách."],
 vs="Thương hiệu cá nhân chỉ tạo ra tiền khi đi đủ 4 bước. Thiếu định vị thì nội dung loãng; thiếu phễu thì nhiều view không ra khách; thiếu kỷ luật thì vài tháng là bỏ.",
 sl="làm video theo trend không liên quan nghề mình; nhảy vào bán ngay với người lạ; đăng dồn dập 2 tuần rồi biến mất 3 tháng; đo thành công bằng lượt xem.",
 ng=NG),

dict(cat=C, kind="tool", b="Bản chất",
 t="Thương hiệu cá nhân là điều người khác nói về bạn khi bạn vắng mặt – và là lời hứa được giữ đi giữ lại",
 c="Bản chất của thương hiệu không phải logo, ảnh đại diện đẹp hay lượt theo dõi. Nó là ấn tượng trong đầu người khác: khi nhắc tới một vấn đề, họ có nghĩ ngay tới bạn không, và nghĩ tới bạn như thế nào. Ấn tượng đó được xây từ một lời hứa (bạn mang lại giá trị gì) và việc giữ lời hứa đó lặp đi lặp lại qua từng nội dung, từng lần gặp. Nội dung chỉ là cách 'trưng bày' lời hứa; uy tín thật mới là thứ giữ thương hiệu.",
 vis=dict(ch=[("Lời hứa", "mình mang lại giá trị gì cho ai (một câu rõ ràng)"), ("Thể hiện", "nội dung, cách nói chuyện, cách làm việc đều nói cùng một điều"), ("Giữ lời", "khách thật trải nghiệm đúng như lời hứa – lặp lại hàng trăm lần"), ("Ấn tượng", "người khác tự nói về bạn: 'muốn hỏi về X thì hỏi anh này'"), ("Thương hiệu", "khách tự tìm đến, tin sẵn, ít mặc cả, giới thiệu thêm người")], ch_t="🔗 Thương hiệu hình thành thế nào",
     wl=(["Một lời hứa rõ, nhất quán ở mọi kênh", "Nội dung thật, có con số, có trải nghiệm", "Giữ lời trong cả việc nhỏ (hẹn giờ, trả lời tin nhắn)", "Thừa nhận khi sai, sửa công khai"], ["Đổi hình ảnh theo từng trend", "Khoe thành tích không kiểm chứng được", "Online một kiểu, làm việc thật một kiểu", "Xoá bình luận chê, chối khi sai"])),
 kn="Jeff Bezos (Amazon) hay được trích câu: thương hiệu là điều người ta nói về bạn khi bạn không có mặt trong phòng. Với cá nhân, đó là câu trả lời khi ai đó hỏi bạn bè mình: 'Có ai rành vụ này không?'. Nếu tên bạn được nhắc ngay, kèm một nhận xét cụ thể ('anh này nói thật, không vẽ'), đó là thương hiệu.",
 co="Não người tiết kiệm năng lượng bằng cách gắn **một người với một vấn đề**. Khi phải ra quyết định lớn (mua nhà, mua xe, giao tiền đầu tư), người ta sợ sai, nên chọn người họ đã 'quen mặt, quen giọng, quen cách nghĩ' – vì cảm giác quen tạo ra cảm giác an toàn. Mỗi nội dung đều đặn là một lần 'gặp gỡ' rẻ tiền; mỗi lần giữ lời là một lần củng cố niềm tin.",
 pha=["Viết câu lời hứa: 'Tôi giúp [ai] [đạt được điều gì / tránh được điều gì] bằng [cách khác biệt của tôi]'.",
      "Kiểm tra mọi kênh (ảnh đại diện, giới thiệu, bài ghim, cách trả lời tin nhắn) có nói cùng lời hứa đó không.",
      "Mỗi tuần làm ít nhất một nội dung chứng minh lời hứa bằng việc thật (case, con số, hậu trường).",
      "Hỏi 5 khách/người quen: 'Nếu giới thiệu tôi cho người khác, anh/chị sẽ nói gì?' – so với lời hứa của mình.",
      "Chỗ nào lệch thì sửa cách làm việc trước, sửa nội dung sau."],
 cc="(Minh họa) Hai môi giới cùng khu, cùng đăng tin mỗi ngày. Anh A đăng 'căn đẹp giá rẻ, chốt nhanh kẻo lỡ' – người xem nhớ anh như mọi môi giới khác. Chị B mỗi tuần làm một video ngắn 'soi pháp lý' một dự án, nói thẳng điểm tốt và điểm rủi ro, có lần còn khuyên khách đừng mua. Một năm sau, trong các nhóm cư dân, hễ ai hỏi 'dự án này pháp lý ổn không' là có người gắn tên chị B. Chị gần như không phải gọi điện lạnh nữa.",
 vd="Câu lời hứa mẫu cho môi giới chứng khoán: 'Tôi giúp người đi làm có 100–500 triệu đầu tư cổ phiếu có kỷ luật, không cầm cái, không 'phím hàng' – bằng cách giải thích từng quyết định và công khai cả lệnh lỗ.'",
 vn=["**BĐS:** lời hứa 'nói thật về pháp lý và giá' giá trị hơn mọi tin 'giá rẻ nhất khu vực'.",
     "**Ô tô:** lời hứa 'tư vấn đúng nhu cầu, không ép option' làm khách quay lại khi đổi xe sau 4–5 năm.",
     "**Chứng khoán:** lời hứa về quy trình và kỷ luật, tuyệt đối không hứa lợi nhuận (vừa sai luật vừa phá uy tín khi thị trường xấu).",
     "**Chủ shop:** lời hứa về nguồn gốc, chất lượng ('không bán thứ nhà mình không dùng')."],
 bay=["Nhầm thương hiệu với độ nổi tiếng: nổi vì gây sốc thì người ta nhớ mặt nhưng không tin.", "Lời hứa quá to ('giúp ai cũng giàu') – không ai tin, lại dễ vi phạm luật quảng cáo.", "Hình ảnh online đẹp nhưng làm việc thật kém – một khách bị bỏ rơi có thể kể cho cả nhóm cư dân."],
 pb=["Thương hiệu cá nhân gắn với một người nên cũng rủi ro theo người đó (ốm, nghỉ, scandal). Doanh nghiệp nên xây song song thương hiệu công ty.", "Không phải ai cũng cần nổi tiếng rộng; với nghề giá trị cao, được 2.000 người đúng tệp tin tưởng có giá trị hơn 200.000 người xem lướt."],
 ad=["Viết câu lời hứa của mình theo công thức trong bài, dán lên đầu trang cá nhân.", "Hỏi 5 người: 'giới thiệu tôi, bạn sẽ nói gì?' – ghi lại nguyên văn.", "Mỗi tuần 1 nội dung chứng minh lời hứa bằng việc thật."],
 vs="Người ta mua từ người họ tin; niềm tin là lời hứa được giữ nhiều lần. Nội dung chỉ làm lời hứa được nhìn thấy nhiều hơn.",
 sl="chăm ảnh đẹp, logo, bio hay mà không có lời hứa rõ và không giữ lời trong công việc thật.",
 ng=NG),

dict(cat=C, kind="tool", b="Tủ sách",
 t="6 cuốn sách nền tảng: mỗi cuốn giải một khâu của thương hiệu cá nhân",
 c="Sáu cuốn sách nổi tiếng quốc tế này không phải 'mẹo tăng follow', mà là nền tảng tư duy cho từng khâu: StoryBrand làm rõ thông điệp; Influence giải thích vì sao người ta bị thuyết phục; Contagious giải thích vì sao nội dung được chia sẻ; Jab, Jab, Jab, Right Hook dạy cho đi giá trị trước khi mời mua; Known chỉ đường xây uy tín bền vững; Đắc nhân tâm là gốc của cách đối xử với người theo dõi và khách hàng.",
 vis=dict(ch=[("Building a StoryBrand – Donald Miller", "B1 · thông điệp: khách là người hùng, bạn là người dẫn đường"), ("Contagious – Jonah Berger", "B2 · vì sao nội dung được chia sẻ: 6 nguyên lý STEPPS"), ("Jab, Jab, Jab, Right Hook – Gary Vaynerchuk", "B2 · cho giá trị nhiều lần rồi mới mời một lần, đúng kiểu từng nền tảng"), ("Influence – Robert Cialdini", "B3 · 7 đòn bẩy tâm lý trong phễu: có đi có lại, bằng chứng xã hội, uy tín..."), ("Known – Mark Schaefer", "B4 · 4 bước để được biết đến bền vững: chỗ đứng – không gian – nội dung – sức bật"), ("Đắc nhân tâm – Dale Carnegie", "Nền của mọi bước: quan tâm thật, nhớ tên, nói điều người kia quan tâm")], ch_t="📚 Đọc theo đúng khâu mình đang cần"),
 kn="Mỗi cuốn có một bài 🔑 Key cả cuốn nằm ở đúng bước dùng nó: StoryBrand ở B1 (Định vị); Contagious và Jab, Jab, Jab, Right Hook ở B2 (Nội dung); Influence ở B3 (Phễu); Known và Đắc nhân tâm ở B4 (Kỷ luật & uy tín).",
 co="Mẹo tăng tương tác đổi theo thuật toán từng năm; còn tâm lý con người (vì sao tin, vì sao nhớ, vì sao chia sẻ, vì sao mua) gần như không đổi. Hiểu gốc thì tự nghĩ ra mẹo phù hợp với nền tảng mới, không phải chạy theo.",
 pha=["Đang chưa biết nói gì → đọc StoryBrand trước.", "Làm nội dung đều mà ít người chia sẻ → Contagious.", "Có người xem mà bán không ra, hoặc bán quá lộ → Jab, Jab, Jab, Right Hook và Influence.", "Làm lâu mà không ai biết đến, hoặc muốn đi đường dài → Known.", "Tương tác với người xem, khách cứ thấy 'xa cách' → Đắc nhân tâm.", "Đọc xong mỗi cuốn: viết 3 việc sẽ làm khác đi trong 30 ngày tới."],
 vd="Lộ trình đọc 3 tháng (mỗi tuần ~2–3 giờ): Tháng 1 – StoryBrand + Đắc nhân tâm (thông điệp và cách đối xử). Tháng 2 – Contagious + Jab, Jab, Jab, Right Hook (làm nội dung). Tháng 3 – Influence + Known (phễu và đường dài).",
 vn=["**BĐS, ô tô, chứng khoán:** đọc thêm 8 cuốn ở nhóm 'Bán hàng giá trị cao' – thương hiệu đưa khách đến, kỹ năng bán giúp chốt.", "**Chủ shop:** StoryBrand và Contagious cho hiệu quả nhanh nhất (thông điệp + được chia sẻ)."],
 bay=["Đọc nhiều mà không làm: mỗi cuốn chỉ cần 3 việc áp dụng ngay.", "Áp nguyên văn cách làm ở Mỹ: mạng xã hội Việt Nam (Facebook, Zalo, TikTok) và văn hoá khác, cần chỉnh."],
 pb=["Gary Vaynerchuk khuyên đăng rất nhiều – hợp người có đội ngũ; người làm một mình nên chọn chất lượng và đều đặn hơn số lượng.", "Influence mô tả cả cách người xấu thao túng – dùng để hiểu và tự vệ, không dùng để lừa."],
 ad=["Chọn 1 cuốn đúng với khâu mình đang vướng, đọc trong 2 tuần.", "Mỗi cuốn viết 3 việc làm khác đi, làm thử 30 ngày.", "Đọc bài 🔑 Key cả cuốn trong sổ tay trước khi mua sách để chọn đúng."],
 vs="Mỗi khâu có một gốc tâm lý riêng; đọc đúng cuốn cho đúng khâu giúp sửa đúng chỗ phễu đang thủng.",
 sl="đọc lan man mọi sách marketing; nghe tóm tắt rồi tưởng đã hiểu; đọc mà không áp dụng.",
 ng=NG),
]
