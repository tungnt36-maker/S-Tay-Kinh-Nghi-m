# -*- coding: utf-8 -*-
"""Hình vẽ riêng cho nhóm Thương hiệu cá nhân: phễu 4 tầng, vòng tròn định vị, tháp nội dung, dòng chảy 1 ý → nhiều nội dung."""
import html

e = lambda s: html.escape(str(s), quote=True)
COL = ["#7b2cbf", "#1d6fb8", "#e0a100", "#0f766e", "#c8102e"]


def frame(title, inner, note=""):
    nt = f'<div style="font-size:13px;color:var(--mute);margin-top:6px">{e(note)}</div>' if note else ""
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px;background:var(--card)">'
            f'<div style="font-weight:700;margin-bottom:8px">{e(title)}</div>{inner}{nt}</div>')


def pheu(tang, title="🔻 Phễu thương hiệu cá nhân", note=""):
    """tang: list (tên tầng, mô tả, nội dung dùng). Vẽ phễu thu hẹp dần."""
    n = len(tang)
    rows = []
    for i, (ten, mota, nd) in enumerate(tang):
        w = 100 - i * (52 / max(n - 1, 1))
        rows.append(
            f'<div style="width:{w:.0f}%;margin:0 auto 4px;box-sizing:border-box;background:{COL[i % 5]};color:#fff;border-radius:8px;'
            f'padding:6px 10px;text-align:center"><div style="font-weight:800;font-size:15px;line-height:1.3">{e(ten)}</div>'
            f'<div style="font-size:13px;line-height:1.35;opacity:.95">{e(mota)}</div></div>'
            f'<div style="text-align:center;font-size:13px;color:var(--mute);margin:0 0 6px">↳ {e(nd)}</div>')
    return frame(title, "".join(rows), note)


def venn(a, b, c, giua, title="🎯 Điểm định vị: chỗ ba vòng giao nhau"):
    o = ['<svg viewBox="0 0 320 250" style="width:100%;max-width:400px;display:block;margin:0 auto">']
    for (cx, cy, col) in [(118, 95, COL[0]), (202, 95, COL[1]), (160, 165, COL[3])]:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="72" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="2"/>')
    def lab(x, y, t, col):
        ws, lines, cur = t.split(), [], ""
        for w in ws:
            if len(cur + " " + w) > 16 and cur:
                lines.append(cur); cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        return "".join(f'<text x="{x}" y="{y + 14 * k}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{col}">{e(s)}</text>' for k, s in enumerate(lines))
    o.append(lab(84, 62, a, COL[0]) + lab(236, 62, b, COL[1]) + lab(160, 208, c, COL[3]))
    o.append(f'<circle cx="160" cy="118" r="20" fill="#c8102e"/><text x="160" y="123" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">BẠN</text>')
    o.append("</svg>")
    return frame(title, "".join(o) + f'<div style="text-align:center;font-size:14.5px;margin-top:4px"><b style="color:#c8102e">Chỗ giao nhau:</b> {e(giua)}</div>')


def tach(goc, nhanh, title="♻️ Một ý tưởng → nhiều nội dung"):
    box = lambda t, c: (f'<div style="border:1.5px solid {c};border-radius:9px;padding:6px 9px;background:var(--bg);font-size:14px;line-height:1.4">{e(t)}</div>')
    inner = (f'<div style="background:#c8102e;color:#fff;font-weight:800;border-radius:9px;padding:8px 10px;text-align:center;margin-bottom:6px">{e(goc)}</div>'
             '<div style="text-align:center;color:var(--mute);margin-bottom:6px">▼ cắt ra thành ▼</div>'
             '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:6px">'
             + "".join(box(t, COL[i % 5]) for i, t in enumerate(nhanh)) + "</div>")
    return frame(title, inner)
