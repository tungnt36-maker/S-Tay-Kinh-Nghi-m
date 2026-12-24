# -*- coding: utf-8 -*-
"""Mục "Sách tâm lý, giao tiếp & quyền lực" (sachtamly): 16 cuốn bổ sung 12/2026 + bài Bản đồ chọn sách.
Nội dung nằm trong sach_tam_ly_1..3.txt:  "@ Tên cuốn | nguồn";  "K tên" = bài Key cả cuốn;  "S tên" = bài đi sâu;
mỗi dòng "mã: nội dung", các ý cách nhau bằng ";;", ô bảng cách nhau bằng "|".
Bài được thêm vào CUỐI mảng T (link #meo-N cũ không đổi); chạy lại thì thay bài cùng tên.
  python3 nguon-bo-sung/sach_tam_ly.py && python3 nguon-bo-sung/tach_file.py --don"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = HERE.parent / "index.html"
CAT = "sachtamly"
TIM, LAM, LUC, DO = "#7b2cbf", "#1d6fb8", "#0b6e4f", "#c8102e"
e = lambda s: html.escape(s, quote=True)
hoa = lambda s: s[:1].upper() + s[1:]
cau1 = lambda s: re.split(r"(?<=[.!?])\s", s, maxsplit=1)[0]
ds = lambda s: [x.strip() for x in s.split(";;")]

# Bài cùng chủ đề đã có trong sổ: tên cuốn -> [(nhãn, tiền tố tên bài)]
NOI = {
    "Từ tốt đến vĩ đại": [("Mô hình bánh đà", "Mô hình tư duy kinh điển · Mô hình bánh đà"), ("Tuyển người: thà để trống còn hơn tuyển sai", "Dùng người & xử lý con người · Tuyển người")],
    "Leaders Eat Last": [("Tướng giỏi lo trước quân, hưởng sau quân", "Tư duy người dẫn dắt · Tướng giỏi")],
    "Thao túng tâm lý": [("Nhận diện người dùng “mặt dày tâm đen” với mình", "Mặt dày tâm đen · Nhận diện"), ("7 dấu hiệu cốt lõi của người ái kỷ", "Nhận diện người ái kỷ: 7 dấu hiệu")],
    "Khi vây quanh là những người ái kỷ": [("Nhận diện người ái kỷ: 7 dấu hiệu cốt lõi", "Nhận diện người ái kỷ: 7 dấu hiệu"), ("Phải tiếp xúc với người ái kỷ không tránh được", "Người khó · Phải tiếp xúc")],
    "Atlas of the Heart": [("Gọi tên cảm xúc để làm dịu cơn giận", "Hiểu cảm xúc bản thân · Gọi tên")],
    "Attached – Gắn bó yêu thương": [("Hiểu kiểu gắn bó: vì sao mình yêu là bám hoặc là né", "Hẹn hò & chọn người · Hiểu kiểu gắn bó")],
    "Thói quen nguyên tử (Atomic Habits)": [("Thói quen nguyên tử, góc làm giàu", "Thói quen nguyên tử · 🔑"), ("Quy tắc 2 phút chống trì hoãn", "Thói quen · Quy tắc 2 phút")],
    "Grit – Bền bỉ": [("Nước chảy đá mòn: kiên trì có phương pháp", "Châm ngôn rèn mình · Nước chảy")],
    "Surrounded by Idiots – Vây quanh toàn kẻ ngốc": [("Đọc kiểu khách để nói đúng cách", "Hiểu khách · Đọc kiểu khách")],
    "Never Split the Difference – Đừng bao giờ chia đôi": [("Dùng để chốt đơn: đồng cảm chiến thuật", "Never Split the Difference – Chris Voss · 🔑"), ("Khi khách nói “để anh suy nghĩ thêm”", "Never Split the Difference – Chris Voss · Khi khách")],
    "Trí tuệ xúc cảm": [("Cơn giận bốc lên, sắp nói điều sẽ hối hận", "Cảm xúc của mình · Cơn giận")],
    "7 thói quen hiệu quả": [("Chọn việc trước: gấp và quan trọng", "Tập trung · Chọn việc trước")],
    "The Art of Seduction – Nghệ thuật quyến rũ": [("48 nguyên tắc quyền lực, cùng tác giả", "48 nguyên tắc quyền lực · 🔑"), ("Vì sao người lúc ngọt lúc biến mất lại gây thương nhớ", "Tình cảm · Vì sao người lúc ngọt")],
}


def vien(mau, ten, than):
    return f'<div style="border-left:4px solid {mau};padding:2px 0 2px 12px"><div style="font-weight:700;color:{mau};margin-bottom:4px">{ten}</div>{than}</div>'


def ol(s):
    return '<ol style="margin:4px 0 0;padding-left:20px">' + "".join(f'<li style="margin:3px 0">{e(hoa(x))}</li>' for x in ds(s)) + "</ol>"


def so_do(*o):
    b = [f'<div class="sdb" style="--c:{m}"><i>{n}</i><p>{e(hoa(c))}</p></div>' for m, n, c in o]
    return '<div data-sodo="1" class="sd"><b>🧭 Sơ đồ 1 phút – nhìn ra bản chất</b>' + '<div class="sda">▼</div>'.join(b) + "</div>"


def bang(s):
    ten, dau, *dong = ds(s)
    o = "border:1px solid var(--line);padding:6px 7px;vertical-align:top;text-align:left"
    dau = dau.split("|")
    for r in dong:
        assert len(r.split("|")) == len(dau), r
    h = "".join(f'<th style="{o};background:var(--bg)">{e(x)}</th>' for x in dau)
    b = "".join("<tr>" + "".join(f'<td style="{o}{";font-weight:700" if j == 0 else ""}">{e(x)}</td>' for j, x in enumerate(r.split("|"))) + "</tr>" for r in dong)
    rong = 130 * len(dau)
    return (f'<div style="background:var(--card);border:1.5px solid var(--line);border-radius:12px;padding:10px 12px"><div style="font-weight:800;margin-bottom:6px">📊 {e(ten)}</div>'
            f'<div style="overflow-x:auto"><table style="border-collapse:collapse;font-size:14.5px;line-height:1.45;width:100%;min-width:{rong}px"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div></div>')


def link(p, n):
    return f'<a href="#" data-ttl="{e(p)}" style="display:block;padding:5px 0;color:{LAM};font-weight:600;text-decoration:none">→ {e(n)}</a>'


def noi(cuon):
    if cuon not in NOI:
        return ""
    return ('<div data-doctiep="1" style="border:1px dashed var(--line);border-radius:10px;padding:10px 12px;background:var(--bg)">'
            '<b style="display:block;margin-bottom:4px">🔗 Đọc tiếp – cùng chủ đề</b>' + "".join(link(p, n) for n, p in NOI[cuon]) + "</div>")


def truyen(d, ru=""):
    r = f'<div style="margin-top:6px"><b>→ Rút ra:</b> {e(ru)}</div>' if ru else ""
    return f'<div style="background:var(--bg);border-radius:10px;padding:12px 14px"><div style="font-weight:700;margin-bottom:4px">📖 Câu chuyện</div>{e(d["cc"])}{r}</div>'


def mo(gap, than):
    return f'<div style="display:flex;flex-direction:column;gap:{gap}px;font-size:16.5px;line-height:1.65;color:var(--ink);text-align:left">' + "".join(than) + "</div>"


def bai_key(cuon, ng, d):
    sl, vd = [hoa(x) for x in ds(d["sl"])], ds(d["vd"])
    h = mo(14, [
        so_do((TIM, "🎯 Bản chất", d["key"]), (DO, "❌ Hay sai", " ".join(sl)), ("#0f766e", "✅ Làm đúng", vd[0]), (LAM, "💡 Vì sao hiệu quả", cau1(d["bc"]))),
        f'<div style="background:rgba(255,190,0,.22);border-radius:10px;padding:12px 14px"><div style="font-weight:700;margin-bottom:4px">🔑 Key chính cả cuốn</div><div style="font-weight:700">{e(d["key"])}</div></div>',
        vien(TIM, "🎯 Tác giả muốn nói điều gì", e(d["tg"])), vien(LAM, "📌 Ý chính cần nhớ", ol(d["yc"])), truyen(d, d["ru"]),
        vien(TIM, "🧠 Bản chất – vì sao lại đúng", e(d["bc"])), vien(LUC, "🔗 Nguyên nhân → Kết quả → Xử lý tình huống", ol(d["nk"])),
        vien(LAM, "👂 Ở phía người đối diện", e(d["dd"])), vien(DO, "🔄 Lật lại vấn đề", e(d["ll"])), vien(DO, "⚠️ Sai lầm hay gặp", ol(d["sl"])),
        vien(LUC, "🚀 Vận dụng đúng để thành công ngoài đời", ol(d["vd"])),
        f'<div style="background:rgba(255,190,0,.18);border-radius:10px;padding:12px 14px"><div style="font-weight:700;margin-bottom:4px">🌱 Điều học được cốt lõi</div><div style="font-weight:600">{e(d["cl"])}</div></div>',
        noi(cuon)])
    return [CAT, f'{cuon} · 🔑 Key cả cuốn: {d["t"]}', d["key"] + " " + d["tg"], vd, d["bc"], "Sai lầm hay gặp: " + " ".join(sl), ng + "; ghi chép riêng", h]


def bai_sau(cuon, ng, d):
    ad = ds(d["ad"])
    hoi = "".join(f'<li style="margin:4px 0">{e(x)}</li>' for x in ds(d["hoi"]))
    h = mo(16, [
        so_do((TIM, "🎯 Bản chất", cau1(d["c"])), (DO, "❌ Hay sai", d["sl"]), ("#0f766e", "✅ Làm đúng", ad[0]), (LAM, "💡 Vì sao hiệu quả", cau1(d["vs"]))),
        bang(d["tb"]) if "tb" in d else "", truyen(d),
        vien(TIM, "🧠 Bản chất – vì sao lại như vậy", e(d["bc"])), vien(LAM, "👂 Ở phía người đối diện", e(d["dd"])), vien(DO, "🔄 Lật lại vấn đề", e(d["ll"])),
        f'<div style="background:rgba(255,190,0,.18);border-radius:10px;padding:12px 14px"><div style="font-weight:700;margin-bottom:4px">🌱 Điều rút ra</div><div style="font-weight:600">{e(d["rr"])}</div>'
        f'<div style="margin-top:10px;font-weight:700">Tự hỏi mình:</div><ul style="margin:4px 0 0;padding-left:20px;font-style:italic">{hoi}</ul></div>'])
    return [CAT, f'{cuon} · {d["t"]}', d["c"], ad, d["vs"], "Sai lầm hay gặp: " + d["sl"], ng + "; ghi chép riêng", h]


CAN = {"K": "key tg yc cc ru bc nk dd ll sl vd cl", "S": "c ad vs sl cc bc dd ll rr hoi"}


def doc():
    ra, cuon, ng, d = [], "", "", None

    def xong():
        if d:
            thieu = set(CAN[d["k"]].split()) - set(d)
            assert not thieu, (cuon, d["t"], thieu)
            ra.append((bai_key if d["k"] == "K" else bai_sau)(cuon, ng, d))
    for f in (1, 2, 3):
        for l in (HERE / f"sach_tam_ly_{f}.txt").read_text(encoding="utf-8").splitlines():
            if not l.strip():
                continue
            if l[:2] in ("@ ", "K ", "S "):
                xong(); d = None
                if l[0] == "@":
                    cuon, ng = [x.strip() for x in l[2:].split("|", 1)]
                else:
                    d = {"k": l[0], "t": l[2:].strip()}
            else:
                k, v = l.split(": ", 1)
                assert k in CAN["K"].split() + CAN["S"].split() + ["tb"] and k not in d, l[:60]
                d[k] = v.strip()
    xong()
    return ra


def ban_do():
    nhom = [
        ("👑 Dẫn dắt & dùng người", [("Muốn có đội giỏi và ở lại lâu", "Từ tốt đến vĩ đại"), ("Đội đang sợ, giấu lỗi, đấu đá", "Leaders Eat Last"), ("Không biết giao ai việc gì", "Hiểu người để dùng người")]),
        ("🛡️ Đọc người & tự bảo vệ", [("Nghi ai đó đang giấu điều gì", "Đọc vị bất kỳ ai"), ("Ở cạnh một người mà ngày càng nghi ngờ mình", "Thao túng tâm lý"), ("Phải sống, làm việc với người chỉ biết bản thân", "Khi vây quanh là những người ái kỷ"), ("Bị cuốn vào ai đó quá nhanh", "The Art of Seduction – Nghệ thuật quyến rũ")]),
        ("❤️ Cảm xúc & quan hệ", [("Khó gọi tên điều mình cảm thấy", "Atlas of the Heart"), ("Yêu mà người bám, người né", "Attached – Gắn bó yêu thương"), ("Hay nóng, nói xong rồi hối hận", "Trí tuệ xúc cảm")]),
        ("🗣️ Giao tiếp & đàm phán", [("Hay thấy người khác “sao mà khó hiểu”", "Surrounded by Idiots – Vây quanh toàn kẻ ngốc"), ("Cần biết người ta thật sự muốn gì", "Never Split the Difference – Đừng bao giờ chia đôi")]),
        ("🌱 Rèn mình", [("Bắt đầu rồi bỏ dở mãi", "Thói quen nguyên tử (Atomic Habits)"), ("Hay nản, đổi hướng liên tục", "Grit – Bền bỉ"), ("Bận suốt mà việc quan trọng chưa xong", "7 thói quen hiệu quả"), ("Dễ tự ái, khó buông", "Thuật xử thế của người xưa"), ("Kiếm được tiền mà không giữ được", "Tâm lý học về tiền")]),
    ]
    than = [so_do((TIM, "🎯 Bản chất", "Mỗi cuốn giải một loại vấn đề; đọc đúng cuốn đang cần thì nhớ và làm được ngay"), (DO, "❌ Hay sai", "Đọc hết cả 17 cuốn rồi không áp dụng cuốn nào"),
                  ("#0f766e", "✅ Làm đúng", "Chọn 1 vấn đề, đọc bài 🔑 Key, làm thử 1 việc trong 2 tuần"), (LAM, "💡 Vì sao hiệu quả", "Kiến thức gắn với chuyện đang gặp thì mới thành kỹ năng"))]
    for ten, ds_ in nhom:
        than.append(f'<div style="background:var(--card);border:1.5px solid var(--line);border-radius:12px;padding:10px 12px"><div style="font-weight:800;margin-bottom:4px">{ten}</div>' +
                    "".join(f'<div style="border-top:1px solid var(--line);padding:6px 0 2px"><span style="color:var(--mute);font-size:15px">{e(v)}</span>{link(c + " · 🔑", c)}</div>' for v, c in ds_) + "</div>")
    than.append(vien(DO, "🔄 Đọc với cái đầu tỉnh", ol(
        "Có bằng chứng tương đối tốt: lý thuyết gắn bó, sửa môi trường để đổi thói quen, gọi tên cảm xúc. ;; Hữu ích nhưng bị thổi phồng: “EQ quyết định 80% thành công”, “grit quan trọng hơn tài năng”. "
        ";; Thiếu cơ sở khoa học: bốn màu DISC, đoán người qua tướng mạo. Chỉ dùng để tự soi. ;; Sách về quyền lực và quyến rũ: học để nhận ra chiêu và tự vệ, không để dùng với người thân.")))
    than.append(f'<div style="background:rgba(255,190,0,.18);border-radius:10px;padding:12px 14px"><div style="font-weight:700;margin-bottom:4px">🌱 Điều rút ra</div><div style="font-weight:600">Hiểu mình trước, hiểu người sau, rồi mới nói tới dẫn dắt người khác. Một cuốn làm được hơn mười cuốn đọc xong.</div></div>')
    return [CAT, "Bản đồ chọn sách · 17 cuốn tâm lý, dùng người và rèn mình: đang gặp chuyện gì thì đọc cuốn nào",
            "17 cuốn chia thành 5 nhóm việc: dẫn dắt và dùng người, đọc người và tự bảo vệ, cảm xúc và quan hệ, giao tiếp và đàm phán, rèn mình. Tìm đúng chuyện mình đang gặp, bấm vào tên sách là tới bài 🔑 Key cả cuốn.",
            ["Chọn một vấn đề đang làm mình mệt nhất trong 5 nhóm.", "Đọc bài 🔑 Key của cuốn đó trước, rồi đến các bài đi sâu.", "Chọn đúng một việc trong phần “Vận dụng” và làm thử 2 tuần.", "Đọc kỹ ô “Lật lại vấn đề” để biết chỗ nào sách nói quá."],
            "Đọc theo vấn đề đang gặp thì có chỗ để thử ngay, nên nhớ lâu hơn đọc lần lượt cho hết.", "Sai lầm hay gặp: đọc nhiều cuốn cùng lúc; đọc để phân tích người khác nhiều hơn là để sửa mình.",
            "Tổng hợp từ 17 cuốn sách trong mục; ghi chép riêng", mo(14, than)]


def main():
    s = INDEX.read_text(encoding="utf-8")
    i = s.index("const T=") + 8
    d, k = json.JSONDecoder().raw_decode(s[i:])
    moi = [ban_do()] + doc()
    vt = {t[1]: n for n, t in enumerate(d)}
    assert len({b[1] for b in moi}) == len(moi)
    them = 0
    for b in moi:
        if b[1] in vt:
            d[vt[b[1]]] = b
        else:
            d.append(b); them += 1
    ten = [t[1] for t in d]
    hong = {p for b in moi for p in map(html.unescape, re.findall(r'data-ttl="([^"]+)"', b[7])) if not any(x.startswith(p) for x in ten)}
    assert not hong, hong
    INDEX.write_text(s[:i] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[i + k:], encoding="utf-8")
    print("bài", len(moi), "| thêm mới", them, "| tổng", len(d))


if __name__ == "__main__":
    main()
