# -*- coding: utf-8 -*-
"""Tiện ích chạy CUỐI pipeline (12/2026):
 (a) chèn đoạn JS mở mẹo theo tên (thẻ có data-ttl = tiền tố tên mẹo) – dùng cho 'Đọc tiếp' và Lộ trình đọc;
 (b) thêm khung '🔗 Đọc tiếp' nối các chủ đề trùng ý nằm ở nhiều mục;
 (c) cập nhật nguồn pháp lý: NĐ 13/2023 → Luật Bảo vệ dữ liệu cá nhân 2025; ghi chú luật đất đai/nhà ở/KD BĐS sửa đổi (hiệu lực 1/7/2027);
 (d) thẻ meta SEO trong <head>;
 (e) kiểm tra mọi liên kết data-ttl đều trỏ tới mẹo có thật.
Chạy lại không trùng."""
import html
import json
import re
import sys
from pathlib import Path

INDEX = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "index.html"
URL = "https://tungnt36-maker.github.io/S-Tay-Kinh-Nghi-m/"
e = lambda s: html.escape(str(s), quote=True)

JS = ('/*doctiep*/document.addEventListener("click",function(ev){var a=ev.target.closest&&ev.target.closest("[data-ttl]");if(!a)return;'
      'ev.preventDefault();var p=a.getAttribute("data-ttl");var i=T.findIndex(function(t){return t[1]===p});'
      'if(i<0)i=T.findIndex(function(t){return t[1].indexOf(p)===0});if(i>=0)openTip(i)});\n')

SEO = ('<!--seo--><meta name="description" content="Sổ tay mẹo vặt tiếng Việt: gần 4.000 mẹo đã kiểm chứng về sức khoẻ, tiền bạc, pháp luật đời sống, '
       'bán hàng, thương hiệu cá nhân, vĩ mô, kỹ năng sống – mỗi mẹo có bản chất, cách làm, sai lầm hay gặp, nguồn và hình minh hoạ.">'
       '<meta name="keywords" content="mẹo vặt, kinh nghiệm sống, sức khoẻ, tài chính cá nhân, pháp luật đời sống, bán hàng, thương hiệu cá nhân, vĩ mô, kỹ năng sống">'
       f'<link rel="canonical" href="{URL}">'
       '<meta property="og:type" content="website"><meta property="og:locale" content="vi_VN">'
       '<meta property="og:title" content="Sổ tay mẹo vặt – kinh nghiệm sống đã kiểm chứng">'
       '<meta property="og:description" content="Gần 4.000 mẹo: bản chất vấn đề, cách làm, sai lầm hay gặp, nguồn tham khảo.">'
       f'<meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}icon-512.png">'
       '<meta name="twitter:card" content="summary">'
       '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"Sổ tay mẹo vặt","inLanguage":"vi",'
       f'"url":"{URL}"' + '}</script>')

# Cụm chủ đề trùng ý: (tên cụm, [(mục, tiền tố tên hoặc ""), ...] là thành viên, [(nhãn, tiền tố tên mẹo đích), ...])
CUM = [
 ("thở bụng & giọng nói",
  [("kynang", "Giọng nói & thở bụng – bản chất"), ("kynang", "Thở bụng & giọng nói"), ("kynang", "Nói hay & nhấn trọng âm"), ("kynang", "Hơi thở"),
   ("r_khachhang", "Giọng bụng & tự tin khi live"), ("r_khachhang", "Tâm lý & giọng khi live")],
  [("Học bằng hình: thở bụng và nói bằng hơi bụng (có video)", "Giọng nói & thở bụng – bản chất · Học bằng hình"),
   ("Bản chất: giọng nói = hơi thở + cộng hưởng (12 bài)", "Giọng nói & thở bụng – bản chất · Bản đồ"),
   ("Luyện thêm: thả lỏng, phát âm, nói lâu không mệt (5 bài)", "Thở bụng & giọng nói · "),
   ("Nói hay & nhấn trọng âm (7 bài)", "Nói hay & nhấn trọng âm · "),
   ("Hơi thở hạ căng thẳng", "Hơi thở · "),
   ("Giọng bụng & tự tin khi livestream", "Giọng bụng & tự tin khi live · ")]),
 ("chăn gối",
  [("tinhduc", "Kỹ năng chăn gối – bản chất & luyện tập"), ("tinhduc", "Kéo dài & kiểm soát"), ("tinhduc", "Đồng thuận & kết nối"), ("r_changoi", "")],
  [("Bản chất & luyện tập (12 bài, kiểm nghiệm 59 video)", "Kỹ năng chăn gối – bản chất & luyện tập · Bản đồ"),
   ("Đồng thuận & kết nối", "Đồng thuận & kết nối · "),
   ("Ghi chép chăn gối (28 bài)", "Mục tiêu: cô ấy thoả mãn")]),
 ("kiếm tiền",
  [("vande", "Tư duy kiếm tiền"), ("taotien", ""), ("r_lamgiau", "Dòng tiền")],
  [("Tư duy kiếm tiền: 7 cách & thang kiếm tiền", "Tư duy kiếm tiền · Kiếm tiền là"),
   ("Bản chất của tiền", "Bản chất của tiền · "),
   ("8 cách tạo ra tiền", "8 cách tạo ra tiền · "),
   ("Dòng tiền thụ động", "Dòng tiền thụ động · "),
   ("Dòng tiền doanh nghiệp nhỏ", "Hiểu dòng tiền · ")]),
 ("giảm cân",
  [("suckhoe", "Giảm cân"), ("dinhduong", "Giảm cân"), ("dinhduong", "Chế độ ăn & giảm cân")],
  [("Công thức giảm cân: calo + đạm + 10.000 bước", "Giảm cân · Công thức giảm cân"),
   ("Giảm cân bền vững (dinh dưỡng)", "Giảm cân · Giảm cân bền vững"),
   ("Chế độ ăn & giảm cân", "Chế độ ăn & giảm cân · ")]),
 ("thương hiệu, video & livestream",
  [("th_bando", ""), ("th_viral", ""), ("r_khachhang", "Video câu khách"), ("r_khachhang", "Livestream"), ("r_khachhang", "Thương hiệu & phễu"), ("r_lamgiau", "Định vị")],
  [("Bản đồ thương hiệu cá nhân", "Bắt đầu từ đây · Thương hiệu cá nhân trong 1 trang"),
   ("Video gây chú ý & thảo luận", "Ghi chép thực chiến · Kiểm nghiệm ghi chép làm video"),
   ("Video câu khách (ghi chép)", "Video câu khách · "),
   ("Livestream nói gì để chốt", "Livestream nói gì để chốt · "),
   ("Bán hàng giá trị cao", "Bắt đầu từ đây · Bán hàng giá trị cao trong 1 trang")]),
 ("phong thuỷ",
  [("phongthuy", "")],
  [("Phong thuỷ: phần nào có lý, phần nào chỉ là niềm tin", "Hiểu đúng · Phong thủy nhà ở: phần nào có lý")]),
]
GHI_PT = "Cách đọc mục này: phần có cơ sở là ánh sáng, gió, an toàn, công năng; phần theo tuổi, mệnh, hướng là tín ngưỡng – tham khảo khi các lựa chọn thực tế ngang nhau."

