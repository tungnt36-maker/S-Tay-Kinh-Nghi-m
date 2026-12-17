# -*- coding: utf-8 -*-
"""Vẽ minh hoạ bài tập (SVG tự vẽ, không dùng ảnh bên ngoài): người que dày, tư thế đầu → tư thế cuối,
vùng cơ được tập tô cam, mũi tên chiều chuyển động. Theo màu sáng/tối của Sổ tay."""
import html

e = lambda s: html.escape(str(s), quote=True)
FRONT, BACK, HL, ARR = "#0f766e", "#7cc4b8", "#f97316", "#e11d48"


def _seg(pts, w, c):
    return (f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{c}" '
            f'stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def pose(p, hl=(), arrows=(), surface="floor", label="", top=0):
    """p: head, sh, hip, elbA, handA, kneeA, footA (+ elbB, handB, kneeB, footB, toeA, toeB)."""
    o = [f'<svg viewBox="0 {top} 150 {84 - top}" style="width:100%;height:auto;display:block">',
         f'<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
         f'<path d="M0,0 L10,5 L0,10 z" fill="{ARR}"/></marker></defs>']
    if surface == "bed":
        o.append('<rect x="2" y="73" width="146" height="8" rx="4" fill="var(--line)"/>'
                 '<rect x="2" y="64" width="22" height="10" rx="4" fill="var(--line)" opacity=".7"/>')
    else:
        o.append('<line x1="2" y1="75" x2="148" y2="75" stroke="var(--line)" stroke-width="2"/>')
    for x, y, rx, ry, rot in hl:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x} {y})" fill="{HL}" opacity=".45"/>')
    # chi phía sau (nhạt) → thân → chi phía trước (đậm)
    for s in "B":
        if f"knee{s}" in p:
            o.append(_seg([p["hip"], p[f"knee{s}"], p[f"foot{s}"]] + ([p[f"toe{s}"]] if f"toe{s}" in p else []), 7, BACK))
        if f"elb{s}" in p:
            o.append(_seg([p["sh"], p[f"elb{s}"], p[f"hand{s}"]], 5.5, BACK))
    o.append(_seg([p["sh"], p["hip"]], 12, FRONT))
    o.append(_seg([p["head"], p["sh"]], 5, FRONT))
    hx, hy = p["head"]
    o.append(f'<circle cx="{hx}" cy="{hy}" r="7.5" fill="{FRONT}"/>')
    o.append(_seg([p["hip"], p["kneeA"], p["footA"]] + ([p["toeA"]] if "toeA" in p else []), 7.5, FRONT))
    if "elbA" in p:
        o.append(_seg([p["sh"], p["elbA"], p["handA"]], 6, FRONT))
    for (x1, y1), (x2, y2) in arrows:
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ARR}" stroke-width="2.2" '
                 f'stroke-dasharray="3 2" marker-end="url(#ah)"/>')
    if label:
        o.append(f'<text x="146" y="{top + 10}" text-anchor="end" font-size="10" font-weight="700" fill="var(--mute)">{e(label)}</text>')
    o.append("</svg>")
    return "".join(o)


def card(n, ten, en, panels, cue, lieu, luu_y="", color=FRONT):
    if len(panels) == 2:
        pv = (f'<div style="display:flex;align-items:center;gap:2px"><div style="flex:1">{panels[0]}</div>'
              f'<div style="color:{ARR};font-weight:800;font-size:18px">➜</div><div style="flex:1">{panels[1]}</div></div>')
    else:
        pv = f'<div style="max-width:220px;margin:0 auto">{panels[0]}</div>'
    ly = f'<div style="font-size:13px;color:#b45309;margin-top:4px">⚠️ {e(luu_y)}</div>' if luu_y else ""
    return (f'<div style="flex:1 1 250px;border:1px solid var(--line);border-radius:12px;padding:9px 10px;background:var(--bg)">'
            f'<div style="display:flex;align-items:center;gap:7px;margin-bottom:4px">'
            f'<span style="background:{color};color:#fff;font-weight:800;border-radius:7px;min-width:24px;text-align:center;padding:1px 6px">{n}</span>'
            f'<b style="font-size:15.5px;line-height:1.25">{e(ten)}</b>'
            f'<span style="font-size:12px;color:var(--mute);margin-left:auto">{e(en)}</span></div>{pv}'
            f'<div style="font-size:14.5px;line-height:1.45;margin-top:4px">{e(cue)}</div>'
            f'<div style="display:inline-block;margin-top:6px;background:{color};color:#fff;border-radius:999px;'
            f'font-size:13px;font-weight:700;padding:2px 10px">⏱ {e(lieu)}</div>{ly}</div>')


def board(title, cards, foot=""):
    ft = f'<div style="font-size:13px;color:var(--mute);margin-top:8px">{e(foot)}</div>' if foot else ""
    return ('<div style="border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px;background:var(--card)">'
            f'<div style="font-weight:700;margin-bottom:8px">{e(title)}</div>'
            f'<div style="display:flex;flex-wrap:wrap;gap:10px">{"".join(cards)}</div>'
            '<div style="font-size:12.5px;color:var(--mute);margin-top:8px">Màu cam: vùng cơ được tập · mũi tên đỏ: chiều chuyển động · nét nhạt: tay/chân phía sau</div>'
            f'{ft}</div>')


