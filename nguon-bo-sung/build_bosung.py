# -*- coding: utf-8 -*-
"""Bổ sung theo khuôn sổ tay: mục Pháp luật đời sống (nhóm mới) + bài thêm cho các mục có sẵn
(Tài chính cá nhân, Mẹ & bé...). Chạy lại không trùng: mục pl_* được dựng lại toàn bộ,
bài thêm vào mục có sẵn được nhận diện theo tên bài.
Mỗi bài: tên · nói gọn · các bước · vì sao đúng · sai lầm · nguồn · (hình minh hoạ + nguyên nhân gốc + câu chuyện + căn cứ)."""
import html
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "index.html"
MODULES = sorted(p.stem for p in HERE.glob("m*.py"))
NEW_GROUP = ("Pháp luật đời sống", "Nhà cửa & đời sống")   # (tên nhóm, đặt sau nhóm này)
PREFIX = "pl_"
CAP_NHAT = "cập nhật 12/2026"
SAU = {}      # tên bài -> tiền tố nhóm con: đặt ngay sau bài cuối của nhóm đó (d["sau"])
DAU = set()   # tên các bài đặt ở ĐẦU mục (d["dau"]=True)

_spec = importlib.util.spec_from_file_location("ve_hinh", HERE.parent / "nguon-vi-mo" / "ve_hinh.py")
VE = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(VE)
e = lambda s: html.escape(str(s), quote=False)


def table(t):
    head = "".join(f'<th style="border:1px solid var(--line);padding:6px 7px;text-align:left;background:var(--bg)">{e(h)}</th>' for h in t["h"])
    body = "".join("<tr>" + "".join(
        f'<td style="border:1px solid var(--line);padding:6px 7px;vertical-align:top{";font-weight:700" if j == 0 else ""}">{e(c)}</td>'
        for j, c in enumerate(r)) + "</tr>" for r in t["r"])
    note = f'<div style="font-size:13px;color:var(--mute);margin-top:6px">{e(t["note"])}</div>' if t.get("note") else ""
    return VE.frame(e(t["t"]), '<div style="overflow-x:auto"><table style="border-collapse:collapse;font-size:14.5px;line-height:1.45;width:100%">'
                    f'<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>{note}')


def vis(v):
    if not v:
        return ""
    out = list(v.get("raw") or [])   # hình vẽ riêng (bảng bài tập...) đặt trước
    if v.get("tb"):
        out += [table(x) for x in (v["tb"] if isinstance(v["tb"], list) else [v["tb"]])]
    if v.get("tl"):
        out.append(VE.timeline(v["tl"], v.get("tl_t", "🕰️ Mốc thời gian cần nhớ")))
    for b in ([v["bar"]] if isinstance(v.get("bar"), dict) else v.get("bar") or []):
        out.append(VE.bars(b["d"], b["t"], b.get("u", ""), False, b.get("note", "")))
    if v.get("ch"):
        out.append(VE.chain(v["ch"], v.get("ch_t", "🔄 Làm theo thứ tự")))
    if v.get("wl"):
        w = VE.winlose(*v["wl"], title=v.get("wl_t", "⚖️ Nên làm – Nên tránh"))
        if not v.get("wl_goc"):
            w = w.replace("▲ Được lợi", "✅ Nên").replace("▼ Chịu thiệt", "❌ Tránh")
        out.append(w)
    return ('<div style="display:flex;flex-direction:column;gap:12px">'
            '<div style="font-weight:800;font-size:17px">🖼️ Minh hoạ</div>' + "".join(out) + "</div>")


def para(s):
    return "".join(f'<p style="margin:0 0 8px">{e(x)}</p>' for x in str(s).split("\n\n") if x.strip())


def f7(d):
    p = ['<div style="display:flex;flex-direction:column;gap:14px;font-size:16.5px;line-height:1.65;color:var(--ink);text-align:left">']
    p.append(vis(d.get("vis")))
    p.append('<div style="border-left:4px solid #b5651d;padding:2px 0 2px 12px"><div style="font-weight:700;color:#b5651d;margin-bottom:4px">'
             f'🔍 Vì sao xảy ra – nguyên nhân gốc</div>{para(d["nn"])}</div>')
    p.append(f'<div style="background:var(--bg);border-radius:10px;padding:12px 14px"><div style="font-weight:700;margin-bottom:4px">📖 Câu chuyện</div>{para(d["cc"])}</div>')
    if d.get("law"):
        items = d["law"] if isinstance(d["law"], list) else [d["law"]]
        p.append('<div style="border:1.5px dashed #6b7280;border-radius:10px;padding:10px 12px">'
                 f'<div style="font-weight:700;color:#6b7280;margin-bottom:4px">📌 Căn cứ pháp lý ({CAP_NHAT})</div>'
                 '<ul style="margin:2px 0 0;padding-left:20px">' + "".join(f'<li style="margin:3px 0">{e(x)}</li>' for x in items) + "</ul>"
                 '<div style="font-size:13.5px;color:var(--mute);margin-top:6px">Luật hay thay đổi – trước khi làm thủ tục lớn, hỏi lại nơi tiếp nhận hồ sơ hoặc luật sư.</div></div>')
    p.append("</div>")
    return "".join(x for x in p if x)


_BH = None
_VM = None


