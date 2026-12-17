# -*- coding: utf-8 -*-
"""Ghép nhóm 'Thương hiệu cá nhân' vào sổ tay, đặt ngay SAU nhóm 'Bán hàng giá trị cao' (chạy lại không trùng).
Cùng khuôn với nhóm Bán hàng/Vĩ mô: dùng lại build_html của ../nguon-ban-hang/build_banhang.py.
Chạy SAU build_banhang.py (bước đó đưa nhóm Bán hàng xuống cuối)."""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "index.html"
GROUP_NAME = "Thương hiệu cá nhân – video lộ mặt, bài viết, phễu"
SAU_NHOM = "Bán hàng giá trị cao – BĐS, ô tô, chứng khoán"
PREFIX = "th_"
MODULES = ["t0_ban_do", "t1_dinh_vi", "t2_noi_dung", "t6_video_thao_luan", "t7_chu_de_video", "t3_pheu", "t4_ky_luat", "t5_nghe"]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


BH = _load("build_banhang", HERE.parent / "nguon-ban-hang" / "build_banhang.py")
BH.NGANH = "🎯 Áp vào nghề: môi giới BĐS · bán ô tô · môi giới chứng khoán · chủ shop"
VEH = _load("ve_th", HERE / "ve_th.py")


def build(d):
    h = BH.build_html(d)
    v = d.get("vis") or {}
    for key, goc in (("ch_t", "🔗 Chuỗi nhân quả – nhìn ra bản chất"), ("tl_t", "🕰️ Dòng thời gian"), ("wl_t", "⚖️ Nên làm – Nên tránh")):
        if v.get(key):
            h = h.replace(goc, BH.e(v[key]), 1)
    if d.get("raw"):
        mark = "🖼️ Minh hoạ</div>"
        raw = "".join(d["raw"] if isinstance(d["raw"], list) else [d["raw"]])
        h = h.replace(mark, mark + raw, 1) if mark in h else h.replace(BH.WRAP, BH.WRAP + raw, 1)
    return h


def rows():
    out, cats = [], []
    for m in MODULES:
        mod = _load(m, HERE / f"{m}.py")
        for cat, name in mod.CATS:
            if cat not in [c[0] for c in cats]:
                cats.append([cat, name])
        for d in mod.ENTRIES:
            assert len(d.get("ad") or []) >= 3, d["t"]
            title = d["t"] if d.get("kind") != "key" else "🔑 Key cả cuốn: " + d["t"]
            out.append([d["cat"], f'{d["b"]} · {title}', d["c"], d["ad"], d.get("vs", ""),
                        ("Sai lầm hay gặp: " + d["sl"]) if d.get("sl") else "", d.get("ng", ""), build(d)])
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
    pos = next((i + 1 for i, g in enumerate(G) if g[0] == SAU_NHOM), len(G))
    G.insert(pos, [GROUP_NAME, [c[0] for c in cats_new]])
    h = h[:a] + json.dumps(G, ensure_ascii=False) + h[a + end:]
    INDEX.write_text(h, encoding="utf-8")
    miss = [r[1] for r in rows_new if "🖼️ Minh hoạ" not in r[7]]
    print(f"Thương hiệu cá nhân: {len(rows_new)} mục, {len(cats_new)} chủ đề, tổng {len(T)}; thiếu hình: {miss}")


if __name__ == "__main__":
    main()
