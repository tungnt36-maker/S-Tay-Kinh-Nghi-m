# -*- coding: utf-8 -*-
"""Vẽ minh hoạ cho các mục Vĩ mô: dòng thời gian, chuỗi nhân quả, biểu đồ, ai được – ai mất, bản đồ liên kết.
Tất cả là HTML/SVG nội tuyến, tự theo màu nền sáng/tối của Sổ tay (dùng biến --ink, --mute, --line, --bg, --card)."""
import html
import math

e = lambda s: html.escape(str(s), quote=True)
RED, BLUE, GOLD, TEAL, PURPLE, GREY = "#c8102e", "#1d6fb8", "#e0a100", "#0f766e", "#7b2cbf", "#6b7280"
PALETTE = [RED, BLUE, GOLD, TEAL, PURPLE]
CHAIN_LABEL = ["Gốc rễ", "Ngòi nổ", "Diễn biến", "Hậu quả", "Bài học"]
CHAIN_COLOR = [PURPLE, GOLD, BLUE, RED, TEAL]


def frame(title, inner):
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px;background:var(--card)">'
            f'<div style="font-weight:700;margin-bottom:8px">{title}</div>{inner}</div>')


# ---------------------------------------------------------------- dòng thời gian
def timeline(items, title="🕰️ Dòng thời gian"):
    rows = []
    for i, (y, t) in enumerate(items):
        hot = t.startswith("!")
        t = t.lstrip("!")
        col = RED if hot else BLUE
        rows.append(
            f'<div style="position:relative;padding:0 0 12px 18px">'
            f'<span style="position:absolute;left:-7px;top:5px;width:12px;height:12px;border-radius:50%;'
            f'background:{col};box-shadow:0 0 0 3px var(--card)"></span>'
            f'<div style="font-weight:800;color:{col};font-size:15px;line-height:1.2">{e(y)}</div>'
            f'<div style="font-size:15px;line-height:1.5">{e(t)}</div></div>')
    inner = f'<div style="border-left:2px solid var(--line);margin-left:6px;padding-top:2px">{"".join(rows)}</div>'
    return frame(title, inner)


# ---------------------------------------------------------------- chuỗi nhân quả
def chain(items, title="🔗 Chuỗi nhân quả – nhìn ra bản chất"):
    boxes = []
    for i, it in enumerate(items):
        if isinstance(it, (list, tuple)):
            lab, txt = it
        else:
            lab, txt = (CHAIN_LABEL[i] if i < len(CHAIN_LABEL) else ""), it
        col = CHAIN_COLOR[i % len(CHAIN_COLOR)]
        boxes.append(
            f'<div style="border:1.5px solid {col};border-radius:10px;padding:8px 10px;background:var(--bg)">'
            f'<span style="display:inline-block;background:{col};color:#fff;font-size:12.5px;font-weight:700;'
            f'border-radius:999px;padding:1px 9px;margin-bottom:4px">{e(lab)}</span>'
            f'<div style="font-size:15px;line-height:1.45">{e(txt)}</div></div>')
    arrow = f'<div style="text-align:center;color:var(--mute);font-size:18px;line-height:1;margin:3px 0">▼</div>'
    return frame(title, arrow.join(boxes))


# ---------------------------------------------------------------- ai được – ai mất
def winlose(win, lose, title="⚖️ Ai được – ai mất"):
    col = lambda head, items, c: (
        f'<div style="flex:1 1 150px;border-top:4px solid {c};background:var(--bg);border-radius:8px;padding:8px 10px">'
        f'<div style="font-weight:700;color:{c};margin-bottom:4px">{head}</div>'
        + "".join(f'<div style="font-size:14.5px;line-height:1.45;margin:3px 0">• {e(x)}</div>' for x in items) + "</div>")
    inner = f'<div style="display:flex;gap:10px;flex-wrap:wrap">{col("▲ Được lợi", win, TEAL)}{col("▼ Chịu thiệt", lose, RED)}</div>'
    return frame(title, inner)


# ---------------------------------------------------------------- thanh ngang (so sánh)
def bars(items, title, unit="", log=False, note=""):
    vals = [v for _, v, *_ in items]
    f = (lambda v: math.log10(max(v, 1e-9))) if log else (lambda v: v)
    lo = min(0, min(f(v) for v in vals)) if not log else min(f(v) for v in vals) - 0.3
    hi = max(f(v) for v in vals)
    rows = []
    for i, it in enumerate(items):
        lab, v = it[0], it[1]
        c = it[2] if len(it) > 2 else PALETTE[i % len(PALETTE)]
        w = 3 + 72 * (f(v) - lo) / ((hi - lo) or 1)
        shown = fmt_num(v) + (unit if unit else "")
        rows.append(
            f'<div style="margin:6px 0"><div style="font-size:14px;line-height:1.3;margin-bottom:2px">{e(lab)}</div>'
            f'<div style="display:flex;align-items:center;gap:6px"><div style="height:16px;width:{w:.1f}%;'
            f'background:{c};border-radius:4px;min-width:4px"></div>'
            f'<b style="font-size:14px;white-space:nowrap">{e(shown)}</b></div></div>')
    if log:
        note = (note + " " if note else "") + "(thang logarit – mỗi vạch dài thêm là gấp nhiều lần)"
    nt = f'<div style="font-size:12.5px;color:var(--mute);margin-top:4px">{e(note)}</div>' if note else ""
    return frame(title, "".join(rows) + nt)


