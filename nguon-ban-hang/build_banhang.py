# -*- coding: utf-8 -*-
"""Ghép nhóm 'Bán hàng giá trị cao – BĐS, ô tô, chứng khoán' vào index.html (chạy lại không trùng).
Cùng khuôn với nhóm Vĩ mô: mỗi mục có 🖼️ Minh hoạ (vẽ bằng ../nguon-vi-mo/ve_hinh.py) + các khối phân tích."""
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "index.html"
GROUP_NAME = "Bán hàng giá trị cao – BĐS, ô tô, chứng khoán"
PREFIX = "bh_"
MODULES = ["b0_ban_do", "b1_tim_khach", "b2_khai_thac", "b3_thuyet_phuc", "b4_chot_don", "b5_nganh", "b7_kich_ban", "b8_tinh_huong", "b6_luyen_tap"]

_spec = importlib.util.spec_from_file_location("ve_hinh", HERE.parent / "nguon-vi-mo" / "ve_hinh.py")
VE = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(VE)

e = lambda s: html.escape(str(s), quote=False)
WRAP = '<div style="display:flex;flex-direction:column;gap:14px;font-size:16.5px;line-height:1.65;color:var(--ink);text-align:left">'
NGANH = "🏠🚗📈 Áp vào BĐS – Ô tô – Chứng khoán"


def fmt(s):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e(s))


def sec(title, body, color="#1d6fb8"):
    if not body:
        return ""
    if isinstance(body, (list, tuple)):
        inner = '<ul style="margin:4px 0 0;padding-left:20px">' + "".join(f'<li style="margin:4px 0">{fmt(x)}</li>' for x in body) + "</ul>"
    else:
        inner = "".join(f'<p style="margin:0 0 8px">{fmt(p)}</p>' for p in str(body).split("\n\n") if p.strip())
    return (f'<div style="border-left:4px solid {color};padding:2px 0 2px 12px">'
            f'<div style="font-weight:700;color:{color};margin-bottom:4px">{title}</div>{inner}</div>')


def story(title, body):
    inner = "".join(f'<p style="margin:0 0 8px">{fmt(p)}</p>' for p in str(body).split("\n\n") if p.strip())
    return f'<div style="background:var(--bg);border-radius:10px;padding:12px 14px"><div style="font-weight:700;margin-bottom:4px">{title}</div>{inner}</div>'


def script(lines):
    """Câu nói mẫu: list các (tình huống, câu nói)."""
    if not lines:
        return ""
    rows = "".join(
        f'<div style="margin:6px 0"><div style="font-size:13.5px;color:var(--mute);font-weight:700">{e(a)}</div>'
        f'<div style="background:var(--card);border:1px solid var(--line);border-radius:10px 10px 10px 2px;padding:7px 10px;font-size:15.5px">💬 {fmt(b)}</div></div>'
        for a, b in lines)
    return ('<div style="background:rgba(15,118,110,.08);border:1.5px solid #0f766e;border-radius:12px;padding:10px 12px">'
            f'<div style="font-weight:800;color:#0f766e;margin-bottom:2px">🗣️ Câu nói mẫu – dùng được ngay</div>{rows}</div>')


