# -*- coding: utf-8 -*-
"""Hình tự vẽ cho chùm 'Giọng nói & thở bụng': cơ hoành khi hít – thở, đường đi của âm thanh, các điểm rung cộng hưởng."""
import html

e = lambda s: html.escape(str(s), quote=True)
TEAL, RED, BLUE, GOLD, PURPLE, ORANGE = "#0f766e", "#c8102e", "#1d6fb8", "#e0a100", "#7b2cbf", "#f97316"


def frame(title, inner, note=""):
    nt = f'<div style="font-size:13px;color:var(--mute);margin-top:6px">{e(note)}</div>' if note else ""
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px;background:var(--card)">'
            f'<div style="font-weight:700;margin-bottom:8px">{e(title)}</div>{inner}{nt}</div>')


def _than(hit):
    """Người nhìn nghiêng: phổi, cơ hoành, bụng. hit=True: hít vào."""
    by = 46 if hit else 60          # mép bụng trước (x)
    dy, dome = (128, 6) if hit else (110, 24)
    ry = 33 if hit else 25
    o = ['<svg viewBox="0 0 170 210" style="width:100%;height:auto;display:block">',
         '<defs><marker id="th" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
         f'<path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker></defs>']
    # đầu, cổ
    o.append(f'<circle cx="86" cy="24" r="15" fill="none" stroke="var(--ink)" stroke-width="2"/>')
    o.append('<path d="M71,26 L64,31 L71,33" fill="none" stroke="var(--ink)" stroke-width="2"/>')
    # thân: lưng thẳng, ngực, bụng
    o.append(f'<path d="M98,38 L104,60 L106,190 M76,38 L64,60 Q58,95 62,108 Q{by},{150} 62,186" fill="none" stroke="var(--ink)" stroke-width="2.4" stroke-linecap="round"/>')
    # vai
    o.append('<path d="M64,60 L100,58" stroke="var(--mute)" stroke-width="1.5" stroke-dasharray="3 2"/>')
    # phổi
    o.append(f'<ellipse cx="84" cy="{86 if hit else 82}" rx="17" ry="{ry}" fill="{BLUE}" fill-opacity="{.35 if hit else .18}" stroke="{BLUE}" stroke-width="1.5"/>')
    # cơ hoành (vòm)
    o.append(f'<path d="M62,{dy} Q84,{dy - dome * 2} 106,{dy}" fill="none" stroke="{RED}" stroke-width="3.2" stroke-linecap="round"/>')
    # bụng (nội tạng bị đẩy)
    o.append(f'<path d="M64,{dy + 6} Q{by + 6},150 64,180 L104,180 L104,{dy + 6} Z" fill="{GOLD}" fill-opacity=".18"/>')
    # mũi tên
    if hit:
        o.append(f'<line x1="40" y1="16" x2="62" y2="27" stroke="{BLUE}" stroke-width="2" marker-end="url(#th)"/>')
        o.append(f'<line x1="84" y1="{dy - 26}" x2="84" y2="{dy - 4}" stroke="{RED}" stroke-width="2.2" stroke-dasharray="3 2" marker-end="url(#th)"/>')
        o.append(f'<line x1="44" y1="150" x2="26" y2="150" stroke="{RED}" stroke-width="2.2" stroke-dasharray="3 2" marker-end="url(#th)"/>')
    else:
        o.append(f'<line x1="62" y1="29" x2="38" y2="20" stroke="{BLUE}" stroke-width="2" marker-end="url(#th)"/>')
        o.append(f'<line x1="84" y1="{dy - 8}" x2="84" y2="{dy - 30}" stroke="{RED}" stroke-width="2.2" stroke-dasharray="3 2" marker-end="url(#th)"/>')
        o.append(f'<line x1="40" y1="150" x2="56" y2="150" stroke="{RED}" stroke-width="2.2" stroke-dasharray="3 2" marker-end="url(#th)"/>')
    lab = [("Phổi", 112, 80, BLUE), ("Cơ hoành", 112, dy - 6, RED), ("Bụng", 112, 158, GOLD)]
    for t, x, y, c in lab:
        o.append(f'<text x="{x}" y="{y}" font-size="12" font-weight="700" fill="{c}">{t}</text>')
    o.append(f'<text x="85" y="205" text-anchor="middle" font-size="13" font-weight="800" fill="var(--ink)">{"HÍT VÀO – bụng phình" if hit else "THỞ RA – bụng xẹp"}</text>')
    o.append("</svg>")
    return "".join(o)