# ------------------------------------------------------------------ các tư thế
SUP = dict(head=(18, 63), sh=(30, 66))           # nằm ngửa: đầu, vai
P = {}
# Nâng mông
P["bridge0"] = dict(SUP, hip=(76, 67), kneeA=(98, 46), footA=(112, 70), kneeB=(95, 47), footB=(108, 70), elbA=(46, 69), handA=(62, 70))
P["bridge1"] = dict(SUP, hip=(68, 47), kneeA=(96, 36), footA=(110, 70), kneeB=(93, 37), footB=(106, 70), elbA=(46, 69), handA=(62, 70))
# Con rắn (nằm sấp, chống tay đẩy ngực lên)
P["cobra0"] = dict(head=(16, 63), sh=(30, 67), hip=(76, 68), kneeA=(104, 69), footA=(132, 69), elbA=(42, 58), handA=(32, 70))
P["cobra1"] = dict(head=(26, 40), sh=(40, 49), hip=(78, 67), kneeA=(105, 69), footA=(133, 69), elbA=(41, 60), handA=(40, 70))
# Chim – chó (bò 4 chân, duỗi tay chân đối bên)
Q = dict(head=(22, 38), sh=(36, 44), hip=(84, 44))
P["birddog0"] = dict(Q, elbA=(36, 57), handA=(36, 70), kneeA=(84, 70), footA=(110, 70), elbB=(40, 57), handB=(40, 70), kneeB=(88, 70), footB=(114, 70))
P["birddog1"] = dict(Q, elbA=(20, 41), handA=(5, 38), kneeA=(84, 70), footA=(110, 70), elbB=(40, 57), handB=(40, 70), kneeB=(110, 42), footB=(137, 40))
# Bọ chết (nằm ngửa, tay chân đối bên hạ xuống)
D = dict(head=(26, 63), sh=(40, 66), hip=(86, 67))
P["deadbug0"] = dict(D, elbA=(40, 48), handA=(40, 30), kneeA=(86, 40), footA=(110, 40), elbB=(43, 48), handB=(43, 30), kneeB=(89, 41), footB=(113, 41))
P["deadbug1"] = dict(D, elbA=(43, 48), handA=(43, 30), kneeA=(86, 40), footA=(110, 40), elbB=(24, 55), handB=(8, 58), kneeB=(112, 60), footB=(138, 64))
# Plank cẳng tay
P["plank"] = dict(head=(22, 45), sh=(34, 51), hip=(82, 57), kneeA=(108, 63), footA=(134, 69), elbA=(34, 70), handA=(54, 70))
# Ôm gối vào ngực
P["k2c0"] = dict(P["bridge0"])
P["k2c1"] = dict(SUP, hip=(76, 66), kneeA=(64, 40), footA=(86, 30), kneeB=(68, 41), footB=(90, 31), elbA=(46, 50), handA=(62, 38))
# Tư thế em bé
P["child"] = dict(head=(44, 64), sh=(58, 59), hip=(100, 52), kneeA=(78, 70), footA=(110, 70), elbA=(38, 68), handA=(16, 70))
# ---- bài chân trên giường
L = dict(SUP, hip=(76, 66), elbA=(46, 69), handA=(62, 70))
P["ankle0"] = dict(L, kneeA=(104, 66), footA=(132, 66), toeA=(134, 55))
P["ankle1"] = dict(L, kneeA=(104, 66), footA=(132, 66), toeA=(142, 70))
P["heel0"] = dict(L, kneeA=(104, 66), footA=(132, 66), toeA=(134, 57))
P["heel1"] = dict(L, kneeA=(96, 41), footA=(112, 66), toeA=(115, 57))
P["slr0"] = dict(L, kneeA=(104, 66), footA=(132, 66), kneeB=(98, 45), footB=(112, 68))
P["slr1"] = dict(L, kneeA=(100, 49), footA=(124, 32), kneeB=(98, 45), footB=(112, 68))
SL = dict(head=(18, 60), sh=(32, 64), hip=(78, 66), elbA=(52, 56), handA=(70, 60))
P["side0"] = dict(SL, kneeA=(104, 64), footA=(130, 64), kneeB=(104, 68), footB=(130, 68))
P["side1"] = dict(SL, kneeA=(103, 55), footA=(127, 43), kneeB=(104, 68), footB=(130, 68))
P["clam0"] = dict(SL, kneeA=(98, 58), footA=(116, 64), kneeB=(98, 64), footB=(116, 68))
P["clam1"] = dict(SL, kneeA=(94, 42), footA=(116, 63), kneeB=(98, 64), footB=(116, 68))


def ex(key0, key1=None, hl=(), arrows=(), surface="floor"):
    ys = [y for k in (key0, key1) if k for x, y in P[k].values()] + [y for a in arrows for _, y in a]
    top = max(0, min(ys) - 14)
    ps = [pose(P[key0], hl, () if key1 else arrows, surface, "Đầu" if key1 else "Giữ", top)]
    if key1:
        ps.append(pose(P[key1], hl, arrows, surface, "Cuối", top))
    return ps
