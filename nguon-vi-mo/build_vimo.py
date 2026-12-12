# -*- coding: utf-8 -*-
"""Ghép nhóm 'Vĩ mô & địa chính trị' vào index.html của Sổ tay mẹo (chạy lại không trùng)."""
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "index.html"
GROUP_NAME = "Vĩ mô & địa chính trị"
MODULES = ["g0_ban_do", "g1_tien_te", "g2_khung_hoang", "g3_dia_chinh_tri", "g4_quoc_gia", "g5_tu_duy"]

e = lambda s: html.escape(str(s), quote=False)
WRAP = '<div style="display:flex;flex-direction:column;gap:14px;font-size:16.5px;line-height:1.65;color:var(--ink);text-align:left">'


def box_key(title, text):
    return ('<div style="background:rgba(255,190,0,.22);border-radius:10px;padding:12px 14px">'
            f'<div style="font-weight:700;margin-bottom:4px">{title}</div><div style="font-weight:700">{e(text)}</div></div>')


def sec(icon_title, body, color="#1d6fb8"):
    if not body:
        return ""
    if isinstance(body, (list, tuple)):
        inner = '<ul style="margin:4px 0 0;padding-left:20px">' + "".join(
            f'<li style="margin:4px 0">{fmt(x)}</li>' for x in body) + "</ul>"
    else:
        inner = "".join(f'<p style="margin:0 0 8px">{fmt(p)}</p>' for p in str(body).split("\n\n") if p.strip())
    return (f'<div style="border-left:4px solid {color};padding:2px 0 2px 12px">'
            f'<div style="font-weight:700;color:{color};margin-bottom:4px">{icon_title}</div>{inner}</div>')


def story(title, body):
    inner = "".join(f'<p style="margin:0 0 8px">{fmt(p)}</p>' for p in str(body).split("\n\n") if p.strip())
    return (f'<div style="background:var(--bg);border-radius:10px;padding:12px 14px">'
            f'<div style="font-weight:700;margin-bottom:4px">{title}</div>{inner}</div>')


def fmt(s):
    """**đậm** -> <b>; còn lại escape."""
    s = e(s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


def build_html(d):
    k = d.get("kind", "su")
    p = [WRAP]
    if k == "key":
        p.append(sec("🎯 Tác giả muốn nói điều gì", d.get("tg"), "#7b2cbf"))
        p.append(sec("📌 Ý chính cần nhớ", d.get("yc"), "#1d6fb8"))
        if d.get("cc"):
            p.append(story("📖 Câu chuyện chính", d["cc"]))
        p.append(sec("🔍 Phân tích đa chiều", d.get("dc"), "#0f766e"))
        p.append(sec("🇻🇳 Áp vào Việt Nam & nhà đầu tư", d.get("vn"), "#c8102e"))
        p.append(sec("⚖️ Góc phản biện – giới hạn của cuốn sách", d.get("pb"), "#6b7280"))
    elif k == "map":
        p.append(sec("🗺️ Bản đồ đọc", d.get("bd"), "#7b2cbf"))
        p.append(sec("🔗 Các cuốn nối với nhau thế nào", d.get("noi"), "#1d6fb8"))
        p.append(sec("🧰 Khung câu hỏi khi đọc tin", d.get("khung"), "#0f766e"))
        p.append(sec("🇻🇳 Áp vào Việt Nam & nhà đầu tư", d.get("vn"), "#c8102e"))
    else:
        if d.get("cc"):
            p.append(story("📖 Câu chuyện – diễn biến", d["cc"]))
        p.append(sec("🧭 Nguyên nhân – bản chất – mục đích", d.get("nn"), "#7b2cbf"))
        p.append(sec("🛠️ Cách xử lý", d.get("xl"), "#1d6fb8"))
        p.append(sec("📉 Hậu quả – kết quả", d.get("hq"), "#b45309"))
        p.append(sec("🔍 Phân tích đa chiều", d.get("dc"), "#0f766e"))
        p.append(sec("💡 Bài học cho tương lai", d.get("bh"), "#c8102e"))
        p.append(sec("📡 Dấu hiệu cần theo dõi hôm nay", d.get("td"), "#6b7280"))
    p.append("</div>")
    return "".join(x for x in p if x)


def rows():
    out, cats = [], []
    for m in MODULES:
        f = HERE / f"{m}.py"
        if not f.exists():
            continue
        spec = importlib.util.spec_from_file_location(m, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for cat, name in mod.CATS:
            if cat not in [c[0] for c in cats]:
                cats.append([cat, name])
        for d in mod.ENTRIES:
            title = d["t"] if d.get("kind") != "key" else "🔑 Key cả cuốn: " + d["t"]
            row = [d["cat"], f'{d["b"]} · {title}', d["c"], d.get("ad") or [], d.get("vs", ""),
                   ("Sai lầm hay gặp: " + d["sl"]) if d.get("sl") else "", d.get("ng", ""), build_html(d)]
            out.append(row)
    return cats, out


def main():
    h = INDEX.read_text(encoding="utf-8")
    cats_new, rows_new = rows()
    # CATS
    a = h.index("const CATS=") + len("const CATS=")
    cats, end = json.JSONDecoder().raw_decode(h[a:])
    cats = [c for c in cats if not c[0].startswith("vm_")] + cats_new
    h = h[:a] + json.dumps(cats, ensure_ascii=False) + h[a + end:]
    # T
    a = h.index("const T=") + len("const T=")
    T, end = json.JSONDecoder().raw_decode(h[a:])
    T = [t for t in T if not str(t[0]).startswith("vm_")] + rows_new
    h = h[:a] + json.dumps(T, ensure_ascii=False) + h[a + end:]
    # GROUPS
    a = h.index("const GROUPS=") + len("const GROUPS=")
    G, end = json.JSONDecoder().raw_decode(h[a:])
    G = [g for g in G if g[0] != GROUP_NAME]
    pos = next((i + 1 for i, g in enumerate(G) if g[0].startswith("Tư duy doanh nhân")), len(G))
    G.insert(pos, [GROUP_NAME, [c[0] for c in cats_new]])
    h = h[:a] + json.dumps(G, ensure_ascii=False) + h[a + end:]
    INDEX.write_text(h, encoding="utf-8")
    print(f"Đã ghép {len(rows_new)} mục, {len(cats_new)} chủ đề. Tổng mục: {len(T)}")


if __name__ == "__main__":
    main()