def co_hoanh():
    inner = (f'<div style="display:flex;gap:8px;align-items:center"><div style="flex:1">{_than(True)}</div>'
             f'<div style="flex:1">{_than(False)}</div></div>')
    return frame("🫁 Thở bụng thật ra là thở bằng cơ hoành", inner,
                 "Hít vào: cơ hoành (đỏ) co và hạ xuống, phổi có chỗ nở to, ruột bị đẩy ra trước nên bụng phình – vai đứng yên. "
                 "Thở ra: cơ hoành thả lỏng, vồng lên, bụng xẹp, hơi ra đều. Không khí không hề vào bụng – bụng chỉ phình vì bị cơ hoành đẩy.")


def duong_am():
    box = lambda so, ten, vai, mo, c: (
        f'<div style="flex:1 1 120px;border:1.5px solid {c};border-radius:10px;padding:7px 9px;background:var(--bg)">'
        f'<div style="font-size:12px;font-weight:800;color:{c}">{so}</div>'
        f'<div style="font-weight:800;font-size:15px">{e(ten)}</div>'
        f'<div style="font-size:13px;color:var(--mute)">vai trò: {e(vai)}</div>'
        f'<div style="font-size:13.5px;line-height:1.4;margin-top:3px">{e(mo)}</div></div>')
    ar = f'<div style="align-self:center;color:{RED};font-weight:800">➜</div>'
    inner = ('<div style="display:flex;flex-wrap:wrap;gap:6px">'
             + box("1 · ĐỘNG CƠ", "Hơi thở bụng", "tạo luồng hơi đều, đủ lực", "cơ hoành + cơ bụng đẩy hơi ra từ từ, ổn định", TEAL) + ar
             + box("2 · NGUỒN ÂM", "Dây thanh", "rung tạo ra âm", "nằm trong thanh quản ở cổ – chỉ cần rung nhẹ, không gồng", RED) + ar
             + box("3 · CÁI LOA", "Khoang cộng hưởng", "làm âm to, vang, ấm", "họng, miệng, mũi, xoang – rung ở sống mũi, môi là đúng", PURPLE) + ar
             + box("4 · NẶN CHỮ", "Môi, lưỡi, răng", "làm chữ tròn vành rõ", "khẩu hình mở đủ, phụ âm cuối rõ, dấu thanh đúng", BLUE)
             + "</div>")
    return frame("🔊 Đường đi của giọng nói: 4 bộ phận, mỗi bộ phận một việc", inner,
                 "Nói mệt, khàn tiếng thường vì bắt bộ phận 2 (dây thanh ở cổ) làm cả việc của bộ phận 1 và 3: thiếu hơi nên gồng cổ, thiếu cộng hưởng nên hét to.")


def diem_rung():
    o = ['<svg viewBox="0 0 220 200" style="width:100%;max-width:330px;height:auto;display:block;margin:0 auto">']
    # mặt nghiêng
    o.append('<path d="M150,30 Q100,8 70,40 Q62,58 66,70 L54,92 L66,96 Q62,104 68,110 Q64,118 70,122 Q72,140 96,140 L100,170 L150,170 Q160,120 170,90 Q176,40 150,30 Z" '
             'fill="var(--bg)" stroke="var(--ink)" stroke-width="2"/>')
    spots = [(72, 76, "Sống mũi – xoang", "rung khi ngân 'ưm' ngậm miệng", PURPLE, 10, 60),
             (66, 104, "Môi, răng", "tê nhẹ là âm đã ra trước", BLUE, 10, 106),
             (112, 160, "Cổ – dây thanh", "thả lỏng, KHÔNG được gồng, rát", RED, 10, 150)]
    for x, y, t, mo, c, lx, ly in spots:
        o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" fill-opacity=".35" stroke="{c}" stroke-width="2"/>')
        for r in (14, 19):
            o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-opacity=".35" stroke-dasharray="2 3"/>')
    o.append("</svg>")
    leg = "".join(f'<div style="margin:3px 0;font-size:14px"><span style="display:inline-block;width:11px;height:11px;border-radius:50%;background:{c};vertical-align:-1px"></span> <b>{e(t)}:</b> {e(mo)}</div>'
                  for _, _, t, mo, c, _, _ in spots)
    return frame("🎯 Đặt đúng vị trí âm thanh: rung ở mặt, nhẹ ở cổ", "".join(o) + leg,
                 "Bài thử: ngậm miệng ngân 'ưm' (hay 'A trong miệng'), đặt hai ngón tay lên sống mũi – thấy rung là âm đã lên vùng cộng hưởng.")
