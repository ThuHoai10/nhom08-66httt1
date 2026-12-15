"""Tổng hợp kết quả Google Form khảo sát giáo viên thành bảng Markdown cho Mục 6
của docs/04_yeu_cau_thiet_ke/05_khao_sat_giao_vien.md.

Cách dùng:
    python tong_hop_ket_qua.py ket_qua.csv
    python tong_hop_ket_qua.py ket_qua.csv --phong-van 2,3 --ra ket_qua_tong_hop.md

    ket_qua.csv   Tệp tải từ Google Forms (Câu trả lời -> Tải xuống .csv) hoặc
                  Google Sheets liên kết (Tệp -> Tải xuống -> .csv).
    --phong-van   Số thứ tự GV (theo thứ tự trả lời) mà Nam phỏng vấn rồi tự điền
                  hộ vào form; các GV còn lại được ghi hình thức "Google Forms".
    --ra          Ghi kết quả ra tệp thay vì in ra màn hình.

Script chỉ đọc các cột câu hỏi có mã (A1, B2, ...) nên không đưa thông tin
định danh vào báo cáo. KHÔNG commit tệp .csv lên GitHub (đã chặn bằng .gitignore).
Chỉ dùng thư viện chuẩn của Python 3.
"""
import argparse
import csv
import sys
from collections import Counter

DONG_Y = "Tôi đồng ý tham gia khảo sát"

MOT = {  # câu một lựa chọn: mã -> phương án theo thứ tự trong form
    "A1": ["Tiểu học", "THCS", "THPT"],
    "A3": ["Dưới 5 năm", "5–10 năm", "11–20 năm", "Trên 20 năm"],
    "A4": ["Có", "Không"],
    "B1": ["Dưới 2 giờ", "2–5 giờ", "6–10 giờ", "Trên 10 giờ"],
    "B4": ["Theo Phụ lục IV Công văn 5512", "Mẫu riêng của trường/tổ", "Không theo mẫu cố định"],
    "C1": ["Thường xuyên", "Thỉnh thoảng", "Đã thử 1–2 lần", "Chưa bao giờ"],
    "C4": ["Rất sẵn sàng", "Sẵn sàng", "Phân vân", "Không sẵn sàng"],
    "D4": ["Dàn ý ngắn", "Nội dung chi tiết", "Cả hai – tự chọn"],
}
NHIEU = {  # câu nhiều lựa chọn
    "B2": ["Viết mục tiêu bài học", "Thiết kế hoạt động học tập", "Chuẩn bị học liệu và ví dụ",
           "Soạn bài giảng/trình chiếu", "Chuẩn bị hoạt động chuyên môn"],
    "B5": ["Sinh hoạt tổ theo nghiên cứu bài học", "Chuyên đề", "Dự giờ và rút kinh nghiệm",
           "Hoạt động trải nghiệm"],
    "C2": ["Soạn kế hoạch bài dạy", "Soạn bài giảng", "Tạo câu hỏi/đề kiểm tra", "Tìm ý tưởng hoạt động"],
    "C3": ["Nội dung sai hoặc không chính xác", "Không đúng chương trình/khối lớp",
           "Phải viết câu lệnh dài", "Phải sửa nhiều", "Lo ngại về dữ liệu"],
    "D2": ["Môn học và khối lớp", "Tên bài/chủ đề", "Mục tiêu bài học", "Thời lượng",
           "Đặc điểm chung của lớp", "Thiết bị sẵn có"],
    "D3": ["Sửa trực tiếp nội dung", "Lưu và mở lại", "Tạo lại phương án khác", "Tải xuống Word",
           "Sao chép nhanh"],
}
D1_CHUC_NANG = ["Bản nháp kế hoạch bài dạy", "Dàn ý/nội dung bài giảng", "Gợi ý hoạt động chuyên môn"]
MO = ["B3", "D5", "D6"]
TEN_CAU = {
    "A4": "Tham gia sinh hoạt tổ/nhóm chuyên môn", "B1": "Giờ soạn bài mỗi tuần",
    "B2": "Công việc tốn thời gian nhất (tối đa 2)", "B4": "Mẫu kế hoạch bài dạy đang dùng",
    "B5": "Loại hoạt động chuyên môn thường chuẩn bị", "C1": "Mức độ đã dùng AI",
    "C2": "Đã dùng AI để làm gì", "C3": "Vấn đề khi dùng AI",
    "C4": "Mức sẵn sàng dùng công cụ tạo bản nháp", "D1": "Xếp hạng 3 chức năng (1 = hữu ích nhất)",
    "D2": "Thông tin sẵn sàng nhập", "D3": "Thao tác bắt buộc", "D4": "Mức chi tiết bài giảng",
    "B3": "Khó khăn khi soạn kế hoạch bài dạy", "D5": "Điều khiến không tin tưởng/không dùng",
    "D6": "Góp ý khác",
}
THU_TU_DONG = ["A4", "B1", "B2", "B4", "B5", "C1", "C2", "C3", "C4", "D1", "D2", "D3", "D4"]


def tim_cot(tieu_de, ma):
    for i, t in enumerate(tieu_de):
        if t.strip().startswith(ma + ". "):
            return i
    return None


def lam_sach(s):
    return " ".join((s or "").replace("|", "/").split())


def dem_nhieu(gia_tri, phuong_an):
    """Tách ô nhiều lựa chọn (Google Forms nối bằng ", " hoặc ";"); phương án không chứa dấu phẩy/chấm phẩy nên so khớp chuỗi là đủ."""
    chon, con_lai = [], gia_tri
    for pa in phuong_an:
        if pa in con_lai:
            chon.append(pa)
            con_lai = con_lai.replace(pa, "", 1)
    khac = con_lai.strip(" ,;")
    return chon, khac