def build_html(d):
    k = d.get("kind", "tool")
    p = [WRAP]
    if d.get("vis"):
        v = VE.render(d["vis"])
        if not d.get("wl_goc"):  # so sánh nên/không nên thay cho được – mất
            v = v.replace("⚖️ Ai được – ai mất", "⚖️ Nên làm – Nên tránh").replace("▲ Được lợi", "✅ Nên").replace("▼ Chịu thiệt", "❌ Tránh")
        p.append(v)
    if k == "key":
        p.append(sec("🎯 Tác giả muốn nói điều gì", d.get("tg"), "#7b2cbf"))
        p.append(sec("📌 Ý chính cần nhớ", d.get("yc"), "#1d6fb8"))
        if d.get("cc"):
            p.append(story("📖 Câu chuyện chính", d["cc"]))
        p.append(sec("🔍 Phân tích đa chiều – vì sao nó đúng", d.get("dc"), "#0f766e"))
    elif k == "map":
        p.append(sec("🗺️ Bản đồ", d.get("bd"), "#7b2cbf"))
        p.append(sec("🔗 Các phần nối với nhau thế nào", d.get("noi"), "#1d6fb8"))
        p.append(sec("🧰 Khung câu hỏi trước mỗi khách", d.get("khung"), "#0f766e"))
    else:
        p.append(sec(d.get("kn_t", "🧰 Kỹ thuật là gì"), d.get("kn"), "#7b2cbf"))
        p.append(sec(d.get("co_t", "⚙️ Vì sao hiệu quả – cơ chế tâm lý"), d.get("co"), "#7b2cbf"))
        p.append(sec(d.get("pha_t", "🔄 Làm theo từng bước"), d.get("pha"), "#1d6fb8"))
        if d.get("cc"):
            p.append(story(d.get("cc_t", "📖 Câu chuyện"), d["cc"]))
    p.append(script(d.get("mau")))
    if d.get("vd"):
        p.append(story(d.get("vd_t", "📖 Ví dụ làm mẫu (Minh họa)"), d["vd"]))
    p.append(sec(NGANH, d.get("vn"), "#c8102e"))
    p.append(sec("⚠️ Bẫy khi dùng", d.get("bay"), "#b45309"))
    p.append(sec("⚖️ Góc phản biện – giới hạn & đạo đức", d.get("pb"), "#6b7280"))
    p.append("</div>")
    return "".join(x for x in p if x)


def rows():
    spec = importlib.util.spec_from_file_location("ad_them", HERE / "ad_them.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    EXTRA = m.EXTRA
    out, cats = [], []
    for m in MODULES:
        f = HERE / f"{m}.py"
        spec = importlib.util.spec_from_file_location(m, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for cat, name in mod.CATS:
            if cat not in [c[0] for c in cats]:
                cats.append([cat, name])
        for d in mod.ENTRIES:
            title = d["t"] if d.get("kind") != "key" else "🔑 Key cả cuốn: " + d["t"]
            out.append([d["cat"], f'{d["b"]} · {title}', d["c"], (d.get("ad") or []) + [x for x in EXTRA.get(d["t"], []) if x not in (d.get("ad") or [])], d.get("vs", ""),
                        ("Sai lầm hay gặp: " + d["sl"]) if d.get("sl") else "", d.get("ng", ""), build_html(d)])
    return cats, out


def main():
    h = INDEX.read_text(encoding="utf-8")
    cats_new, rows_new = rows()
    a = h.index("const CATS=") + len("const CATS=")
    cats, end = json.JSONDecoder().raw_decode(h[a:])
    cats = [c for c in cats if not c[0].startswith(PREFIX)] + cats_new
    h = h[:a] + json.dumps(cats, ensure_ascii=False) + h[a + end:]
    a = h.index("const T=") + len("const T=")
    T, end = json.JSONDecoder().raw_decode(h[a:])
    T = [t for t in T if not str(t[0]).startswith(PREFIX)] + rows_new
    h = h[:a] + json.dumps(T, ensure_ascii=False).replace("];", "] ;") + h[a + end:]
    a = h.index("const GROUPS=") + len("const GROUPS=")
    G, end = json.JSONDecoder().raw_decode(h[a:])
    G = [g for g in G if g[0] != GROUP_NAME]
    pos = len(G)  # cuối sổ tay, sau nhóm Vĩ mô
    G.insert(pos, [GROUP_NAME, [c[0] for c in cats_new]])
    h = h[:a] + json.dumps(G, ensure_ascii=False) + h[a + end:]
    INDEX.write_text(h, encoding="utf-8")
    print(f"Đã ghép {len(rows_new)} mục, {len(cats_new)} chủ đề. Tổng mục: {len(T)}")
    miss = [r[1] for r in rows_new if "🖼️ Minh hoạ" not in r[7]]
    print("Có hình:", len(rows_new) - len(miss), "/", len(rows_new), *miss, sep="\n  " if miss else " ")


if __name__ == "__main__":
    main()
