# -*- coding: utf-8 -*-
"""Thêm '🧭 Sơ đồ 1 phút' (Gốc rễ → Hay sai → Làm đúng → Vì sao hiệu quả) lên đầu phần mở rộng của các mẹo
chưa có hình minh hoạ, trong các mục chỉ định. Sơ đồ chỉ rút từ nội dung sẵn có của chính mẹo đó.
Chạy lại không trùng (nhận diện bằng data-sodo)."""
import html
import json
import re
import sys
from pathlib import Path

INDEX = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "index.html"
CATS = sys.argv[2].split(",") if len(sys.argv) > 2 else None   # None = mọi mục (12/2026: phủ sơ đồ cho toàn bộ mẹo chưa có hình)
e = lambda s: html.escape(s, quote=False)


def plain(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def gist(text, cap=210):
    text = text.strip()
    if not text:
        return ""
    sents = re.split(r"(?<=[.!?])\s+", text)
    out = sents[0]
    if len(out) < 45 and len(sents) > 1:
        out += " " + sents[1]
    if len(out) > cap:
        cut = max(out.rfind(", ", 0, cap), out.rfind(" – ", 0, cap), out.rfind("; ", 0, cap))
        out = out[:cut] if cut > 80 else out[:out.rfind(" ", 0, cap)] + "…"
    return out.rstrip(" ,;:")


def goc_re(h7):
    m = re.search(r"🔍[^<]*</div>(.*?)</div>", h7, re.S)
    return gist(plain(m.group(1))) if m else ""


CSS = ('<style id="sodo-css">.sd{border:1px solid var(--line);border-radius:12px;padding:12px 12px 10px;background:var(--card)}'
       '.sd>b{display:block;font-weight:800;margin-bottom:8px}.sdb{border:1.5px solid var(--c);border-radius:10px;padding:8px 10px;background:var(--bg)}'
       '.sdb>i{display:inline-block;font-style:normal;background:var(--c);color:#fff;font-size:12.5px;font-weight:700;border-radius:999px;padding:1px 9px;margin-bottom:4px}'
       '.sdb>p{margin:0;font-size:15px;line-height:1.45}.sda{text-align:center;color:var(--mute);font-size:18px;line-height:1;margin:3px 0}</style>')


def box(icon_lab, txt, col):
    return f'<div class="sdb" style="--c:{col}"><i>{icon_lab}</i><p>{e(txt)}</p></div>'


def strip_sodo(h7):
    """Bỏ khối sơ đồ cũ (đếm thẻ div lồng nhau) để dựng lại theo mẫu gọn."""
    k = h7.find('<div data-sodo="1"')
    if k < 0:
        return h7
    i, depth = k, 0
    for m in re.finditer(r"<div\b|</div>", h7[k:]):
        depth += 1 if m.group(0) == "<div" else -1
        if depth == 0:
            return h7[:k] + h7[k + m.end():]
    return h7


def so_do(t):
    parts = []
    g = goc_re(t[7])
    if g:
        parts.append(box("🔍 Gốc rễ", g, "#7b2cbf"))
    elif t[2]:
        parts.append(box("🎯 Bản chất", gist(t[2]), "#7b2cbf"))
    note = t[5] or ""
    if note.startswith("Sai lầm hay gặp:"):
        sai = note.split(":", 1)[1].strip()
        sai = "; ".join(x.strip() for x in sai.split(";")[:2])
        parts.append(box("❌ Hay sai", gist(sai[:1].upper() + sai[1:]), "#c8102e"))
    elif note:
        parts.append(box("⚠️ Lưu ý", gist(note), "#b45309"))
    steps = [s.strip().rstrip(".") for s in t[3] if s.strip()]
    if steps:
        dung = steps[0] if len(steps[0]) > 70 or len(steps) == 1 else steps[0] + " → " + steps[1]
        parts.append(box("✅ Làm đúng", gist(dung, 230), "#0f766e"))
    if t[4]:
        parts.append(box("💡 Vì sao hiệu quả", gist(t[4]), "#1d6fb8"))
    if len(parts) < 3:
        return ""
    arrow = '<div class="sda">▼</div>'
    return '<div data-sodo="1" class="sd"><b>🧭 Sơ đồ 1 phút – nhìn ra bản chất</b>' + arrow.join(parts) + "</div>"


def main():
    h = INDEX.read_text(encoding="utf-8")
    a = h.index("const T=") + 8
    T, end = json.JSONDecoder().raw_decode(h[a:])
    n = 0
    for t in T:
        cu = -1  # vị trí khối sơ đồ cũ: dựng lại đúng chỗ cũ để chạy lại không xê dịch
        if "data-sodo" in t[7]:
            cu = t[7].find('<div data-sodo="1"')
            t[7] = strip_sodo(t[7])
        if (CATS is None or t[0] in CATS) and "🖼️" not in t[7]:
            sd = so_do(t)
            if not sd:
                continue
            if cu >= 0:
                k = cu
            elif t[7].lstrip().startswith("<svg"):
                # Bài mở đầu bằng hình (ví dụ tháp Maslow): chèn ngay SAU hình, không chèn vào giữa thẻ svg.
                k = t[7].find("</svg>") + len("</svg>")
            else:
                k = t[7].find(">") + 1  # sau thẻ div bọc ngoài
            t[7] = t[7][:k] + sd + t[7][k:]
            n += 1
    h = h[:a] + json.dumps(T, ensure_ascii=False).replace("];", "] ;") + h[a + end:]
    if 'id="sodo-css"' not in h:
        h = h.replace("</head>", CSS + "</head>", 1)
    INDEX.write_text(h, encoding="utf-8")
    print("Thêm sơ đồ cho", n, "mẹo trong", CATS)


if __name__ == "__main__":
    main()