def doc(duong_dan):
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        dong = list(csv.reader(f))
    if not dong:
        sys.exit("Tệp CSV rỗng.")
    return dong[0], dong[1:]


def tong_hop(tieu_de, du_lieu, phong_van):
    i_dongy = next((i for i, t in enumerate(tieu_de) if t.strip().startswith("Đồng ý tham gia")), None)
    if i_dongy is None:
        sys.exit("Không thấy cột 'Đồng ý tham gia khảo sát' — có phải tệp tải từ form do tao_google_form.gs tạo?")
    hop_le = [r for r in du_lieu if len(r) > i_dongy and r[i_dongy].strip() == DONG_Y]
    tu_choi = len(du_lieu) - len(hop_le)
    n = len(hop_le)
    if n == 0:
        sys.exit("Chưa có câu trả lời nào đồng ý tham gia.")
    cot = {ma: tim_cot(tieu_de, ma) for ma in list(MOT) + list(NHIEU) + MO + ["A2"]}
    thieu = [ma for ma, i in cot.items() if i is None]
    if thieu:
        sys.exit("Thiếu cột câu hỏi: " + ", ".join(thieu) + ". Không đổi tên câu hỏi trong form.")

    def o(r, ma):
        i = cot[ma]
        return r[i].strip() if i < len(r) else ""

    out = []
    out.append(f"<!-- Sinh bởi khao_sat/tong_hop_ket_qua.py: {n} câu trả lời hợp lệ"
               f"{f', {tu_choi} không đồng ý (loại)' if tu_choi else ''}. -->\n")

    # 6.1
    out.append("### 6.1. Danh sách người tham gia (đã ẩn danh)\n")
    out.append("| Mã | Cấp học | Môn | Kinh nghiệm | Hình thức | Ngày |")
    out.append("|---|---|---|---|---|---|")
    for k, r in enumerate(hop_le, 1):
        ngay = r[0].split(" ")[0] if r and r[0] else ""
        hinh_thuc = "Phỏng vấn (nhóm ghi vào form)" if k in phong_van else "Google Forms"
        out.append(f"| GV{k} | {o(r, 'A1')} | {lam_sach(o(r, 'A2'))} | {o(r, 'A3')} | {hinh_thuc} | {ngay} |")
    out.append("")

    # 6.2
    out.append("### 6.2. Tổng hợp câu hỏi đóng\n")
    out.append(f"Tổng số người: **{n}**. Mẫu nhỏ nên chỉ báo số người, không suy rộng (xem Mục 7).\n")
    out.append("| Câu | Kết quả (số người / tổng) |")
    out.append("|---|---|")
    for ma in THU_TU_DONG:
        if ma == "D1":
            phan = []
            for cn in D1_CHUC_NANG:
                i = next((j for j, t in enumerate(tieu_de) if t.strip().startswith("D1. ") and f"[{cn}]" in t), None)
                hang = [int(r[i]) for r in hop_le if i is not None and i < len(r) and r[i].strip().isdigit()]
                if hang:
                    c = Counter(hang)
                    tb = sum(hang) / len(hang)
                    phan.append(f"{cn}: hạng 1 = {c[1]}, hạng 2 = {c[2]}, hạng 3 = {c[3]} (TB {tb:.1f})")
            ket_qua = "<br>".join(phan) or "Không có dữ liệu"
        elif ma in MOT:
            c = Counter(o(r, ma) for r in hop_le if o(r, ma))
            phan = [f"{pa}: {c.pop(pa, 0)}/{n}" for pa in MOT[ma]]
            phan += [f"Khác – {lam_sach(k)}: {v}/{n}" for k, v in c.items()]
            ket_qua = "; ".join(phan)
        else:
            c, khac, tra_loi = Counter(), [], 0
            for r in hop_le:
                v = o(r, ma)
                if not v:
                    continue
                tra_loi += 1
                chon, k = dem_nhieu(v, NHIEU[ma])
                c.update(chon)
                if k:
                    khac.append(lam_sach(k))
            phan = [f"{pa}: {c[pa]}/{n}" for pa in NHIEU[ma]]
            if khac:
                phan.append(f"Khác: {len(khac)}/{n} ({'; '.join(khac)})")
            if tra_loi < n:
                phan.append(f"_({n - tra_loi} người bỏ qua)_")
            ket_qua = "; ".join(phan)
        out.append(f"| {ma} – {TEN_CAU[ma]} | {ket_qua} |")
    out.append("")

    # Nguyên văn câu hỏi mở để nhóm gom chủ đề cho 6.3
    out.append("### Phụ lục: câu trả lời mở (nguyên văn, dùng để viết Mục 6.3)\n")
    out.append("> Kiểm tra và xóa mọi tên người, tên trường, tên học sinh trước khi đưa lên GitHub.\n")
    for ma in MO:
        out.append(f"**{ma} – {TEN_CAU[ma]}**\n")
        co = False
        for k, r in enumerate(hop_le, 1):
            v = lam_sach(o(r, ma))
            if v:
                out.append(f"- GV{k}: “{v}”")
                co = True
        if not co:
            out.append("- (không có)")
        out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--phong-van", default="", help="vd: 2,3")
    ap.add_argument("--ra", help="tệp .md đầu ra")
    a = ap.parse_args()
    pv = {int(x) for x in a.phong_van.split(",") if x.strip()}
    tieu_de, du_lieu = doc(a.csv)
    kq = tong_hop(tieu_de, du_lieu, pv)
    if a.ra:
        with open(a.ra, "w", encoding="utf-8") as f:
            f.write(kq + "\n")
        print("Đã ghi", a.ra)
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(kq)


if __name__ == "__main__":
    main()
