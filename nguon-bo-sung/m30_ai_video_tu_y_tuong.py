# -*- coding: utf-8 -*-
# Mục Dùng AI, nhóm "⑪ Làm video TikTok bằng Claude": Bài 7 – từ video hay của người khác tới video của mình.
# Bài nằm CUỐI mảng T (link #meo-N cũ không đổi); mảng XEP trong index.html đưa nó về ngay sau Bài 6 khi hiện danh sách.
# Chạy: python3 nguon-bo-sung/m30_ai_video_tu_y_tuong.py (chạy lại thì thay bài cũ), rồi tach_file.py --don
import json
from m24_ly_gia_thanh_buffett import INDEX, DO, XANH, TIM, LAM, vien, khung, ul, bang, so_do
from m25_khong_mat_tien_huyen_thoai import MO, rut_ra
from m29_ai_ong_chu_chuyen_gia import lenh, GOC, GHIM


def cau(ten, *dong):
    return f'<div style="margin:12px 0 5px"><b>{ten}</b></div>' + lenh(*dong)


h = MO + "".join([
    so_do((TIM, "🎯 Bản chất", "Video hay của người khác cho mình ý tưởng. Quan điểm, ví dụ và cách kể phải là của mình"),
          (DO, "❌ Hay sai", "Chỉ đọc lại tin tức nên nhàm. Hoặc bê nguyên lời người ta, đổi vài chữ rồi đăng"),
          (XANH, "✅ Làm đúng", "Video ra chữ → rút tư duy → thêm quan điểm mình → kịch bản → dựng → giọng đọc → đăng"),
          (LAM, "💡 Vì sao hiệu quả", "Ý đã có người xem kiểm chứng là hấp dẫn, còn góc nhìn riêng làm video không giống ai")),
    khung(TIM, "🎬 Chín bước, từ video người ta tới video của mình", bang(["Bước", "Làm gì", "Công cụ"], [
        ["1. Chọn video", "Tìm video phân tích hay, nhiều người bàn luận. Nên lấy 2–3 video cùng chủ đề", "TikTok, YouTube, Facebook"],
        ["2. Lấy video", "Tải về để nghe lại. Video chủ kênh không cho tải thì xem trực tiếp, bật phụ đề và ghi ý chính", "Nút Lưu video, phần mềm tải"],
        ["3. Video ra chữ", "Chuyển lời nói thành bản chữ, sửa lại tên riêng và con số nghe nhầm", "Phần mềm chuyển giọng nói thành chữ"],
        ["4. Rút tư duy", "Đưa bản chữ vào Gemini, bảo nó viết báo cáo phân tích tư duy đằng sau", "Gemini"],
        ["5. Thêm ý mình", "Mình đồng ý chỗ nào, không đồng ý chỗ nào, chuyện thật của mình là gì", "Chính mình"],
        ["6. Làm video", "Đưa ý chính cho Claude làm video chuyên nghiệp, đẳng cấp chuyên gia", "Claude"],
        ["7. Chỉnh cho viral", "Câu mở đầu, ảnh bìa, phông chữ, màu sắc theo thương hiệu của mình", "Claude"],
        ["8. Ghép giọng", "Lấy lời đọc sang Vbee ra file tiếng, gửi lại để ghép và căn phụ đề, rồi xuất video", "Vbee, Claude"],
        ["9. Viết bài đăng", "Bài phân tích ngắn gọn kèm hashtag cho Facebook, TikTok", "Claude"]])),
    khung(LAM, "🧠 Bước 5 là bước ăn tiền", "Bỏ qua bước này thì video chỉ là bản chép lại. Trả lời bốn câu rồi gửi cho Claude:" + ul(
        "Tôi <b>đồng ý</b> với ý nào nhất, vì sao?",
        "Tôi <b>không đồng ý</b> hoặc thấy <b>thiếu</b> chỗ nào?",
        "Tôi có <b>chuyện thật, con số thật</b> nào để kể?",
        "Người xem của tôi <b>làm được gì ngay</b> sau khi xem?")),
    khung(XANH, "📋 Câu lệnh chép về dùng, theo thứ tự",
        cau("1 · Gemini: rút tư duy từ bản chữ", "[dán bản chữ]", "Viết báo cáo phân tích tư duy đằng sau nội dung này: ý cốt lõi, lập luận, chỗ mạnh, chỗ yếu, điều chưa có bằng chứng.",
            "Chỉ lấy ý, không dùng lại câu chữ gốc. Số liệu nào cần kiểm tra thì liệt kê riêng.") +
        cau("2 · Claude: làm video", "[dán ý chính] + Quan điểm của tôi: [...]. Chuyện thật của tôi: [...].",
            "Dựa vào những ý này, làm một video chuyên nghiệp, đẳng cấp chuyên gia. Dọc 9:16, 60–90 giây.",
            "Quan điểm của tôi là trục chính. Viết lời mới hoàn toàn, tự tìm nguồn kiểm lại số liệu.") +
        cau("3 · Claude: mở đầu và bìa", "Cho 5 câu mở đầu và 3 mẫu bìa thật viral mà vẫn đúng nội dung.",
            "Giữ thương hiệu của tôi: màu [...], phông [...], logo [...]. Chọn mẫu mạnh nhất, nói lý do rồi sửa luôn.") +
        cau("4 · Claude: lời đọc và ghép tiếng", "Viết lời đọc cho Vbee, một khối liền, số viết thành chữ, không viết tắt.",
            "(Có file tiếng rồi thì gửi lại) Ghép tiếng này vào, căn cảnh và phụ đề theo giọng, xuất video.") +
        cau("5 · Claude: bài đăng", "Viết bài phân tích ngắn gọn về video này để đăng Facebook, và một chú thích ngắn cho TikTok.",
            "Kết bằng một câu hỏi để người xem bình luận. Tối đa 5 hashtag sát chủ đề.")),
    vien(DO, "⚠️ Làm lại ý tưởng, không chép lại video", ul(
        "Qua Gemini rồi Claude thì câu chữ sẽ khác, nhưng <b>khác chữ chưa chắc là của mình</b>. Cái làm nó thành của mình là quan điểm, ví dụ, số liệu mình thêm vào.",
        "Không dùng lại hình, tiếng, giọng nói của video gốc. Không chép nguyên bố cục từng câu.",
        "Lấy một luận điểm riêng của ai thì nói rõ là học từ người đó.",
        "Người ta nói hay chưa chắc đã đúng. Số liệu phải tìm lại nguồn gốc rồi mới đăng.",
        "Hình hoặc giọng do AI làm thì bật nhãn AI khi đăng.")),
    vien(TIM, "🔎 Tự kiểm tra trước khi đăng", ul(
        "Đặt hai video cạnh nhau: người lạ có bảo là chép không?",
        "Bỏ hết phần của người ta đi, video của mình còn lại gì?",
        "Ba giây đầu có làm mình muốn xem tiếp không?")),
    rut_ra("Mượn ý để khởi động, thêm quan điểm để thành của mình, để Claude lo phần dựng.",
           "Mình đang phân tích hay chỉ đang đọc lại tin?", "Trong video này, câu nào chỉ mình mới nói được?"),
]) + "</div>"