def fmt_num(v):
    if isinstance(v, float) and not v.is_integer():
        s = f"{v:,.1f}"
    else:
        s = f"{int(round(v)):,}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")


# ---------------------------------------------------------------- biểu đồ đường (theo năm)
def nice_ticks(lo, hi, n=4):
    span = hi - lo or 1
    raw = span / n
    mag = 10 ** math.floor(math.log10(raw))
    step = min((m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw), default=10 * mag)
    start = math.floor(lo / step) * step
    ticks, t = [], start
    while True:
        ticks.append(round(t, 10))
        if t >= hi - step * 0.01:
            break
        t += step
    return ticks


def line(x, series, title, unit="", log=False, note=""):
    W, H, L, R, T, B = 340, 230, 46, 14, 18, 30
    ys = [v for _, s in series for v in s if v is not None]
    f = (lambda v: math.log10(v)) if log else (lambda v: v)
    if log:
        lo, hi = math.floor(min(f(v) for v in ys)), math.ceil(max(f(v) for v in ys))
        ticks = list(range(int(lo), int(hi) + 1))
    else:
        ticks = nice_ticks(min(0, min(ys)), max(ys) * 1.08)
        lo, hi = ticks[0], ticks[-1]
    n = len(x)
    X = lambda i: L + (W - L - R) * (i / (n - 1 if n > 1 else 1))
    Y = lambda v: T + (H - T - B) * (1 - (f(v) - lo) / ((hi - lo) or 1))
    out = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="display:block;max-width:560px;font-family:inherit">']
    for tv in ticks:
        yy = T + (H - T - B) * (1 - (tv - lo) / ((hi - lo) or 1))
        lab = fmt_num(10 ** tv) if log else fmt_num(tv)
        out.append(f'<line x1="{L}" x2="{W-R}" y1="{yy:.1f}" y2="{yy:.1f}" style="stroke:var(--line)" stroke-width="1"/>')
        out.append(f'<text x="{L-5}" y="{yy+4:.1f}" text-anchor="end" font-size="12" style="fill:var(--mute)">{e(lab)}</text>')
    step = max(1, math.ceil(n / 6))
    lastx = -99
    for i, xl in enumerate(x):
        if (i % step == 0 or i == n - 1) and (i == n - 1 or X(n - 1) - X(i) > 38) and X(i) - lastx > 34:
            lastx = X(i)
            anchor = "start" if i == 0 else "end" if i == n - 1 else "middle"
            out.append(f'<text x="{X(i):.1f}" y="{H-B+18}" text-anchor="{anchor}" font-size="12.5" style="fill:var(--ink)">{e(xl)}</text>')
    multi = len(series) > 1
    for si, (name, s) in enumerate(series):
        c = PALETTE[si % len(PALETTE)]
        pts = [(X(i), Y(v), v) for i, v in enumerate(s) if v is not None]
        out.append('<polyline fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round" points="%s"/>' % (
            c, " ".join(f"{px:.1f},{py:.1f}" for px, py, _ in pts)))
        vmax = max(v for *_, v in pts)
        for j, (px, py, v) in enumerate(pts):
            out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.6" fill="{c}"/>')
            show = (not multi and len(pts) <= 8) or v == vmax or j == len(pts) - 1 or (not multi and j == 0)
            if show:
                anchor = "start" if j == 0 else "end" if j == len(pts) - 1 else "middle"
                dy = -9 if si % 2 == 0 else 17
                out.append(f'<text x="{px:.1f}" y="{py+dy:.1f}" text-anchor="{anchor}" font-size="12.5" font-weight="800" fill="{c}" '
                           f'style="paint-order:stroke;stroke:var(--card);stroke-width:3px">{e(fmt_num(v))}</text>')
    out.append("</svg>")
    leg = ""
    if multi or series[0][0]:
        leg = '<div style="display:flex;gap:12px;flex-wrap:wrap;font-size:14px;margin-top:4px">' + "".join(
            f'<span><span style="display:inline-block;width:14px;height:6px;border-radius:3px;background:{PALETTE[i % 5]};vertical-align:3px"></span> {e(nm)}</span>'
            for i, (nm, _) in enumerate(series)) + "</div>"
    u = f'<div style="font-size:13px;color:var(--mute);margin-top:2px">Đơn vị: {e(unit)}{" · thang logarit" if log else ""}{(" · " + e(note)) if note else ""}</div>'
    return frame(title, "".join(out) + leg + u)