def rich(d):
    """Bài dạng 'bản chất – minh hoạ' (khuôn nhóm Vĩ mô/Bán hàng): dùng build_html của build_banhang.py."""
    global _BH
    if _BH is None:
        sp = importlib.util.spec_from_file_location("build_banhang", HERE.parent / "nguon-ban-hang" / "build_banhang.py")
        _BH = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(_BH)
    _BH.NGANH = d.get("vn_t", "🎯 Áp vào đời thường")
    if d.get("engine") == "vimo":   # khuôn nhóm Vĩ mô (nguyên nhân – hậu quả – lần tới có lặp lại không…)
        global _VM
        if _VM is None:
            sp = importlib.util.spec_from_file_location("build_vimo", HERE.parent / "nguon-vi-mo" / "build_vimo.py")
            _VM = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(_VM)
        h = _VM.build_html(d)
    else:
        h = _BH.build_html(d)
    v = d.get("vis") or {}
    for key, goc in (("ch_t", "🔗 Chuỗi nhân quả – nhìn ra bản chất"), ("tl_t", "🕰️ Dòng thời gian"), ("wl_t", "⚖️ Nên làm – Nên tránh"), ("wl_t", "⚖️ Ai được – ai mất")):
        if v.get(key):
            h = h.replace(goc, _BH.e(v[key]), 1)
    if d.get("raw"):
        mark = "🖼️ Minh hoạ</div>"
        raw = "".join(d["raw"])
        h = h.replace(mark, mark + raw, 1) if mark in h else h.replace(_BH.WRAP, _BH.WRAP + '<div style="font-weight:800;font-size:17px">🖼️ Minh hoạ</div>' + raw, 1)
    return h


def row(d):
    src = d["ng"] + (f" – {CAP_NHAT}" if d.get("law") else "")
    return [d["cat"], f'{d["sub"]} · {d["t"]}', d["c"], d["ad"], d["vs"], "Sai lầm hay gặp: " + d["sl"], src, rich(d) if d.get("kind") else f7(d)]


def load():
    cats, rows = [], []
    for m in MODULES:
        spec = importlib.util.spec_from_file_location(m, HERE / f"{m}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        cats += [c for c in getattr(mod, "CATS", []) if c not in cats]
        for d in mod.ENTRIES:
            assert len(d["ad"]) >= 4, d["t"]
            rows.append(row(d))
            if d.get("sau"):
                SAU[rows[-1][1]] = d["sau"]
            if d.get("dau"):
                DAU.add(rows[-1][1])
    return cats, rows


def main():
    h = INDEX.read_text(encoding="utf-8")
    cats_new, rows_new = load()
    a = h.index("const CATS=") + 11
    C, end = json.JSONDecoder().raw_decode(h[a:])
    C = [c for c in C if not c[0].startswith(PREFIX)] + cats_new
    h = h[:a] + json.dumps(C, ensure_ascii=False) + h[a + end:]

    a = h.index("const T=") + 8
    T, end = json.JSONDecoder().raw_decode(h[a:])
    titles = {r[1] for r in rows_new}
    T = [t for t in T if not str(t[0]).startswith(PREFIX) and not (t[1] in titles)]
    dem = {}
    # bài 'sau=' chèn SAU CÙNG, để nhóm con được chỉ định (có thể do module khác thêm) đã có mặt
    for r in [x for x in rows_new if x[1] not in SAU] + [x for x in rows_new if x[1] in SAU]:
        if r[1] in SAU:  # đặt sau nhóm con chỉ định, giữ thứ tự module
            key = ("sau", SAU[r[1]])
            if key in dem:   # ngay sau bài vừa chèn trước đó (tìm lại theo tên vì chỉ số có thể đã dịch)
                pos = next(k for k, t in enumerate(T) if t[1] == dem[key]) + 1
            else:
                pos = max(k for k, t in enumerate(T) if t[0] == r[0] and t[1].startswith(SAU[r[1]] + " · ")) + 1
            T.insert(pos, r)
            dem[key] = r[1]
        elif r[1] in DAU:  # bài đặt ĐẦU mục, giữ đúng thứ tự trong module
            pos = min(k for k, t in enumerate(T) if t[0] == r[0]) if r[0] not in dem else dem[r[0]]
            T.insert(pos, r)
            dem[r[0]] = pos + 1
        elif r[0].startswith(PREFIX):
            T.append(r)
        else:  # bài thêm vào mục có sẵn: đặt cuối mục đó
            pos = max(k for k, t in enumerate(T) if t[0] == r[0]) + 1
            T.insert(pos, r)
    h = h[:a] + json.dumps(T, ensure_ascii=False).replace("];", "] ;") + h[a + end:]

    a = h.index("const GROUPS=") + 13
    G, end = json.JSONDecoder().raw_decode(h[a:])
    G = [g for g in G if g[0] != NEW_GROUP[0]]
    pl = [c[0] for c in cats_new if c[0].startswith(PREFIX)]
    if pl:
        pos = next(i + 1 for i, g in enumerate(G) if g[0] == NEW_GROUP[1])
        G.insert(pos, [NEW_GROUP[0], pl])
    h = h[:a] + json.dumps(G, ensure_ascii=False) + h[a + end:]
    INDEX.write_text(h, encoding="utf-8")
    from collections import Counter
    print("Đã ghép", len(rows_new), "bài:", dict(Counter(r[0] for r in rows_new)), "| tổng", len(T))


if __name__ == "__main__":
    main()
