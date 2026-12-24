# -*- coding: utf-8 -*-
"""Làm nhẹ index.html để mở nhanh.
Trường t[7] (bảng, sơ đồ, hình) của mỗi bài được đưa ra chi-tiet/<mã>.json, trong index.html chỉ còn "@@<mã>/<số>".
Trang tự tải khi người đọc bấm vào bài. Bài nào t[7] vẫn là HTML nằm thẳng trong index.html thì trang vẫn hiện bình thường.

  python3 nguon-bo-sung/tach_file.py          tách các bài còn nằm thẳng trong index.html (chạy SAU khi thêm/sửa bài)
  python3 nguon-bo-sung/tach_file.py --gop    gộp ngược lại thành 1 file đầy đủ (chạy TRƯỚC khi dùng script sửa hàng loạt t[7])
  python3 nguon-bo-sung/tach_file.py --don    tách, rồi xoá file chi-tiet không còn bài nào dùng
"""
import hashlib, json, re, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
INDEX, CT = R / "index.html", R / "chi-tiet"
CO = 150_000  # cỡ mỗi file, byte
MA = re.compile(r"^@@([0-9a-f]{12})/(\d+)$")


def main():
    s = INDEX.read_text(encoding="utf-8")
    i = s.index("const T=") + 8
    d, e = json.JSONDecoder().raw_decode(s[i:])
    if "--gop" in sys.argv:
        kho = {}
        for t in d:
            m = MA.match(t[7] or "")
            if m:
                k = m[1]
                if k not in kho:
                    kho[k] = json.loads((CT / f"{k}.json").read_text(encoding="utf-8"))
                t[7] = kho[k][int(m[2])]
    else:
        CT.mkdir(exist_ok=True)
        lo, co = [], 0

        def ghi():
            nonlocal lo, co
            if not lo:
                return
            b = json.dumps([t[7] for t in lo], ensure_ascii=False, separators=(",", ":")).encode("utf-8")
            k = hashlib.sha256(b).hexdigest()[:12]
            (CT / f"{k}.json").write_bytes(b)
            for n, t in enumerate(lo):
                t[7] = f"@@{k}/{n}"
            lo, co = [], 0
        for t in d:
            if len(t) > 7 and t[7] and not MA.match(t[7]):
                c = len(t[7].encode("utf-8"))
                if lo and co + c > CO:
                    ghi()
                lo.append(t); co += c
        ghi()
        if "--don" in sys.argv:
            dung = {m[1] for t in d if (m := MA.match(t[7] or ""))}
            for f in CT.glob("*.json"):
                if f.stem not in dung:
                    f.unlink()
    x = s[:i] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[i + e:]
    # mã phiên bản: trang đang mở so với phien-ban.txt để biết có bản mới. Sửa index.html kiểu gì cũng phải chạy lại file này trước khi đăng
    the = re.compile(r'(<meta name="phien-ban" content=")[^"]*(">)')
    x = the.sub(r"\1\2", x, count=1)
    pb = hashlib.sha256(x.encode("utf-8")).hexdigest()[:12]
    INDEX.write_text(the.sub(rf"\g<1>{pb}\g<2>", x, count=1), encoding="utf-8")
    (R / "phien-ban.txt").write_text(pb + "\n", encoding="utf-8")
    print("bài", len(d), "| index", INDEX.stat().st_size, "byte | file chi tiết", len(list(CT.glob("*.json"))) if CT.exists() else 0)


main()