NHOM = "⑪ Làm video TikTok bằng Claude · "
BAI = ["ai", NHOM + "Bài 7 – Biến ý tưởng từ video hay thành video của mình: video ra chữ → Gemini rút tư duy → Claude dựng → Vbee đọc → đăng",
       "Video chỉ đọc tin tức thì dễ nhàm. Cách khác: chọn video phân tích hay, chuyển lời ra chữ, nhờ Gemini rút ra tư duy, thêm quan điểm của mình rồi đưa Claude dựng thành video chuyên nghiệp. Sau đó chỉnh câu mở đầu, bìa cho viral, ghép giọng đọc, xuất video và viết bài đăng. Mượn ý tưởng thôi, còn góc nhìn phải là của mình.",
       ["Chọn 2–3 video hay cùng chủ đề, chuyển lời ra chữ.",
        "Đưa Gemini viết báo cáo phân tích tư duy, chỉ lấy ý.",
        "Thêm quan điểm và chuyện thật của mình.",
        "Đưa Claude dựng video, chỉnh câu mở đầu, bìa, màu thương hiệu.",
        "Ghép giọng Vbee, xuất video, xin bài đăng và hashtag."],
       "Ý tưởng đã được người xem chứng minh là hấp dẫn, cộng với góc nhìn riêng, nên video vừa cuốn vừa không giống ai.",
       "Sai lầm hay gặp: bê nguyên lời, hình, tiếng của người ta; bỏ qua bước thêm quan điểm; tin luôn số liệu trong video gốc; quên nhãn AI.",
       "Ghi chép riêng của người viết sổ tay khi làm video cùng Gemini, Claude và Vbee (12/2026)", h]

# Xếp: [đầu tên bài cần dời, đầu tên bài đứng ngay trước nó]
XEP = 'const XEP=[["%sBài 7","%sBài 6"]];\n' % (NHOM, NHOM)
CU = GHIM[len(GOC):]          # else GHIM.forEach(...);
MOI = "else{" + CU[len("else "):] + ('XEP.forEach(([a,b])=>{const f=n=>LIST.findIndex(i=>T[i][1].startsWith(n)),k=f(a);'
                                      'if(k<0||f(b)<0)return;const g=LIST.splice(k,1)[0];LIST.splice(f(b)+1,0,g)})}')

if __name__ == "__main__":
    s = INDEX.read_text(encoding="utf-8")
    i = s.index("const T=") + 8
    d, e = json.JSONDecoder().raw_decode(s[i:])
    dau, duoi = s[:i], s[i + e:]
    if "const XEP=" not in duoi:
        assert duoi.count(GHIM) == 1
        duoi = duoi.replace(GHIM, GOC + MOI).replace("const GHIM=", XEP + "const GHIM=")
    k = next((n for n, t in enumerate(d) if t[1].startswith(NHOM + "Bài 7")), None)
    if k is None:
        d.append(BAI); k = len(d) - 1
    else:
        d[k] = BAI
    INDEX.write_text(dau + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + duoi, encoding="utf-8")
    print("bài", k, "tổng", len(d))
