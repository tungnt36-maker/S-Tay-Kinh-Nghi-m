# -*- coding: utf-8 -*-
"""Sửa nhỏ 12/2026: cập nhật mẹo cũ có quy định đã đổi; đổi tên mẹo trùng; gắn nhãn 'kiểm tra văn bản hiện hành'
cho mẹo cũ có nhắc luật. Chạy lại an toàn."""
import json
import re
import sys
from pathlib import Path

INDEX = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "index.html"
NHAN = " – lưu ý: quy định pháp luật có thể thay đổi, kiểm tra văn bản hiện hành (sổ tay ghi đến 12/2026)"


def bo_so_do(h7):
    a = h7.find('<div data-sodo="1"')
    if a < 0:
        return h7
    b = h7.find('<div style="border-left:4px solid #b5651d', a)
    return h7[:a] + h7[b:] if b > a else h7


SUA = {
"Thuế, kinh tế, an toàn · Thuế khi cho thuê nhà": dict(
  c="Từ 1/1/2026, cá nhân cho thuê nhà có doanh thu từ 1 tỷ đồng/năm trở xuống không phải nộp thuế GTGT và thuế TNCN, nhưng vẫn phải khai báo doanh thu với cơ quan thuế. Doanh thu vượt 1 tỷ đồng/năm thì kê khai, nộp thuế theo quy định.",
  ad=["Cộng toàn bộ tiền thuê của các căn trong năm để biết mình ở dưới hay trên ngưỡng 1 tỷ đồng.", "Dưới hoặc bằng 1 tỷ: vẫn khai báo doanh thu đúng hạn theo hướng dẫn của cơ quan thuế (có thể làm trên eTax).", "Trên 1 tỷ: kê khai, nộp thuế theo tỷ lệ trên doanh thu; hỏi cơ quan thuế hoặc kế toán về cách tính phần vượt ngưỡng.", "Ghi rõ trong hợp đồng ai thực hiện khai, nộp thuế (người cho thuê hay bên thuê khai thay).", "Đăng ký tạm trú cho người thuê ở từ 30 ngày trở lên."],
  vs="Ngưỡng miễn thuế được nâng mạnh từ 2026 để giảm gánh nặng cho người cho thuê nhỏ, nhưng cơ quan thuế vẫn cần dữ liệu doanh thu để quản lý – nên khai báo là bắt buộc.",
  ng="Nghị định 68/2026/NĐ-CP (sửa bởi Nghị định 141/2026/NĐ-CP, áp dụng từ 1/1/2026); Luật Cư trú 2020 – cập nhật 12/2026"),
"Kinh doanh nhỏ · Đăng ký hộ kinh doanh": dict(
  ad=["Chuẩn bị: thẻ căn cước, địa chỉ kinh doanh (hợp đồng thuê hoặc giấy tờ nhà), ngành nghề.", "Từ 1/7/2025 không còn cấp huyện: nộp hồ sơ tại cơ quan đăng ký kinh doanh cấp xã/phường (Trung tâm phục vụ hành chính công) hoặc trực tuyến qua Cổng dịch vụ công.", "Kiểm tra ngành nghề có điều kiện (ăn uống, mỹ phẩm, thuốc) cần thêm giấy phép, giấy chứng nhận.", "Sau đăng ký: mở tài khoản ngân hàng riêng cho kinh doanh, tự khai doanh thu (thuế khoán đã bỏ từ 2026).", "Doanh thu từ 1 tỷ đồng/năm trở xuống không phải nộp thuế GTGT, TNCN nhưng vẫn khai báo; vượt 1 tỷ dùng hoá đơn điện tử."],
  ng="Nghị định 168/2025/NĐ-CP về đăng ký doanh nghiệp, hộ kinh doanh; Nghị định 68/2026/NĐ-CP (sửa bởi Nghị định 141/2026/NĐ-CP) – cập nhật 12/2026",
  h7=("UBND quận", "Trung tâm phục vụ hành chính công phường")),
"Thuế · Hộ kinh doanh: kê khai theo doanh thu thật": dict(
  c="Từ 1/1/2026 thuế khoán đã bị bỏ: hộ, cá nhân kinh doanh tự khai doanh thu. Doanh thu từ 1 tỷ đồng/năm trở xuống không phải nộp thuế GTGT và TNCN nhưng vẫn phải khai báo; vượt 1 tỷ thì kê khai, nộp thuế và dùng hoá đơn điện tử. Ghi chép đầy đủ là cách tránh bị truy thu, phạt.",
  ad=["Cộng đủ doanh thu mọi kênh (cửa hàng, sàn thương mại điện tử, mạng xã hội) để biết mình ở dưới hay trên ngưỡng 1 tỷ.", "Dùng tài khoản ngân hàng riêng cho kinh doanh; ghi sổ doanh thu hằng ngày, lưu chứng từ chi phí.", "Doanh thu trên 1 tỷ: dùng hoá đơn điện tử có mã hoặc máy tính tiền kết nối cơ quan thuế.", "Trích riêng tiền thuế mỗi tháng nếu vượt ngưỡng.", "Kiểm tra hướng dẫn mới nhất của cơ quan thuế hoặc nhờ kế toán dịch vụ."],
  ng="Nghị quyết 198/2025/QH15 (bỏ thuế khoán từ 2026); Nghị định 68/2026/NĐ-CP sửa bởi Nghị định 141/2026/NĐ-CP – cập nhật 12/2026"),
}
DOI_TEN = {"Tư duy dài hạn · Tài sản và tiêu sản": ("Tư duy dài hạn · Trước mỗi khoản chi lớn hỏi: thứ này đưa tiền vào túi hay lấy tiền ra?", "Trước mỗi khoản chi lớn, hỏi một câu: thứ này đưa tiền vào túi (cho thuê, kinh doanh, cổ phần, kỹ năng kiếm tiền) hay lấy tiền ra (xe trả góp, đồ hiệu, nhà to hơn nhu cầu)? Người giàu lên mua thứ đưa tiền vào trước, thứ lấy tiền ra sau – và dùng chính dòng tiền từ tài sản để trả cho tiêu sản.")}
LUAT = re.compile(r"(Luật|Nghị định|Thông tư|Nghị quyết \d|Bộ luật)")


def main():
    h = INDEX.read_text(encoding="utf-8")
    a = h.index("const T=") + 8
    T, end = json.JSONDecoder().raw_decode(h[a:])
    n_sua = n_nhan = 0
    for t in T:
        if t[1] in DOI_TEN:
            t[1], t[2] = DOI_TEN[t[1]]
        d = SUA.get(t[1])
        if d:
            n_sua += 1
            t[2] = d.get("c", t[2])
            t[3] = d.get("ad", t[3])
            t[4] = d.get("vs", t[4])
            t[6] = d.get("ng", t[6])
            if "h7" in d:
                t[7] = t[7].replace(*d["h7"])
            t[7] = bo_so_do(t[7])  # sơ đồ sẽ được dựng lại theo nội dung mới
        if (not t[0].startswith(("pl_", "vm_", "bh_")) and LUAT.search(t[6] or "")
                and "cập nhật 12/2026" not in t[6] and "sổ tay ghi đến 12/2026" not in t[6]):
            t[6] = t[6] + NHAN
            n_nhan += 1
    h = h[:a] + json.dumps(T, ensure_ascii=False).replace("];", "] ;") + h[a + end:]
    INDEX.write_text(h, encoding="utf-8")
    print("Sửa", n_sua, "mẹo; gắn nhãn luật cho", n_nhan, "mẹo")


if __name__ == "__main__":
    main()
