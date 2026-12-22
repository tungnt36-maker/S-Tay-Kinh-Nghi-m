# -*- coding: utf-8 -*-
"""Dọn các mẹo trùng ý về thở bụng – giọng nói trong mục Kỹ năng sống & cách thở (23/12/2026).
Ý hay của bài bị xoá đã gom vào chùm 'Giọng nói & thở bụng – bản chất' (m12). Chạy lại không trùng.
  python nguon-bo-sung/don_trung_giong.py          – xoá bài trùng, đánh lại số bài còn lại
  python nguon-bo-sung/don_trung_giong.py --m12    – kèm dựng lại riêng chùm m12 (không phải chạy cả pipeline)
Sau đó chạy tien_ich.py."""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = HERE.parent / "index.html"
A, N, S = "Thở bụng & giọng nói · ", "Nói hay & nhấn trọng âm · ", "Giọng nói & thở bụng – bản chất · "
# bài xoá -> bài đã có đủ ý đó
XOA = {
    A + "Ưu điểm của thở bụng so với thở ngực, thở cổ": "Bài 1",
    A + "Bài 1: Kiểm tra mình đang thở ngực hay thở bụng": "Học bằng hình, bước 1",
    A + "Bài 2: Thở bụng khi nằm (tuần 1)": "Học bằng hình, bước 2",
    A + "Bài 3: Thở bụng khi ngồi, đứng và tư thế nói (tuần 1–2)": "Học bằng hình, bước 3",
    A + "Bài 4: Kéo dài hơi thở ra bằng âm xì (tuần 2)": "Học bằng hình, bước 4; Bài 3",
    A + "Bài 5: Nói trên hơi thở ra: đếm số một hơi (tuần 2)": "Bài 3",
    A + "Bài 6: Giọng bụng thật ra là giọng có cộng hưởng": "Bài 4",
    A + "Bài 9: Tốc độ, ngắt nghỉ, nhấn nhá": "Bài 6; Nói hay & nhấn trọng âm bài 2, 3",
    A + "Bài 13: Chăm sóc giọng hằng ngày và sau buổi live": "Bài 5",
    A + "Bài 14: Lộ trình 4 tuần và cách đo tiến bộ": "Bài 10",
    N + "Bài 7: Thở bụng — gốc của giọng sáng, không hụt hơi": "Học bằng hình, bước 2",
    N + "Bài 8: Giữ hơi để nói câu dài không hụt": "Học bằng hình, bước 4–5; Bài 3",
    N + "Bài 9: Làm giọng sáng lên": "Bài 4; Bài 8",
    N + "Bài 11: Chăm sóc giọng và lịch tập 10–15 phút": "Bài 5; Bài 10",
}
DOI = {
    A + "Bài 7: Thả lỏng cổ họng, hàm, lưỡi": A + "Bài 1: Thả lỏng cổ họng, hàm, lưỡi",
    A + "Bài 8: Phát âm rõ: khẩu hình, phụ âm, dấu thanh": A + "Bài 2: Phát âm rõ: khẩu hình, phụ âm, dấu thanh",
    A + "Bài 10: Khởi động giọng 5 phút trước khi live": A + "Bài 3: Khởi động giọng 5 phút trước khi live",
    A + "Bài 11: Live 2–3 giờ không mệt giọng": A + "Bài 4: Live 2–3 giờ không mệt giọng",
    A + "Bài 12: Kịch bản nói đỡ tốn hơi khi live": A + "Bài 5: Kịch bản nói đỡ tốn hơi khi live",
    N + "Bài 10: Nhấn chữ bằng hơi bụng, không gằn cổ": N + "Bài 7: Nhấn chữ bằng hơi bụng, không gằn cổ",
}


def main():
    h = INDEX.read_text(encoding="utf-8")
    a = h.index("const T=") + 8
    T, end = json.JSONDecoder().raw_decode(h[a:])
    n0 = len(T)
    T = [t for t in T if t[1] not in XOA]
    n1 = len(T)
    for t in T:
        t[1] = DOI.get(t[1], t[1])
        if t[1] == N + "Bài 3: Ngắt nghỉ đúng chỗ":
            t[3] = [x.replace("(xem bài lấy hơi bên dưới)", "(xem bài “Học bằng hình – Thở bụng và nói bằng hơi bụng”)") for x in t[3]]
    if "--m12" in sys.argv:
        def nap(ten):
            sp = importlib.util.spec_from_file_location(ten, HERE / f"{ten}.py")
            m = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(m)
            return m
        argv, sys.argv = sys.argv, sys.argv[:1]
        B, M = nap("build_bosung"), nap("m12_kynang_giong")
        sys.argv = argv
        moi = [B.row(d) for d in M.ENTRIES]
        ten = {r[1] for r in moi}
        T = [t for t in T if t[1] not in ten]
        k = min(i for i, t in enumerate(T) if t[0] == "kynang")
        T[k:k] = moi
    h = h[:a] + json.dumps(T, ensure_ascii=False).replace("];", "] ;") + h[a + end:]
    INDEX.write_text(h, encoding="utf-8")
    print(f"Xoá {n0 - n1} bài trùng; tổng {n0} → {len(T)}")


if __name__ == "__main__":
    main()
