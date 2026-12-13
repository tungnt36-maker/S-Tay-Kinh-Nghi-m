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
MODULES = ["g0_ban_do", "g11_viet_nam", "g12_vimo_vn", "g13_bds_vn", "g6_cong_cu", "g7_chu_ky", "g1_tien_te", "g2_khung_hoang", "g3_dia_chinh_tri",
           "g8_trung_quoc_vn", "g4_quoc_gia", "g5_tu_duy", "g9_du_bao", "g10_luyen_tap"]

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


def load_vis():
    vis = {}
    for f in sorted(HERE.glob("minh_hoa_*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        vis.update(mod.VIS)
    return vis


_spec = importlib.util.spec_from_file_location("ve_hinh", HERE / "ve_hinh.py")
VE = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(VE)
VIS = load_vis()
USED = set()


def load_vnh():
    f = HERE / "vn_hoc.py"
    if not f.exists():
        return {}
    spec = importlib.util.spec_from_file_location("vn_hoc", f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.VNH


VNH = load_vnh()


def find_vnh(d):
    if d.get("vnh"):
        return d["vnh"]
    for k, v in VNH.items():
        if d["t"].startswith(k):
            return v
    return None


def find_vis(d):
    if d.get("vis"):
        USED.add("inline:" + d["t"])
        return d["vis"]
    for k, v in VIS.items():
        if d["t"].startswith(k):
            USED.add(k)
            return v
    return None


def build_html(d):
    k = d.get("kind", "su")
    p = [WRAP]
    p.append(VE.render(find_vis(d)))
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
        p.append(sec("🔗 Các phần nối với nhau thế nào", d.get("noi"), "#1d6fb8"))
        p.append(sec("🧰 Khung câu hỏi khi đọc tin", d.get("khung"), "#0f766e"))
        p.append(sec("🇻🇳 Áp vào Việt Nam & nhà đầu tư", d.get("vn"), "#c8102e"))
    elif k in ("tool", "cycle", "plain"):
        p.append(sec(d.get("kn_t", "🧰 Khung tư duy là gì"), d.get("kn"), "#7b2cbf"))
        p.append(sec(d.get("co_t", "⚙️ Cơ chế – vì sao nó lặp lại"), d.get("co"), "#7b2cbf"))
        p.append(sec(d.get("pha_t", "🔄 Các pha và dấu hiệu nhận biết"), d.get("pha"), "#1d6fb8"))
        if d.get("vd"):
            p.append(story(d.get("vd_t", "📖 Ví dụ làm mẫu"), d["vd"]))
        if d.get("cc"):
            p.append(story("📖 Câu chuyện", d["cc"]))
        p.append(sec("🔍 Phân tích đa chiều", d.get("dc"), "#0f766e"))
        p.append(sec("🔮 Lần tới có lặp lại không?", d.get("lap"), "#b45309"))
        p.append(sec("⚠️ Bẫy khi dùng", d.get("bay"), "#6b7280"))
        p.append(sec("📡 Dấu hiệu cần theo dõi", d.get("td"), "#6b7280"))
        p.append(sec("🇻🇳 Áp vào Việt Nam", d.get("vn"), "#c8102e"))
    else:
        if d.get("cc"):
            p.append(story("📖 Câu chuyện – diễn biến", d["cc"]))
        p.append(sec("🧭 Nguyên nhân – bản chất – mục đích", d.get("nn"), "#7b2cbf"))
        p.append(sec("🛠️ Cách xử lý", d.get("xl"), "#1d6fb8"))
        p.append(sec("📉 Hậu quả – kết quả", d.get("hq"), "#b45309"))
        p.append(sec("🔍 Phân tích đa chiều", d.get("dc"), "#0f766e"))
        p.append(sec("💡 Bài học cho tương lai", d.get("bh"), "#c8102e"))
        p.append(sec("📡 Dấu hiệu cần theo dõi hôm nay", d.get("td"), "#6b7280"))
    vnh = find_vnh(d)
    if vnh:
        p.append('<div style="background:rgba(200,16,46,.08);border:1.5px solid #c8102e;border-radius:12px;padding:10px 12px">'
                 '<div style="font-weight:800;color:#c8102e;margin-bottom:4px">🇻🇳 Việt Nam cần học gì – rút ra gì</div>'
                 '<ul style="margin:4px 0 0;padding-left:20px">' + "".join(f'<li style="margin:5px 0">{fmt(x)}</li>' for x in vnh) + '</ul></div>')
    p.append("</div>")
    return "".join(x for x in p if x)


def rows():
    out, cats = [], []
    for m in MODULES:
        f = HERE / f"{m}.py"
        if not f.exists():
            print("  (chưa có file", f.name + ")")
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
    # để ở cuối sổ tay, ngay trước nhóm Bán hàng giá trị cao (nếu có)
    pos = next((i for i, g in enumerate(G) if g[0].startswith("Bán hàng giá trị cao")), len(G))
    G.insert(pos, [GROUP_NAME, [c[0] for c in cats_new]])
    h = h[:a] + json.dumps(G, ensure_ascii=False) + h[a + end:]
    INDEX.write_text(h, encoding="utf-8")
    print(f"Đã ghép {len(rows_new)} mục, {len(cats_new)} chủ đề. Tổng mục: {len(T)}")
    print(f"Minh hoạ: {sum('🖼️ Minh hoạ' in r[7] for r in rows_new)}/{len(rows_new)} mục có hình; "
          f"có mục Việt Nam: {sum('🇻🇳 Việt Nam cần học gì' in r[7] or 'Áp vào Việt Nam' in r[7] for r in rows_new)}")
    miss = [r[1] for r in rows_new if "🖼️ Minh hoạ" not in r[7]]
    if miss:
        print("Chưa có hình:", *miss[:100], sep="\n  ")
    bad = [k for k in list(VIS) if k not in USED]
    badv = [k for k in VNH if not any(r[1].split(" · ", 1)[1].replace("🔑 Key cả cuốn: ", "").startswith(k) for r in rows_new)]
    if badv:
        print("Khoá bài học VN không khớp:", badv)
    if bad:
        print("Khoá minh hoạ không khớp mục nào:", bad)


if __name__ == "__main__":
    main()
