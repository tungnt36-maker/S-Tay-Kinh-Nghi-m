# -*- coding: utf-8 -*-
VIS = {
"1. Lợi ích – Năng lực – Ý định": dict(
 ch=[("Lợi ích (đổi rất chậm)", "an ninh, sự tồn tại của chế độ, tăng trưởng, uy tín"),
     ("Năng lực (đổi chậm)", "tiền, quân đội, công nghệ, thời gian, sự ủng hộ trong nước"),
     ("Ý định (đổi nhanh)", "lời tuyên bố, phát ngôn – dễ thay đổi"),
     ("Dự đoán", "lợi ích + năng lực → hành động có khả năng nhất"),
     ("Ví dụ 2022", "Nga tuyên bố 'không có ý định tấn công' nhưng năng lực tập trung sát biên giới – năng lực nói thật hơn lời")]),
"Thắng mà không cần đánh": dict(
 bar=dict(t="Thứ bậc chiến lược của Tôn Tử (cao → thấp)", d=[("Phá mưu đồ của đối phương (phạt mưu)", 4, "#0f766e"), ("Phá liên minh (phạt giao)", 3, "#1d6fb8"), ("Đánh quân (phạt binh)", 2, "#e0a100"), ("Đánh thành (công thành)", 1, "#c8102e")],
          note="thứ tự ưu tiên, không phải số đo"),
 ch=[("Biết người", "lợi ích, điểm yếu, ý đồ của đối phương"), ("Biết ta", "sức mạnh và giới hạn của mình"), ("Tạo thế", "hoàn cảnh để lực nhỏ tạo tác động lớn"), ("Đánh chỗ yếu", "tránh thực, đánh hư"), ("Kết thúc nhanh", "chiến tranh kéo dài làm kiệt quệ quốc gia")]),
"Trung Quốc chơi cờ vây": dict(
 tl=[("221 TCN", "Tần Thuỷ Hoàng thống nhất Trung Quốc"), ("1793", "Phái đoàn Macartney (Anh) bị từ chối giao thương bình đẳng"), ("1839–1842", "!Chiến tranh Nha phiến – mở đầu 'thế kỷ ô nhục'"),
     ("1949", "!Nhà nước Cộng hoà Nhân dân Trung Hoa thành lập"), ("1969", "Xung đột biên giới Trung – Xô"), ("7/1971", "!Kissinger bí mật tới Bắc Kinh"), ("1978", "!Đặng Tiểu Bình cải cách mở cửa"), ("2011", "'On China' xuất bản")],
 ch=[("Cờ vua (phương Tây)", "quyết chiến, bắt vua, thắng tuyệt đối"), ("Cờ vây (Trung Quốc)", "bao vây dần, tích luỹ lợi thế tương đối"), ("Tư duy dài hạn", "tính bằng thế hệ, không bằng nhiệm kỳ"),
     ("Ký ức lịch sử", "'thế kỷ ô nhục' 1839–1949 nuôi chủ nghĩa dân tộc"), ("Hàm ý", "theo dõi những 'quân cờ' nhỏ được đặt dần, không chỉ trận lớn")]),
"Chiến lược 3 giai đoạn": dict(
 tl=[("1989–1991", "!Cú sốc: Thiên An Môn, vùng Vịnh, Liên Xô sụp"), ("1989–2008", "Giai đoạn 1 – Làm cùn: tàu ngầm, tên lửa chống hạm, thuỷ lôi"),
     ("2008", "!Cú sốc: khủng hoảng tài chính Mỹ"), ("2008–2016", "Giai đoạn 2 – Xây dựng: tàu sân bay, đảo nhân tạo, AIIB, Vành đai và Con đường"),
     ("2016", "!Cú sốc: Brexit, bầu cử Mỹ"), ("2017–nay", "Giai đoạn 3 – Mở rộng: công nghệ, tiêu chuẩn, hiện diện toàn cầu (Djibouti 2017)")],
 ch=[("Làm cùn", "hạn chế sức mạnh đối thủ ở gần mình – vũ khí rẻ, phòng thủ"), ("Xây dựng", "tạo công cụ và trật tự khu vực của riêng mình"), ("Mở rộng", "vươn ra toàn cầu"), ("Bằng chứng", "nhìn vào năng lực được đầu tư, không chỉ lời nói")]),
"Phiếu phân tích sự kiện": dict(
 ch=[("1–2. Sự kiện & tảng băng", "sự thật; ngòi nổ hay nguyên nhân?"), ("3–4. Các bên & tiền lệ", "lợi ích – năng lực – ý định; tỷ lệ nền"),
     ("5–7. Hệ quả", "bậc 1 → 2 → 3; kênh vào Việt Nam; ai được – ai mất"), ("8–9. Kịch bản & dự báo", "2–3 kịch bản, chỉ báo sớm, dự báo có %"),
     ("10. Hành động", "việc tôi làm; điều gì làm tôi đổi ý")]),
"Nhật ký dự báo & chấm điểm Brier": dict(
 bar=dict(t="Điểm Brier trung bình – mức tham khảo (càng thấp càng tốt)", d=[("Rất tốt", 0.10, "#0f766e"), ("Tốt", 0.15, "#0f766e"), ("Khá", 0.20, "#1d6fb8"), ("Luôn đoán 50%", 0.25, "#e0a100"), ("Quá tự tin, hay sai", 0.40, "#c8102e")],
          note="mức tham khảo, tuỳ độ khó câu hỏi")),
"Lịch luyện tập": dict(
 ch=[("Hằng ngày – 15 phút", "đọc 2 nguồn khác góc nhìn; 1 dòng 'điều bất ngờ nhất'"), ("Hằng tuần – 1 giờ", "1 phiếu phân tích; 2–3 dự báo %; cập nhật 6 chỉ số"),
     ("Hằng tháng – 1 giờ", "chấm dự báo đến hạn; đọc lại 1 mục trong sổ"), ("Hằng quý – nửa ngày", "tổng kết điểm Brier; cập nhật 5 kịch bản; đọc 1 cuốn sách")]),
}