# ---------------------------------------------------------------- bản đồ liên kết 5 lực
def force_map():
    F = {"T": ("💵 TIỀN & LÃI SUẤT", "Fed, NHNN, đồng USD, lạm phát", RED),
         "N": ("📈 NỢ & CHU KỲ", "tín dụng, bong bóng, khủng hoảng", GOLD),
         "D": ("🛢️ ĐỊA LÝ & TÀI NGUYÊN", "dầu, chip, eo biển, lương thực", TEAL),
         "Q": ("🏛️ QUYỀN LỰC & THỂ CHẾ", "siêu cường, liên minh, luật chơi", PURPLE),
         "C": ("🧠 CON NGƯỜI & TÂM LÝ", "tham – sợ, đám đông, niềm tin", BLUE)}
    cards = "".join(
        f'<div style="flex:1 1 140px;background:{c};color:#fff;border-radius:10px;padding:8px 10px">'
        f'<div style="font-weight:800;font-size:14px">{e(n)}</div><div style="font-size:13px;opacity:.92">{e(sub)}</div></div>'
        for n, sub, c in F.values())
    links = [("T", "N", "Tiền rẻ làm nợ phình to (2003–2007, 2020–2021)"),
             ("N", "C", "Giá tăng sinh hưng phấn; vỡ nợ sinh hoảng loạn"),
             ("C", "T", "Hoảng loạn buộc ngân hàng trung ương hạ lãi suất, bơm tiền"),
             ("D", "T", "Cú sốc dầu/lương thực đẩy lạm phát (1973, 1979, 2022)"),
             ("D", "Q", "Ai giữ điểm nghẽn (Hormuz, chip, Malacca) có quyền lực"),
             ("Q", "T", "Đồng tiền dự trữ thành vũ khí trừng phạt (Nga 2022)"),
             ("N", "Q", "Nợ quá lớn làm đế chế suy yếu (Anh sau 1945)"),
             ("Q", "C", "Xung đột, bầu cử, phân cực làm tâm lý thị trường đổi chiều")]
    chip = lambda k: f'<span style="display:inline-block;background:{F[k][2]};color:#fff;border-radius:6px;padding:0 6px;font-weight:700;font-size:12.5px">{e(F[k][0].split(" ", 1)[1].split(" &")[0])}</span>'
    rows = "".join(f'<div style="font-size:14.5px;line-height:1.5;margin:5px 0">{chip(a)} <b style="color:var(--mute)">→</b> {chip(b)} {e(t)}</div>' for a, b, t in links)
    inner = (f'<div style="display:flex;gap:8px;flex-wrap:wrap">{cards}</div>'
             f'<div style="text-align:center;margin:10px 0 4px;font-weight:800">⬇ Các lực kéo đẩy nhau ⬇</div>{rows}'
             f'<div style="margin-top:8px;padding:8px 10px;border:1.5px dashed var(--line);border-radius:10px;font-size:14.5px">'
             f'📰 <b>Sự kiện trên báo hôm nay</b> = điểm giao của các lực này. Hỏi: lực nào đang chạy, lực nào sắp đổi chiều?</div>')
    return frame("🗺️ Bản đồ 5 lực – mọi sự kiện đều do các lực này kéo đẩy", inner)


# ---------------------------------------------------------------- ghép theo dữ liệu
def render(v):
    """v: dict có thể gồm tl, ch, so (biểu đồ), bar, wl, map."""
    if not v:
        return ""
    out = []
    if v.get("map"):
        out.append(force_map())
    if v.get("tl"):
        out.append(timeline(v["tl"]))
    for s in ([v["so"]] if isinstance(v.get("so"), dict) else v.get("so") or []):
        out.append(line(s["x"], s["s"], s["t"], s.get("u", ""), s.get("log", False), s.get("note", "")))
    for b in ([v["bar"]] if isinstance(v.get("bar"), dict) else v.get("bar") or []):
        out.append(bars(b["d"], b["t"], b.get("u", ""), b.get("log", False), b.get("note", "")))
    if v.get("ch"):
        out.append(chain(v["ch"]))
    if v.get("wl"):
        out.append(winlose(*v["wl"]))
    return ('<div style="display:flex;flex-direction:column;gap:12px">'
            '<div style="font-weight:800;font-size:17px">🖼️ Minh hoạ</div>' + "".join(out) + "</div>")
