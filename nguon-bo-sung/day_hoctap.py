# -*- coding: utf-8 -*-
# Làm dày mục Học tập (hoctap). Khoá = tên mẹo giữ nguyên.
H = "Cách học hiệu quả · "
P = "Tập trung & kế hoạch học · "
N = "Ghi chép & ghi nhớ · "
R = "Đọc sách · "
L = "Ngoại ngữ · "
K = "Kỹ năng & môn học · "
E = "Học cho trẻ · "

D = {
H + "Học bằng cách giải thích từng bước bài giải": dict(
 c="Khi xem bài giải mẫu, đừng chỉ gật gù 'hiểu rồi'. Dừng ở mỗi bước và tự hỏi 'vì sao bước này đúng, dùng nguyên lý gì?', rồi nói ra hoặc viết ra. Cách này (tự giải thích) giúp phát hiện chỗ mình tưởng hiểu mà chưa hiểu.",
 ad=["Đọc từng bước của bài giải mẫu, che các bước sau lại.", "Ở mỗi bước tự hỏi: 'Vì sao làm bước này? Dùng định lý, công thức nào? Có cách khác không?'.", "Nói to hoặc viết 1 câu giải thích cho mỗi bước.", "Chỗ không giải thích được: đánh dấu, đọc lại lý thuyết hoặc hỏi thầy, bạn.", "Gấp lời giải, tự làm lại từ đầu; ngày hôm sau làm một bài tương tự."],
 vs="Tổng hợp của Dunlosky và cộng sự (2013) xếp tự giải thích vào nhóm kỹ thuật có hiệu quả vừa đến cao, vì nó buộc người học nối kiến thức mới với cái đã biết thay vì chỉ ghi nhận bề mặt."),
H + "Học bài mẫu rồi giảm dần hướng dẫn": dict(
 c="Người mới học một dạng bài sẽ học nhanh nhất khi xem bài mẫu giải đầy đủ trước, rồi làm bài tương tự có gợi ý, rồi mới tự làm hoàn toàn. Tự mày mò bài khó ngay từ đầu dễ làm quá tải và nản.",
 ad=["Bước 1: xem 1–2 bài mẫu giải đầy đủ, tự giải thích từng bước.", "Bước 2: làm bài tương tự đã có sẵn nửa lời giải, tự hoàn thành phần còn lại.", "Bước 3: làm bài tương tự không gợi ý.", "Bước 4: làm bài khác dạng, trộn lẫn với dạng cũ.", "Khi đã thạo: bỏ bài mẫu, chuyển sang luyện tự giải (bài mẫu lúc này lại thừa)."],
 vs="Lý thuyết tải nhận thức (Sweller) cho thấy người mới có bộ nhớ làm việc hạn chế; bài mẫu giảm tải, để não dành sức hiểu cấu trúc lời giải. Khi đã giỏi, hướng dẫn phải giảm dần để không cản trở."),
H + "Ôn thi bằng cách tự đặt đề": dict(
 c="Tự đặt câu hỏi như người ra đề buộc mình nhìn ra phần quan trọng và cách kiến thức có thể bị hỏi. Đổi đề với bạn để làm thêm, thầy cô hay hỏi gì thì mình đã luyện trước.",
 ad=["Mỗi chương đặt 5–10 câu hỏi như đề thi: có câu nhớ, câu hiểu, câu vận dụng.", "Viết đáp án riêng, chấm điểm từng câu.", "Đổi đề với 2–3 bạn, làm đề của nhau trong điều kiện bấm giờ.", "Xem lại đề thi các năm trước để bắt chước kiểu hỏi.", "Câu nào sai: ghi vào sổ lỗi, ôn lại sau 2–3 ngày."],
 vs="Tạo câu hỏi kết hợp hai cơ chế mạnh: truy xuất (phải nhớ lại) và xử lý sâu (phải hiểu cái gì quan trọng)."),
H + "Ghi chú bằng câu hỏi thay vì câu khẳng định": dict(
 c="Ghi chú dạng câu hỏi biến cả cuốn vở thành bài tự kiểm tra. Thay 'Quang hợp tạo ra oxy' bằng 'Quang hợp tạo ra chất gì?' – mỗi lần ôn là một lần nhớ lại, không chỉ đọc lại.",
 ad=["Khi ghi bài: viết câu hỏi ở lề trái, câu trả lời ngắn ở bên phải.", "Ôn: che cột trả lời, trả lời thành tiếng, rồi mở ra so.", "Đánh dấu câu trả lời sai hoặc ngập ngừng; ôn lại những câu đó trước.", "Chuyển những câu hay sai vào thẻ Anki để ôn cách quãng.", "Thêm câu 'vì sao', 'so sánh' – không chỉ câu định nghĩa."],
 vs="Hiệu ứng kiểm tra (testing effect): mỗi lần cố nhớ lại làm trí nhớ bền hơn nhiều so với đọc lại cùng số lần."),
H + "Ôn bài trước giờ học 10 phút": dict(
 c="Xem lướt bài trước giờ học 10 phút – tiêu đề, hình, câu hỏi cuối bài – giúp não có 'khung' để gắn kiến thức mới. Vào lớp với 2–3 câu hỏi trong đầu, mình nghe giảng chủ động hơn hẳn.",
 ad=["Tối hôm trước hoặc trước giờ học: đọc tiêu đề, các đề mục, hình, phần in đậm.", "Đọc câu hỏi cuối bài để biết bài cần đạt gì.", "Ghi 2–3 câu hỏi mình muốn biết hoặc chỗ thấy khó.", "Trong giờ học: tìm câu trả lời, hỏi thầy cô nếu chưa rõ.", "Sau giờ: dành 5 phút tóm tắt lại những gì vừa học."],
 vs="Kiến thức nền và mục tiêu rõ giúp phân loại thông tin mới nhanh hơn ('tổ chức trước' – Ausubel); câu hỏi trước giờ học hướng chú ý vào đúng chỗ."),
H + "Học để thi: luyện đề trong điều kiện thật": dict(
 c="Làm đề đúng thời gian, không tài liệu, ngồi bàn như phòng thi giúp quen áp lực và luyện phân bổ thời gian. Cuối cùng thứ được chấm là khả năng làm bài trong điều kiện đó, không phải khả năng làm bài khi mở sách.",
 ad=["Chọn đề đúng cấu trúc kỳ thi, in ra giấy nếu thi giấy.", "Bấm giờ như thi thật, không xem tài liệu, không điện thoại.", "Chấm nghiêm khắc, ghi từng lỗi sai và nguyên nhân (không biết, nhầm, hết giờ).", "Học lại đúng phần sai, làm thêm bài cùng dạng.", "Làm 3–5 đề trong 2 tuần trước kỳ thi; ngày cuối nghỉ ngơi, không nhồi."],
 vs="Luyện trong điều kiện giống lúc thi giúp kỹ năng chuyển giao tốt hơn và giảm lo âu nhờ đã quen áp lực thời gian."),
P + "Học online hiệu quả: học cùng giờ, cùng nơi": dict(
 c="Học online dễ trì hoãn vì không có chuông vào lớp. Hãy tự tạo 'chuông': giờ học cố định trong lịch, cùng một chỗ ngồi, tắt các tab khác, có người cùng học để có trách nhiệm.",
 ad=["Đặt giờ học cố định trong lịch điện thoại như một cuộc hẹn (ví dụ 20h–21h các ngày 2–4–6).", "Ngồi cùng một chỗ, bàn gọn, mở sẵn tài liệu.", "Đóng mạng xã hội, bật chế độ tập trung; chỉ mở tab bài học.", "Ghi chú tay, làm bài tập ngay sau mỗi phần video.", "Rủ bạn học cùng (gọi video, bật camera) hoặc báo tiến độ cho nhau mỗi tuần."],
 vs="Thói quen gắn với tín hiệu thời gian, địa điểm cố định; khi tín hiệu lặp lại, bắt đầu học tốn ít ý chí hơn."),
P + "Học buổi sáng hay tối: theo nhịp sinh học của mình": dict(
 c="Mỗi người có khung giờ tỉnh táo nhất khác nhau – người 'sơn ca' sáng sớm, người 'cú đêm' tối muộn. Xếp môn khó, việc cần suy nghĩ vào giờ đầu óc minh mẫn nhất; giờ uể oải để ôn nhẹ và việc vặt.",
 ad=["Theo dõi 1 tuần: ghi lại giờ nào học vào nhất, giờ nào buồn ngủ.", "Đặt môn khó, bài mới vào khung giờ tốt nhất.", "Khung giờ kém: ôn thẻ từ, chép lại ghi chú, sắp xếp tài liệu.", "Giữ giờ ngủ đủ 7–9 tiếng, không đổi lấy giờ học.", "Học sinh phải dậy sớm: tận dụng sau khi ngủ đủ, tránh thức khuya bù."],
 vs="Khả năng tập trung và trí nhớ làm việc dao động theo nhịp sinh học trong ngày; ngủ thiếu làm mất phần lớn lợi ích của việc học thêm giờ."),
P + "Tập trung học với tiếng ồn trắng hoặc yên tĩnh": dict(
 c="Có người học tốt trong yên tĩnh, có người cần tiếng nền nhẹ. Tự thử để biết mình hợp kiểu nào, nhưng tránh nhạc có lời khi học đọc, viết, ngoại ngữ vì lời bài hát cạnh tranh với phần não xử lý ngôn ngữ.",
 ad=["Thử 3 kiểu, mỗi kiểu vài buổi: yên tĩnh, tiếng ồn trắng/tiếng mưa, nhạc không lời.", "Đo bằng kết quả: số bài làm được, mức nhớ sau buổi học.", "Ở nơi ồn: dùng tai nghe chống ồn hoặc nút tai.", "Môn tính toán, vẽ: nhạc không lời âm lượng nhỏ có thể giúp; môn đọc hiểu, ngoại ngữ: yên tĩnh.", "Tắt playlist tự phát để không mất thời gian chọn bài."],
 vs="Nhạc có lời gây 'hiệu ứng âm thanh không liên quan', làm giảm khả năng ghi nhớ và đọc hiểu; tiếng nền đều đặn ít gây xao nhãng hơn."),
P + "Tạo góc học tập cố định": dict(
 ad=["Bàn ghế đúng độ cao (khuỷu tay ngang mặt bàn), ánh sáng đủ, đèn bên trái nếu viết tay phải.", "Chỉ để đồ học: sách, vở, bút, đồng hồ; không để đồ chơi, đồ ăn.", "Không ăn, không xem phim, không chơi game ở góc học.", "Điện thoại để phòng khác hoặc trong hộp, ngoài tầm với.", "Trước khi học, dọn bàn 1 phút – như một 'nghi thức' bắt đầu."],
 vs="Môi trường nhất quán trở thành tín hiệu: ngồi vào là não chuyển sang chế độ học; trộn lẫn với giải trí làm tín hiệu yếu đi."),
P + "Lập kế hoạch học tập theo tuần": dict(
 c="Kế hoạch tuần giúp chia đều việc học, tránh dồn hết vào sát ngày kiểm tra. Mỗi tối Chủ nhật 15 phút: liệt kê việc cần làm, chia vào các ngày, chừa thời gian ôn và dự phòng.",
 ad=["Chủ nhật: liệt kê bài cần học, bài tập, lịch kiểm tra, hạn nộp.", "Chia vào từng ngày theo thứ tự ưu tiên; mỗi ngày tối đa 3 việc chính.", "Xếp thời gian ôn cách quãng cho bài cũ (ví dụ thứ 3 ôn bài thứ 2, thứ 6 ôn lại).", "Chừa 1–2 khoảng trống dự phòng trong tuần.", "Cuối tuần tự đánh giá: việc gì xong, việc gì chậm, vì sao."],
 vs="Lập kế hoạch cụ thể ('làm gì, khi nào') làm tăng khả năng thực hiện (implementation intentions – Gollwitzer); ôn cách quãng giúp nhớ lâu hơn học dồn."),
P + "Đặt mục tiêu học cụ thể": dict(
 c="'Học chăm' hay 'học 3 tiếng' không đo được kết quả. Mục tiêu tốt nói rõ làm gì, đạt mức nào, đến khi nào: 'Tuần này làm xong 30 bài chương 3, đúng ít nhất 80%'.",
 ad=["Viết mục tiêu theo kết quả: số bài, số từ, điểm số, sản phẩm cụ thể.", "Chia nhỏ theo ngày: 30 bài/tuần = 5–6 bài/ngày.", "Đo bằng bài kiểm tra ngắn hoặc tự chấm cuối tuần.", "Ghi lại kết quả, điều chỉnh mục tiêu tuần sau (khó quá thì giảm, dễ quá thì tăng).", "Mỗi mục tiêu tuần gắn với một mục tiêu lớn (ví dụ thi đạt 8 điểm)."],
 vs="Nghiên cứu về đặt mục tiêu (Locke & Latham) cho thấy mục tiêu cụ thể, đủ thách thức giúp nỗ lực và kết quả cao hơn mục tiêu mơ hồ 'cố gắng hết sức'."),
P + "Giữ động lực học lâu dài: theo dõi tiến bộ": dict(
 c="Thấy mình tiến bộ là nguồn động lực mạnh và bền nhất. Ghi lại những con số nhỏ – điểm bài kiểm tra, số từ vựng, số bài làm – và so với chính mình tuần trước, không so với người giỏi nhất lớp.",
 ad=["Chọn 1–2 chỉ số: điểm bài kiểm tra, số từ đã thuộc, số bài làm đúng.", "Ghi vào sổ hoặc bảng tính mỗi ngày/tuần.", "Vẽ biểu đồ đơn giản để thấy đường đi lên.", "Đặt mốc nhỏ và phần thưởng nhỏ khi đạt (buổi đi chơi, món ăn thích).", "Tuần đi xuống: tìm nguyên nhân, không tự trách."],
 vs="Teresa Amabile gọi là 'nguyên tắc tiến bộ': cảm nhận tiến bộ nhỏ mỗi ngày là yếu tố thúc đẩy động lực mạnh nhất trong công việc trí óc."),
P + "Vượt qua cảm giác không đủ giỏi khi học": dict(
 c="Cảm giác 'mình dốt' khi học cái mới là bình thường – ai cũng có ở giai đoạn đầu. Năng lực tăng lên qua luyện tập đúng cách; thêm chữ 'chưa' vào câu nói ('mình chưa giỏi việc này') giúp tiếp tục thay vì bỏ cuộc.",
 ad=["Nói với mình: 'Mình chưa giỏi việc này' thay vì 'Mình không có khiếu'.", "Chia mục tiêu rất nhỏ để thắng được mỗi ngày.", "Ghi lại tiến bộ để nhìn lại khi nản.", "Hỏi ngay khi không hiểu – hỏi là dấu hiệu đang học, không phải đang kém.", "Tìm người cùng học, cùng trình độ để thấy mình không đơn độc."],
 vs="Nghiên cứu về tư duy phát triển (Carol Dweck) cho thấy người tin năng lực có thể phát triển thường kiên trì hơn khi gặp khó và coi sai lầm là thông tin để sửa."),
N + "Ghi chép kiểu Cornell": dict(
 c="Phương pháp Cornell chia trang vở làm 3 phần: cột phải ghi bài trong giờ, cột trái viết câu hỏi/từ khoá sau giờ học, ô dưới cùng tóm tắt 2–3 câu. Vở vừa là ghi chép, vừa là bộ đề tự kiểm tra.",
 ad=["Kẻ trang: cột trái rộng khoảng 6 cm, cột phải lớn, chừa 5 cm cuối trang.", "Trong giờ: ghi ý chính vào cột phải, viết tắt, gạch đầu dòng.", "Trong 24 giờ sau: viết câu hỏi, từ khoá tương ứng vào cột trái.", "Viết tóm tắt 2–3 câu ở ô dưới cùng bằng lời mình.", "Ôn: che cột phải, nhìn câu hỏi cột trái và trả lời thành tiếng."],
 vs="Cấu trúc Cornell tích hợp ba bước học hiệu quả: ghi nhận, xử lý lại bằng lời mình, và tự kiểm tra."),
N + "Ghi chú trong cuộc họp: chỉ ghi quyết định và việc cần làm": dict(
 c="Ghi lại mọi lời nói trong cuộc họp vừa mệt vừa vô ích. Chỉ ghi 3 thứ: quyết định đã chốt, việc cần làm (ai làm, hạn khi nào), câu hỏi còn bỏ ngỏ – rồi gửi tóm tắt cho mọi người ngay sau họp.",
 ad=["Chia trang 3 mục: Quyết định – Việc cần làm (ai, hạn) – Câu hỏi còn mở.", "Ghi ngắn, dùng tên người cụ thể, ngày cụ thể.", "Cuối họp đọc lại việc cần làm để mọi người xác nhận.", "Gửi tóm tắt trong 24 giờ (email, nhóm chat).", "Lần họp sau mở đầu bằng việc kiểm tra danh sách việc cần làm."],
 vs="Cuộc họp chỉ có giá trị khi tạo ra quyết định và hành động; ghi đúng 3 mục này giúp không ai 'quên' việc mình nhận."),
N + "Sơ đồ tư duy để ôn tập": dict(
 c="Sơ đồ tư duy đặt chủ đề ở giữa, các ý lớn toả ra như nhánh cây, ý nhỏ toả tiếp – giúp nhìn thấy cả chương trên một trang và quan hệ giữa các ý. Hiệu quả nhất khi tự vẽ lại từ trí nhớ để kiểm tra.",
 ad=["Viết chủ đề ở giữa trang ngang.", "Nhánh chính: 3–6 ý lớn của chương; nhánh phụ: chi tiết, ví dụ.", "Mỗi nhánh chỉ dùng từ khoá; thêm màu, hình nhỏ cho dễ nhớ.", "Gấp sách, tự vẽ lại sơ đồ từ trí nhớ, so với bản gốc, bổ sung chỗ thiếu.", "Đừng mất thời gian trang trí cầu kỳ."],
 vs="Tổ chức thông tin theo cấu trúc giúp não lưu trữ có hệ thống; tự vẽ lại từ trí nhớ là bài tập truy xuất."),
N + "Viết tay để nhớ tốt hơn": dict(
 c="Viết tay chậm hơn gõ phím nên buộc mình phải chọn lọc và tóm tắt bằng lời của mình – chính quá trình đó giúp hiểu sâu và nhớ lâu hơn. Gõ máy hợp với lưu trữ, tìm kiếm, viết dài.",
 ad=["Ghi bài giảng bằng tay, chỉ ghi ý chính bằng lời mình.", "Dùng ký hiệu, viết tắt riêng để theo kịp.", "Sau giờ học, đọc lại và bổ sung trong 24 giờ.", "Cần lưu trữ lâu, chia sẻ: chụp ảnh hoặc gõ lại bản tóm tắt.", "Gõ máy thì tránh chép nguyên văn – vẫn tóm tắt như khi viết tay."],
 vs="Nghiên cứu của Mueller và Oppenheimer (2014) thấy người gõ máy có xu hướng chép nguyên văn và hiểu khái niệm kém hơn; các nghiên cứu sau cho kết quả không đồng nhất, nhưng điểm mấu chốt là tóm tắt bằng lời mình."),
N + "Học thuộc bài văn, bài phát biểu: chia đoạn và tự nhắc": dict(
 c="Học thuộc hiệu quả là hiểu ý từng đoạn, chia nhỏ, gấp sách nói lại nhiều lần và nối dần các đoạn. Đọc đi đọc lại 20 lần mà không gấp sách tạo cảm giác quen chứ không phải nhớ.",
 ad=["Đọc cả bài, gạch ý chính của từng đoạn.", "Chia bài thành đoạn ngắn 2–4 câu.", "Đọc đoạn 1 hai–ba lần, gấp sách nói lại; sai chỗ nào xem lại chỗ đó.", "Học đoạn 2, rồi nói lại đoạn 1 + 2; cứ thế nối dần.", "Ôn lại sau vài giờ, sáng hôm sau, 3 ngày sau.", "Bài phát biểu: nhớ dàn ý và câu mở – kết, không cần thuộc từng chữ."],
 vs="Mỗi lần tự nhắc lại là một lần truy xuất, làm dấu vết trí nhớ mạnh hơn; ôn cách quãng chống quên."),
N + "Học thuộc từ vựng bằng câu chuyện": dict(
 c="Gắn từ mới vào một câu chuyện có ý nghĩa với mình, hoặc một hình ảnh liên tưởng kỳ lạ theo âm thanh của từ, giúp nhớ lâu hơn nhiều so với chép 10 lần.",
 ad=["Đặt từ vào câu chuyện về chính mình: 'Hôm qua tôi bị *drenched* (ướt sũng) vì quên áo mưa'.", "Tạo hình ảnh liên tưởng âm thanh: 'pillow' (gối) – 'bi lô' – tưởng tượng viên bi lăn trên gối.", "Dùng từ ngay trong câu nói, tin nhắn, nhật ký.", "Ôn bằng thẻ Anki theo lịch cách quãng.", "Học theo cụm từ, câu ví dụ thay vì từ đơn lẻ."],
 vs="Mã hoá theo ý nghĩa và hình ảnh tạo nhiều 'móc' để truy xuất (phương pháp từ khoá – Atkinson 1975); chép lặp lại chỉ là xử lý nông."),
R + "Đọc sách theo 4 cấp": dict(
 c="Mortimer Adler chia đọc làm 4 cấp: cơ bản (hiểu câu chữ), xem lướt (biết sách nói gì trong 15 phút), phân tích (hiểu sâu lập luận, đánh giá) và so sánh nhiều sách cùng chủ đề. Không phải sách nào cũng cần đọc phân tích.",
 ad=["Xem lướt mọi cuốn trước: mục lục, lời nói đầu, kết luận, vài đoạn giữa – 15 phút.", "Quyết định: sách này đáng đọc kỹ, đọc phần cần, hay bỏ.", "Đọc phân tích sách quan trọng: tác giả muốn nói gì, lập luận thế nào, đúng không, liên quan gì đến mình.", "Đọc so sánh: 2–3 cuốn cùng chủ đề để thấy điểm chung, khác biệt.", "Ghi lại tóm tắt và ý dùng được."],
 vs="Đọc có chủ đích theo cấp phù hợp giúp tiết kiệm thời gian cho sách ít giá trị và dồn sức cho sách thật sự quan trọng."),
R + "Đọc nhanh mà vẫn hiểu: đọc có câu hỏi": dict(
 c="Không có phép màu đọc nhanh mà vẫn hiểu sâu; cách thực tế là đọc có câu hỏi. Biết mình cần tìm gì thì lướt nhanh qua phần không liên quan và đọc chậm, kỹ ở phần trả lời câu hỏi.",
 ad=["Trước khi đọc: viết 3 câu hỏi mình muốn sách/bài trả lời.", "Xem lướt cấu trúc: đề mục, hình, câu đầu mỗi đoạn.", "Đọc kỹ phần liên quan đến câu hỏi; lướt phần còn lại.", "Sau khi đọc: trả lời 3 câu hỏi bằng lời mình, không nhìn sách.", "Chỗ không trả lời được: đọc lại đúng chỗ đó."],
 vs="Mục tiêu rõ định hướng sự chú ý; nghiên cứu cho thấy các kỹ thuật 'đọc siêu tốc' thường đánh đổi bằng mức hiểu (Rayner và cộng sự 2016)."),
R + "Đọc sách khó: đọc chậm và ghi chú lề": dict(
 c="Sách khó (triết học, khoa học, kinh tế) không đọc như tiểu thuyết. Lần đầu đọc lướt để thấy cấu trúc, lần sau đọc chậm, gạch ý chính, ghi câu hỏi bên lề, tóm tắt mỗi chương – và chấp nhận đọc lại đoạn khó.",
 ad=["Lần 1: đọc lướt cả chương, không dừng ở chỗ khó, nắm cấu trúc.", "Lần 2: đọc chậm, gạch ý chính, ghi câu hỏi, phản bác bên lề.", "Cuối mỗi chương: tóm tắt 3–5 câu bằng lời mình.", "Tra khái niệm lạ; đọc thêm bài giới thiệu, tóm tắt ngắn về sách nếu quá khó.", "Thảo luận với người khác hoặc viết lại ý tưởng để kiểm tra mình hiểu."],
 vs="Tương tác chủ động với văn bản (đặt câu hỏi, tóm tắt) giúp hiểu sâu hơn đọc thụ động; đọc lướt trước tạo khung cho lần đọc kỹ."),
R + "Đọc sách giấy hay điện tử": dict(
 c="Với văn bản dài, nhiều thông tin, đọc trên giấy thường hiểu sâu hơn một chút so với màn hình; còn sách điện tử tiện mang theo, tra cứu. Điều quan trọng hơn là đọc ở đâu không bị thông báo làm gián đoạn.",
 ad=["Sách học, sách khó, tài liệu cần hiểu sâu: ưu tiên giấy.", "Đọc giải trí, tra cứu, sách mang đi xa: điện tử.", "Đọc điện tử: dùng máy đọc sách (không thông báo) hoặc bật chế độ máy bay.", "Ghi chú dù đọc dạng nào (gạch dưới, ghi chú điện tử).", "Đọc trên màn hình: chủ động đọc chậm hơn, không lướt như đọc mạng xã hội."],
 vs="Tổng hợp của Delgado và cộng sự (2018) thấy đọc giấy có lợi thế nhỏ về đọc hiểu với văn bản thông tin, nhất là khi bị giới hạn thời gian."),
R + "Phương pháp đọc lướt tìm thông tin": dict(
 c="Đọc lướt có hai kiểu: skimming – lướt để nắm ý chung (tiêu đề, câu đầu đoạn, kết luận), và scanning – quét tìm một thông tin cụ thể (số liệu, tên, từ khoá). Dùng đúng lúc tiết kiệm rất nhiều thời gian, nhưng không dùng cho tài liệu cần đọc kỹ.",
 ad=["Skimming: đọc tiêu đề, đề mục, câu đầu mỗi đoạn, đoạn kết – 2–5 phút cho một bài.", "Scanning: biết rõ từ khoá cần tìm, quét mắt theo hình chữ Z hoặc dùng Ctrl + F.", "Dừng lại đọc kỹ khi gặp phần liên quan.", "Tài liệu pháp lý, hợp đồng, đề thi: đọc kỹ từng câu, không đọc lướt.", "Sau khi lướt, tóm tắt 1–2 câu để biết đã nắm ý chưa."],
 vs="Mục đích đọc khác nhau cần cách đọc khác nhau; chọn đúng kỹ thuật giúp tập trung sức vào phần quan trọng."),
L + "Học tiếng Anh với phim: phụ đề tiếng Anh, xem lại một cảnh nhiều lần": dict(
 c="Xem cả bộ phim với phụ đề tiếng Việt là giải trí, không phải học. Học thật là chọn một cảnh 2–3 phút, xem với phụ đề tiếng Anh nhiều lần, ghi lại câu hay, nhại theo, rồi xem lại không phụ đề.",
 ad=["Chọn phim/series đời thường, nói rõ (phim gia đình, sitcom).", "Bật phụ đề tiếng Anh; chọn một cảnh 2–3 phút.", "Xem 3–5 lần: lần 1 hiểu nội dung, lần 2–3 chú ý từ, cách nói, lần 4–5 nhại theo.", "Ghi 3–5 câu hay vào sổ, dùng lại trong tuần.", "Xem lại cảnh không phụ đề để kiểm tra nghe hiểu."],
 vs="Lặp lại một đoạn ngắn có chủ đích giúp nhận diện âm, cách nối âm và cấu trúc câu tự nhiên – điều xem lướt cả phim không làm được."),
L + "Học ngoại ngữ: nói chuyện với người bản xứ qua ứng dụng": dict(
 c="Nói chuyện thật mới tạo được phản xạ. Ứng dụng trao đổi ngôn ngữ (HelloTalk, Tandem) hoặc gia sư trực tuyến (italki, Preply) cho cơ hội luyện nói với người bản xứ với chi phí thấp – nếu chuẩn bị trước và nhờ sửa lỗi.",
 ad=["Chọn nền tảng: trao đổi miễn phí (mình dạy tiếng Việt, họ dạy tiếng của họ) hoặc gia sư trả phí.", "Chuẩn bị chủ đề, 5–10 câu, từ vựng trước mỗi buổi.", "Nhờ người kia sửa lỗi, ghi lại câu sửa.", "Sau buổi: viết lại câu mới học, ôn bằng Anki.", "An toàn: không chia sẻ địa chỉ, tài khoản, không chuyển tiền cho người lạ."],
 vs="Giao tiếp thật buộc não truy xuất từ vựng dưới áp lực thời gian và nhận phản hồi ngay – hai điều kiện để hình thành phản xạ nói."),
L + "Học ngoại ngữ: học 1.000 từ thông dụng nhất trước": dict(
 c="Khoảng 1.000–2.000 từ thông dụng nhất chiếm phần lớn lời nói và văn bản hằng ngày. Học chúng trước – theo cụm, câu ví dụ, ôn cách quãng – mang lại hiệu quả nhanh nhất so với học từ hiếm, chuyên ngành.",
 ad=["Lấy danh sách từ thông dụng: Oxford 3000, NGSL (tiếng Anh) hoặc danh sách tần suất của ngôn ngữ đang học.", "Học 10–20 từ/ngày, mỗi từ kèm một câu ví dụ, cụm từ đi kèm.", "Ôn bằng Anki hoặc thẻ giấy theo lịch cách quãng.", "Dùng ngay trong câu nói, nhật ký, tin nhắn.", "Sau 1.000 từ đầu: học tiếp 2.000 từ kế và từ theo lĩnh vực của mình."],
 vs="Tần suất từ phân bố rất lệch (định luật Zipf): một số ít từ xuất hiện cực kỳ nhiều, nên học chúng trước giúp hiểu được phần lớn nội dung sớm nhất."),
L + "Đọc báo tiếng Anh mỗi ngày": dict(
 c="Đọc một bài báo ngắn mỗi ngày trong 10–15 phút giúp tăng vốn từ, hiểu thời sự và phản xạ đọc hiểu. Bắt đầu với nguồn dành cho người học, rồi chuyển dần sang báo thường.",
 ad=["Chọn nguồn vừa sức: News in Levels, VOA Learning English, BBC Learning English; sau đó BBC News, The Guardian, AP.", "Mỗi ngày 1 bài, 10–15 phút, cùng một giờ.", "Đọc lần 1 không tra từ, đoán ý; gạch 5 từ quan trọng, đoán nghĩa rồi mới tra.", "Tóm tắt bài bằng 3 câu tiếng Anh.", "Đưa 5 từ mới vào Anki."],
 vs="Đọc rộng (extensive reading) tăng vốn từ tự nhiên qua ngữ cảnh lặp lại; tra quá nhiều làm mất mạch và nhanh chán."),
L + "Đọc sách song ngữ khi học ngoại ngữ": dict(
 c="Sách song ngữ giúp người mới đọc được văn bản dài mà không tra từ điển liên tục: đọc bản ngoại ngữ trước, chỉ nhìn bản tiếng Việt khi bí, rồi giảm dần – cuối cùng chuyển sang sách chỉ có ngoại ngữ ở trình độ phù hợp.",
 ad=["Chọn sách vừa trình độ (truyện ngắn, sách phân cấp – graded readers).", "Đọc đoạn ngoại ngữ trước, đoán nghĩa.", "Chỉ xem bản Việt khi bí cả câu, rồi đọc lại bản ngoại ngữ.", "Ghi cụm từ hay, cấu trúc lạ.", "Sau 2–3 cuốn: chuyển sang sách phân cấp chỉ có ngoại ngữ."],
 vs="Hỗ trợ dịch giảm tải khi mới bắt đầu, giúp duy trì việc đọc đủ lâu để vốn từ tăng; cần giảm dần để không phụ thuộc."),
L + "Shadowing: nói đuổi theo người bản xứ": dict(
 c="Shadowing là nghe và nói theo người bản xứ gần như cùng lúc, bắt chước cả ngữ điệu, nhịp, nối âm. Mỗi ngày 10–15 phút với một đoạn ngắn giúp phát âm và tốc độ nói tự nhiên hơn rõ rệt.",
 ad=["Chọn đoạn ghi âm 1–2 phút, tốc độ vừa, có văn bản (podcast cho người học, đoạn hội thoại).", "Nghe 2–3 lần, đọc theo văn bản.", "Nói đuổi theo người nói (trễ khoảng nửa giây), bắt chước ngữ điệu, chỗ nhấn, chỗ ngắt.", "Ghi âm mình, so với bản gốc, sửa chỗ khác.", "Lặp một đoạn trong 3–5 ngày rồi đổi đoạn mới."],
 vs="Bắt chước trực tiếp giúp não ghép âm thanh nghe được với chuyển động miệng; ghi âm so sánh tạo vòng phản hồi để sửa."),
L + "Phát âm tiếng Anh: học bảng IPA": dict(
 c="Bảng phiên âm quốc tế IPA cho biết chính xác cách đọc của mọi từ trong từ điển. Học 44 âm của tiếng Anh một lần, sau đó tự đọc đúng từ mới mà không cần ai đọc mẫu – và tránh đọc tiếng Anh theo cách đọc tiếng Việt.",
 ad=["Học 44 âm tiếng Anh theo IPA (20 nguyên âm, 24 phụ âm) qua video có hình khẩu hình.", "Tập trung âm khó với người Việt: /θ/ (think), /ð/ (this), /ʃ/–/s/, âm cuối /s/, /t/, /d/, /k/.", "Mỗi từ mới: tra phiên âm và trọng âm, đọc to 3 lần.", "Luyện cặp từ dễ nhầm: ship – sheep, full – fool, think – sink.", "Ghi âm, so với giọng từ điển."],
 vs="Hệ ký hiệu chuẩn cho phép tự học phát âm chính xác; người Việt hay bỏ âm cuối và sai trọng âm – hai lỗi làm người nghe khó hiểu nhất."),
L + "Viết nhật ký bằng ngoại ngữ": dict(
 c="Viết 5–10 câu mỗi tối về ngày của mình bằng ngoại ngữ buộc mình dùng từ vựng chủ động và lộ ra những gì chưa biết nói. Nhờ AI hoặc người bản xứ sửa, ghi lại lỗi hay gặp là tiến bộ rất nhanh.",
 ad=["Mỗi tối viết 5–10 câu: hôm nay làm gì, cảm thấy thế nào, mai định làm gì.", "Cố dùng 2–3 từ mới học trong tuần.", "Chỗ không biết nói: viết tạm, đánh dấu, tra sau.", "Nhờ AI hoặc người bản xứ sửa, yêu cầu giải thích vì sao sai.", "Ghi danh sách lỗi hay gặp, đọc lại mỗi tuần."],
 vs="Sản xuất ngôn ngữ (viết, nói) buộc truy xuất chủ động và giúp phát hiện lỗ hổng – điều đọc, nghe thụ động không làm được (giả thuyết output – Swain)."),
L + "Đặt mục tiêu ngoại ngữ theo CEFR": dict(
 c="Khung CEFR (A1–C2) mô tả cụ thể ở mỗi trình độ mình làm được gì: A2 giới thiệu bản thân, mua sắm; B1 xử lý tình huống đi du lịch, kể chuyện; B2 thảo luận chủ đề công việc… Đặt mục tiêu theo khung này rõ ràng hơn 'muốn giỏi tiếng Anh'.",
 ad=["Làm bài kiểm tra trình độ miễn phí để biết mình đang ở đâu.", "Đọc mô tả 'có thể làm' (can-do) của trình độ tiếp theo.", "Ước lượng thời gian: mỗi cấp thường cần vài trăm giờ học có hướng dẫn.", "Chia ra số giờ mỗi tuần, chọn tài liệu theo đúng trình độ.", "Kiểm tra lại sau 3–6 tháng; thi chứng chỉ khi cần."],
 vs="Mục tiêu theo năng lực cụ thể đo được giúp chọn tài liệu đúng trình độ và thấy rõ tiến bộ."),
K + "Học toán cho người mất gốc: quay về chỗ hổng": dict(
 c="Toán xây chồng như nhà: hổng phân số thì đại số không vững, hổng đại số thì hàm số không hiểu. Người 'mất gốc' cần quay lại tìm chỗ hổng đầu tiên và vá từ đó, chứ không cố học thêm chương mới.",
 ad=["Làm bài kiểm tra chẩn đoán các lớp dưới (Khan Academy có bài theo từng kỹ năng).", "Tìm kỹ năng đầu tiên bị hổng (thường: phân số, số âm, phương trình bậc nhất).", "Học lại từ đó với bài dễ, làm đến khi đúng liên tục 8–10 bài.", "Đi lên từng bước, mỗi kỹ năng mới dựa trên kỹ năng vừa vá.", "Mỗi ngày 30–45 phút đều đặn tốt hơn học dồn cuối tuần."],
 vs="Học theo mức độ thành thạo (mastery learning – Bloom) cho thấy người học tiến bộ nhanh hơn nhiều khi chỉ chuyển bài mới sau khi đã vững bài nền."),
K + "Học kỹ năng mềm: thực hành có phản hồi": dict(
 c="Kỹ năng mềm như giao tiếp, thuyết trình, đàm phán chỉ tiến bộ khi thực hành trong tình huống thật (hoặc đóng vai) và nhận phản hồi cụ thể. Đọc sách kỹ năng mà không làm thì chỉ biết thêm, không giỏi lên.",
 ad=["Chọn một kỹ năng rất cụ thể (ví dụ: mở đầu bài nói, đặt câu hỏi khi phỏng vấn).", "Thực hành trong tình huống thật hoặc đóng vai với bạn.", "Xin phản hồi cụ thể: 'Điều gì nên giữ, điều gì nên đổi?'.", "Quay video tự xem lại.", "Sửa một điểm mỗi lần, lặp lại."],
 vs="Luyện tập có chủ đích (deliberate practice – Ericsson) cần ba yếu tố: mục tiêu cụ thể, thực hành và phản hồi ngay; thiếu phản hồi thì lặp lại cả lỗi."),
K + "Tự học lập trình cho người mới": dict(
 c="Người mới nên chọn một ngôn ngữ (Python hoặc JavaScript), học nền tảng qua khoá có bài tập, viết code mỗi ngày và làm dự án nhỏ sớm. Nhảy giữa nhiều ngôn ngữ, khoá học là lý do phổ biến nhất khiến người mới bỏ cuộc.",
 ad=["Chọn Python (dữ liệu, tự động hoá) hoặc JavaScript (web) – gắn bó ít nhất 3–6 tháng.", "Học qua khoá có bài tập: CS50, freeCodeCamp, The Odin Project.", "Viết code mỗi ngày 30–60 phút, gõ tay thay vì copy.", "Gặp lỗi: đọc thông báo lỗi, tự tìm 15–20 phút trước khi hỏi.", "Dùng AI để giải thích khái niệm, gợi ý – không để viết hộ toàn bộ bài.", "Sau 1–2 tháng bắt đầu dự án nhỏ của riêng mình."],
 vs="Kỹ năng lập trình hình thành qua việc tự viết, tự sửa lỗi nhiều lần; xem video hay để AI viết hộ tạo cảm giác hiểu nhưng không xây được kỹ năng."),
K + "Học lập trình: làm dự án nhỏ": dict(
 c="Dự án nhỏ giải quyết vấn đề của chính mình – máy tính tiền điện, ứng dụng ghi chi tiêu, trang web cá nhân – dạy nhiều hơn hàng chục giờ xem video, vì phải tự quyết định, tự sửa lỗi và hoàn thành.",
 ad=["Chọn dự án giải một vấn đề thật của mình hoặc người thân.", "Chia thành tính năng nhỏ, làm phiên bản đơn giản nhất chạy được trước.", "Làm từng tính năng, mỗi tính năng xong thì lưu (commit) lên GitHub.", "Nhờ người có kinh nghiệm xem code, góp ý.", "Hoàn thành rồi mới mở rộng; viết vài dòng mô tả dự án."],
 vs="Dự án tạo động lực (mình cần nó) và đưa ra những vấn đề thật mà bài tập không có – chính những vấn đề đó dạy kỹ năng."),
K + "Học kỹ năng thuyết trình: bắt chước người giỏi": dict(
 c="Quan sát và bắt chước người thuyết trình giỏi giúp học nhanh cách mở đầu, cấu trúc, ngắt nghỉ, cử chỉ – rồi dần biến tấu thành phong cách riêng.",
 ad=["Chọn 3 bài nói hay (TED, diễn giả mình thích) cùng thể loại mình cần.", "Phân tích: mở đầu thế nào, chia ý ra sao, chỗ nào ngừng, dùng câu chuyện, số liệu ở đâu.", "Bắt chước nói lại một đoạn 1–2 phút, quay video.", "Áp dụng 1–2 kỹ thuật vào bài nói của mình.", "Giữ giọng, câu chuyện của riêng mình – bắt chước cấu trúc, không bắt chước con người."],
 vs="Học qua quan sát (Bandura) rút ngắn thời gian thử – sai; phân tích vì sao hay giúp chuyển kỹ thuật sang tình huống của mình."),
K + "Học kỹ năng viết: viết mỗi ngày và đọc lại to": dict(
 c="Viết tốt lên nhờ viết đều và sửa, không nhờ chờ cảm hứng. Đọc to bản nháp giúp phát hiện câu lủng củng, lặp từ mà mắt bỏ qua.",
 ad=["Viết 300 chữ mỗi ngày về bất cứ chủ đề gì.", "Để qua đêm rồi mới sửa – đọc với con mắt người lạ.", "Đọc to: chỗ nào vấp, hụt hơi là chỗ cần sửa.", "Cắt từ thừa: bỏ 'rất', 'thực sự', câu lặp ý; mỗi đoạn một ý.", "Nhờ một người đọc góp ý: chỗ nào khó hiểu, chỗ nào chán."],
 vs="Viết là kỹ năng cần luyện tập đều và vòng sửa – phản hồi; khoảng cách thời gian giúp nhìn bài khách quan hơn."),
K + "Chuẩn bị bài thuyết trình ở lớp": dict(
 c="Bài thuyết trình nhóm ở lớp tốt khi phân việc rõ, có cấu trúc đơn giản (mở – 3 ý – kết), slide ít chữ và cả nhóm tập nói to trước ít nhất 2 lần có bấm giờ.",
 ad=["Phân công rõ: ai tìm tư liệu, ai làm slide, ai nói phần nào, hạn chót từng việc.", "Cấu trúc: mở đầu thu hút (câu hỏi, số liệu) – 3 ý chính – kết luận và câu hỏi thảo luận.", "Slide: mỗi slide 1 ý, tối đa khoảng 6 dòng, nhiều hình.", "Tập nói to ít nhất 2 lần, bấm giờ, chuyển phần giữa các bạn trơn tru.", "Chuẩn bị trước 3–5 câu hỏi thầy cô, bạn có thể hỏi."],
 vs="Chuẩn bị và tập trước giảm hồi hộp vì não đã quen với trình tự; cấu trúc đơn giản giúp người nghe nhớ."),
K + "Học toán: làm nhiều dạng bài, hiểu tại sao": dict(
 c="Học toán tốt cần cả hai: hiểu vì sao công thức đúng (để áp dụng linh hoạt) và luyện nhiều dạng bài trộn lẫn (để nhận ra nên dùng cách nào). Học thuộc công thức không hiểu thì gặp đề lạ là bí.",
 ad=["Tìm hiểu nguồn gốc công thức: chứng minh, hình vẽ, ví dụ cụ thể.", "Làm bài từ dễ đến khó trong cùng dạng.", "Khi đã quen: trộn nhiều dạng trong một buổi (interleaving).", "Giải thích lời giải bằng lời của mình, như đang dạy bạn.", "Ghi sổ lỗi sai: sai ở bước nào, vì sao, cách tránh."],
 vs="Luyện trộn dạng bài (Rohrer & Taylor 2007) giúp người học phân biệt khi nào dùng phương pháp nào, cho kết quả kiểm tra tốt hơn luyện từng dạng riêng."),
K + "Học nhạc cụ: luyện chậm, chính xác trước": dict(
 c="Tập nhanh khi chưa chính xác là đang luyện… lỗi. Người chơi giỏi tập chậm và đúng trước, dùng máy nhịp tăng dần tốc độ, tập đoạn ngắn khó thay vì chơi cả bài từ đầu mỗi lần.",
 ad=["Dùng máy nhịp, bắt đầu ở tốc độ chơi đúng 100%.", "Tách đoạn khó 2–4 ô nhịp, tập riêng đến khi đúng 5 lần liên tiếp.", "Tăng tốc độ 5–10% khi đã đúng liên tục.", "Tập 20–30 phút mỗi ngày tốt hơn 3 giờ một lần mỗi tuần.", "Ghi âm, nghe lại để phát hiện lỗi nhịp, lỗi tiếng."],
 vs="Kỹ năng vận động tinh hình thành qua lặp lại chính xác; tập sai nhiều lần thì cái sai được 'khắc' vào và rất khó sửa."),
K + "Học kỹ năng nói trước đám đông qua câu lạc bộ": dict(
 c="Câu lạc bộ nói trước công chúng (như Toastmasters) cho cơ hội nói thường xuyên trong môi trường an toàn, có người đánh giá góp ý theo tiêu chí. Đều đặn vài tháng là nỗi sợ giảm rõ rệt.",
 ad=["Tìm câu lạc bộ gần nhà, công ty hoặc trực tuyến; đi dự thử 1–2 buổi.", "Tham gia đều đặn (mỗi tuần hoặc 2 tuần).", "Bắt đầu với vai nói ngắn (1–2 phút ứng khẩu), rồi bài chuẩn bị 5–7 phút.", "Ghi lại góp ý, chọn sửa 1 điểm mỗi lần.", "Nhận vai đánh giá người khác – học được rất nhiều khi phân tích bài của người khác."],
 vs="Tiếp xúc lặp lại trong môi trường an toàn làm giảm lo âu (giải mẫn cảm); phản hồi theo tiêu chí giúp tiến bộ có hướng."),
K + "Học qua YouTube hiệu quả": dict(
 c="YouTube có rất nhiều bài giảng tốt, nhưng thuật toán được thiết kế để kéo mình sang video giải trí. Học hiệu quả cần chọn danh sách có lộ trình, tắt đề xuất, và dừng lại làm theo thay vì xem liền.",
 ad=["Chọn kênh uy tín, danh sách phát có lộ trình (ví dụ Khan Academy, CrashCourse, kênh của giảng viên).", "Tắt tự phát, ẩn đề xuất (dùng tiện ích chặn đề xuất nếu cần).", "Tăng tốc 1,25–1,5 với phần dễ; quay lại phần khó.", "Dừng video để làm theo, ghi chú tóm tắt bằng lời mình.", "Làm bài tập hoặc tự giải thích lại ngay sau video."],
 vs="Học chủ động (làm, ghi, tự kiểm tra) hiệu quả hơn hẳn xem thụ động; tắt đề xuất loại bỏ nguồn xao nhãng lớn nhất."),
K + "Chọn khoá học trực tuyến chất lượng": dict(
 c="Khoá học online rất nhiều và chất lượng chênh lệch lớn. Trước khi trả tiền, kiểm tra người dạy, đề cương có bài tập – dự án, đánh giá thật, bài học thử và chính sách hoàn tiền; tránh khoá hứa 'làm giàu nhanh', 'thành thạo trong 7 ngày'.",
 ad=["Xem người dạy: có kinh nghiệm thực tế, sản phẩm, học trò thành công thật không.", "Đề cương: có bài tập, dự án, phản hồi không – hay chỉ video.", "Đọc đánh giá trên nhiều nguồn, ưu tiên đánh giá có chi tiết.", "Học thử bài miễn phí, xem cách giảng có hợp mình không.", "Đọc chính sách hoàn tiền; tránh khoá hứa hẹn thu nhập, ép mua gấp."],
 vs="Một vài bước kiểm tra trước tránh lãng phí tiền và thời gian – thứ quý hơn tiền khi học."),
K + "Tự học trực tuyến: hoàn thành khoá học": dict(
 c="Phần lớn người đăng ký khoá online không học hết. Thứ giúp đi đến cùng không phải ý chí mà là cấu trúc: lịch học cố định, hạn chót từng phần, học cùng người khác, làm bài tập và công khai tiến độ.",
 ad=["Ghi giờ học vào lịch tuần như cuộc hẹn không được huỷ.", "Đặt hạn chót cho từng chương, viết ra giấy.", "Học cùng bạn hoặc tham gia nhóm học viên của khoá.", "Làm hết bài tập, dự án – đó là phần đáng tiền nhất.", "Chia sẻ tiến độ công khai mỗi tuần (nhóm bạn, mạng xã hội).", "Chỉ mua khoá mới khi đã xong khoá cũ."],
 vs="Cam kết công khai và cấu trúc bên ngoài thay thế cho áp lực của lớp học truyền thống, giúp tỷ lệ hoàn thành cao hơn."),
K + "Học bằng âm thanh: podcast và sách nói tốc độ 1,25": dict(
 c="Podcast, sách nói tận dụng thời gian di chuyển, nấu ăn, tập thể dục để học thêm. Tăng tốc 1,25–1,5 với nội dung dễ, ghi lại ý hay bằng giọng nói và nghe lại phần quan trọng thì mới nhớ được.",
 ad=["Chọn nội dung hợp lúc nghe: chuyện kể, phỏng vấn khi lái xe; nội dung cần tập trung khi đi bộ, làm việc nhà.", "Tăng tốc độ 1,25–1,5 với nội dung dễ.", "Ghi chú bằng giọng nói (điện thoại) khi nghe ý hay.", "Nghe lại phần quan trọng; cuối tuần tóm tắt 3 ý đã học.", "Khi lái xe ở đường phức tạp: tạm dừng nghe."],
 vs="Tận dụng thời gian 'chết' tăng tổng lượng học; nhưng nghe thụ động dễ quên nên cần thêm bước ghi và nhắc lại."),
K + "Học nhóm hiệu quả": dict(
 c="Học nhóm hiệu quả khi nhóm nhỏ (3–5 người), mỗi buổi có mục tiêu rõ, mỗi người chuẩn bị trước một phần và giải thích cho nhau. Thiếu những điều đó, học nhóm dễ thành buổi tán gẫu.",
 ad=["Nhóm 3–5 người, cùng mục tiêu, trình độ không quá chênh lệch.", "Mỗi buổi có mục tiêu cụ thể (ví dụ: xong chương 4, giải 10 bài).", "Mỗi người chuẩn bị trước một phần để giảng lại.", "Giải thích cho nhau, đặt câu hỏi, đố nhau.", "Điện thoại để xa; 10 phút cuối tổng kết và giao việc buổi sau."],
 vs="Giải thích cho người khác buộc mình tổ chức lại kiến thức (hiệu ứng người dạy), và câu hỏi của bạn bè lộ ra lỗ hổng."),
K + "Học bằng tranh luận với bạn": dict(
 c="Tranh luận có cấu trúc giúp hiểu sâu vì phải tìm bằng chứng bảo vệ quan điểm và phản biện quan điểm ngược lại. Đổi phía tranh luận còn giúp thấy vấn đề từ nhiều góc.",
 ad=["Chọn vấn đề có nhiều quan điểm hợp lý (ví dụ trong môn sử, văn, kinh tế).", "Mỗi người chuẩn bị bảo vệ một phía, có lập luận và bằng chứng.", "Tranh luận theo lượt, có giới hạn thời gian.", "Đổi phía, bảo vệ quan điểm vừa phản bác.", "Cùng tổng kết: điểm mạnh, yếu của mỗi phía, điều học được."],
 vs="Phải bảo vệ và phản biện buộc xử lý thông tin sâu và rèn tư duy phản biện; đổi phía giảm thiên kiến."),
K + "Học kỹ năng bằng bắt chước rồi biến tấu": dict(
 c="Nhiều người viết, hoạ sĩ, nhạc sĩ giỏi bắt đầu bằng việc bắt chước kỹ tác phẩm mẫu, phân tích vì sao hay, rồi biến tấu dần thành phong cách riêng. Bắt chước để học là chính đáng; nhận là của mình thì không.",
 ad=["Chọn tác phẩm mẫu ở trình độ cao hơn mình một chút.", "Bắt chước chi tiết (chép lại đoạn văn, vẽ lại, chơi lại).", "Phân tích: vì sao hay – cấu trúc, nhịp, màu, cách dùng từ.", "Biến tấu: giữ kỹ thuật, đổi nội dung theo ý mình.", "Khi chia sẻ bản bắt chước: ghi rõ nguồn."],
 vs="Bắt chước giúp nội hoá kỹ thuật của người giỏi; biến tấu là bước chuyển từ học sang sáng tạo."),
E + "Học qua dạy học sinh nhỏ hơn": dict(
 c="Khi trẻ giảng lại bài cho em nhỏ, bố mẹ hoặc bạn, trẻ phải sắp xếp lại kiến thức và tìm ví dụ dễ hiểu – nhờ đó hiểu sâu hơn và tự tin hơn. Bố mẹ đóng vai 'học trò tò mò' rất hiệu quả.",
 ad=["Mỗi tối, mời con 'dạy' bố mẹ 5 phút một điều vừa học.", "Hỏi như học trò: 'Vì sao lại thế?', 'Cho ví dụ đi'.", "Khuyến khích con dùng hình vẽ, đồ vật minh hoạ.", "Khen cách giải thích rõ, không chỉ khen đúng sai.", "Tổ chức nhóm học nhỏ cho anh chị em, bạn bè."],
 vs="Hiệu ứng người dạy (protégé effect): chuẩn bị để dạy và giải thích làm người học xử lý kiến thức sâu hơn học cho mình."),
E + "Thời điểm học tốt nhất cho trẻ": dict(
 c="Trẻ học tốt khi đã ăn nhẹ, đã vận động và không quá mệt. Vừa đi học về đói và mệt mà bắt ngồi vào bàn ngay, hoặc học sát giờ ngủ, thì hiệu quả thấp và dễ cáu.",
 ad=["Sau giờ học ở trường: cho trẻ nghỉ 30–60 phút, ăn nhẹ, chạy nhảy.", "Học vào chiều sớm hoặc đầu buổi tối, cố định giờ.", "Chia thành phiên 20–25 phút, nghỉ 5 phút (trẻ nhỏ ngắn hơn).", "Không học trong 1 giờ trước khi ngủ; giờ đó đọc sách nhẹ.", "Cuối tuần: học buổi sáng khi trẻ tỉnh táo."],
 vs="Đói, mệt, thiếu vận động làm giảm khả năng tập trung và tự kiểm soát ở trẻ; ngủ đủ giúp củng cố những gì đã học."),
E + "Học theo dự án thực tế cho trẻ": dict(
 c="Dự án thực tế – trồng cây, nấu một món, làm mô hình, lập ngân sách chuyến đi – giúp trẻ dùng kiến thức toán, đọc, khoa học vào việc thật, nhờ đó hứng thú và nhớ lâu hơn.",
 ad=["Chọn dự án theo sở thích của trẻ (vật nuôi, nấu ăn, xây dựng, du lịch).", "Gắn với môn học: đo lường, tính tiền (toán), đọc hướng dẫn (văn), quan sát (khoa học).", "Để trẻ tự lập kế hoạch, bố mẹ chỉ hỏi gợi ý.", "Ghi chép, chụp ảnh quá trình.", "Trẻ trình bày kết quả cho cả nhà vào cuối tuần."],
 vs="Học qua dự án tạo động lực nội tại và giúp kiến thức chuyển giao sang tình huống thật."),
E + "Đọc hiểu đề bài trước khi làm": dict(
 c="Rất nhiều lỗi sai của trẻ là do đọc sai đề, bỏ sót dữ kiện hoặc trả lời nhầm câu hỏi – không phải vì không biết làm. Tập thói quen đọc đề 2 lần, gạch chân và nói lại đề bằng lời mình.",
 ad=["Đọc đề 2 lần: lần 1 hiểu tình huống, lần 2 tìm dữ kiện.", "Gạch chân con số, dữ kiện; khoanh tròn yêu cầu (tìm gì, đơn vị gì).", "Nói lại đề bằng lời của mình cho bố mẹ nghe.", "Làm xong: đọc lại câu hỏi, kiểm tra đã trả lời đúng cái được hỏi chưa, đơn vị đúng chưa.", "Ghi lỗi 'đọc sai đề' vào sổ lỗi để nhắc mình."],
 vs="Pólya đặt 'hiểu bài toán' là bước đầu tiên của giải toán; nhiều lỗi được loại bỏ chỉ nhờ dành thêm 1 phút đọc đề."),
E + "Học lịch sử, địa lý: kể thành câu chuyện": dict(
 c="Mốc năm rời rạc rất khó nhớ; câu chuyện có nhân vật, nguyên nhân – diễn biến – kết quả thì dễ nhớ và hiểu. Kết hợp dòng thời gian, bản đồ, phim tài liệu, tham quan di tích để kiến thức 'sống' hơn.",
 ad=["Kể sự kiện như một câu chuyện: ai, ở đâu, vì sao, chuyện gì xảy ra, kết quả, bài học.", "Vẽ dòng thời gian lớn dán tường, thêm sự kiện mỗi tuần.", "Xem bản đồ khi học sự kiện; địa lý: vẽ lại bản đồ từ trí nhớ.", "Xem phim tài liệu, đọc truyện lịch sử phù hợp lứa tuổi.", "Đi bảo tàng, di tích; nhờ trẻ làm 'hướng dẫn viên' cho gia đình."],
 vs="Não người nhớ câu chuyện tốt hơn danh sách vì có quan hệ nhân quả và cảm xúc; liên hệ không gian (bản đồ) thêm một kênh ghi nhớ."),
}