LUAT_BDS = re.compile(r"Luật Đất đai 2024|Luật Nhà ở 2023|Kinh doanh bất động sản 2023|Luật Kinh doanh BĐS 2023")
GHI_BDS = " – lưu ý: Luật Đất đai, Luật Nhà ở, Luật Kinh doanh BĐS sửa đổi đã được Quốc hội thông qua tháng 11/2026, hiệu lực từ 1/7/2027 – kiểm tra quy định mới khi giao dịch sau mốc này"


def box(cum, links, note=""):
    a = "".join(f'<a href="#" data-ttl="{e(p)}" style="display:block;padding:5px 0;color:#1d6fb8;font-weight:600;text-decoration:none">→ {e(n)}</a>' for n, p in links)
    nt = f'<span style="display:block;font-size:14px;color:var(--mute);margin-bottom:4px">{e(note)}</span>' if note else ""
    return (f'<div data-doctiep="1" style="border:1px dashed var(--line);border-radius:10px;padding:10px 12px;background:var(--bg)">'
            f'<b style="display:block;margin-bottom:4px">🔗 Đọc tiếp – cùng chủ đề {e(cum)}</b>{nt}{a}</div>')


def main():
    h = INDEX.read_text(encoding="utf-8")
    # (a) JS
    if "/*doctiep*/" not in h:
        k = h.index("drawChips();drawGrid();route();\n}\n</script>")
        h = h[:k] + JS + h[k:]
    # (d) đã bỏ SEO cho GitHub (12/2026): gỡ khối thẻ cũ nếu còn
    if "<!--seo-->" in h:
        k = h.index("<!--seo-->")
        j = h.index("</script>", k) + len("</script>")
        h = h[:k] + h[j:]
        h = h.replace("<title>Sổ tay mẹo vặt – gần 4.000 mẹo kinh nghiệm sống đã kiểm chứng</title>", "<title>Sổ tay mẹo vặt</title>", 1)
    a = h.index("const T=") + 8
    T, end = json.JSONDecoder().raw_decode(h[a:])
    names = [t[1] for t in T]
    # (b) Đọc tiếp
    n_box = 0
    for t in T:
        t[7] = re.sub(r'<div data-doctiep="1".*?</div>', "", t[7], flags=re.S)
        for cum, mem, hubs in CUM:
            sub = t[1].split(" · ")[0] if " · " in t[1] else ""
            if not any(t[0] == c and (p == "" or sub == p or t[1].startswith(p)) for c, p in mem):
                continue
            links = [(n, p) for n, p in hubs if not t[1].startswith(p)]
            if not links:
                continue
            k = t[7].rfind("</div>")
            t[7] = t[7][:k] + box(cum, links, GHI_PT if cum == "phong thuỷ" else "") + t[7][k:]
            n_box += 1
            break
    # (c) pháp lý
    n13 = nbds = 0
    for t in T:
        if "Nghị định 13/2023" in t[6] and "Luật Bảo vệ dữ liệu cá nhân 2025" not in t[6]:
            t[6] = re.sub(r"Nghị định 13/2023(/NĐ-CP)?", "Luật Bảo vệ dữ liệu cá nhân 2025 (hiệu lực 1/1/2026, thay Nghị định 13/2023)", t[6])
            n13 += 1
        if (not t[0].startswith("vm_")) and "1/7/2027" not in t[6] and LUAT_BDS.search(" ".join([t[2], " ".join(t[3]), t[4], t[6], t[7]])):
            t[6] = t[6] + GHI_BDS
            nbds += 1
    # (e) kiểm tra liên kết
    bad = set()
    for t in T:
        for p in re.findall(r'data-ttl="([^"]+)"', t[7]):
            p = html.unescape(p)
            if p not in names and not any(x.startswith(p) for x in names):
                bad.add(p)
    h = h[:a] + json.dumps(T, ensure_ascii=False).replace("];", "] ;") + h[a + end:]
    INDEX.write_text(h, encoding="utf-8")
    print(f"Đọc tiếp: {n_box} mẹo; NĐ13→Luật 2025: {n13}; ghi chú luật BĐS 2027: {nbds}; liên kết hỏng: {sorted(bad)}")


if __name__ == "__main__":
    main()
