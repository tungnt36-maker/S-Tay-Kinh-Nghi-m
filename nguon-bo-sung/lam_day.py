# -*- coding: utf-8 -*-
"""Áp phần làm dày (day_*.py) vào index: thay nói gọn/các bước/vì sao/sai lầm theo tên mẹo (tên giữ nguyên).
Chỉ đổi những trường được cung cấp. Chạy lại an toàn (ghi đè cùng nội dung)."""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "index.html"


def load():
    D = {}
    for f in sorted(HERE.glob("day_*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        D.update(m.D)
    return D


def main():
    D = load()
    h = INDEX.read_text(encoding="utf-8")
    a = h.index("const T=") + 8
    T, end = json.JSONDecoder().raw_decode(h[a:])
    seen = set()
    for t in T:
        d = D.get(t[1])
        if not d:
            continue
        seen.add(t[1])
        if d.get("c"):
            t[2] = d["c"]
        if d.get("ad"):
            t[3] = d["ad"]
        if d.get("vs"):
            t[4] = d["vs"]
        if d.get("sl"):
            t[5] = "Sai lầm hay gặp: " + d["sl"]
    miss = [k for k in D if k not in seen]
    h = h[:a] + json.dumps(T, ensure_ascii=False).replace("];", "] ;") + h[a + end:]
    INDEX.write_text(h, encoding="utf-8")
    print("Làm dày", len(seen), "mẹo; không tìm thấy:", miss)


if __name__ == "__main__":
    main()
