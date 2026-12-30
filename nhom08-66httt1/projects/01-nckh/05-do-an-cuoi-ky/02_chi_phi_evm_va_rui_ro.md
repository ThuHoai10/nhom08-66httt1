# 02. Chi phí (EVM) và Quản trị rủi ro (Ch. 5 & 9)

> **Trạng thái:** Khung cấu trúc (cập nhật theo Hướng dẫn Đồ án Cuối kỳ CSE392) — chờ điền dữ liệu và xác nhận.  
> **Phụ trách:** Nguyễn Lê Anh Vũ (`Zenom3224` – Mục 1 & 2: BAC/PV/EVM) · Nguyễn Cẩm Vân (`CamVan3` – Mục 3: Risk Register).

---

## 1. Dự toán chi phí và BAC

> **Công thức theo hướng dẫn:** `BAC = (Tổng giờ PERT E × Đơn giá Junior/Fresher IT VN [150.000–250.000 VNĐ/h] + Hạ tầng/Cloud) × (1 + 10% dự phòng)`  
> *(Lưu ý: Tách bạch rõ với chi phí tiền mặt 0 VNĐ ở Task 03 `05_du_toan_chi_phi_va_ha_tang.md`; dùng BAC này cho EVM và giá gói thầu HSMT ở Tệp 04.)*

### 1.1. Giả định đơn giá & Tổng hợp BAC

| Hạng mục | Khối lượng / Cơ sở | Đơn giá (VNĐ) | Thành tiền (VNĐ) | Ghi chú |
| :--- | :--- | ---: | ---: | :--- |
| Nhân công quy đổi (Junior/Fresher IT VN) | `328,5 giờ` (PERT `E` Task 03) | `[Chọn trong 150.000–250.000]` | `[Tính]` | `[Giải thích mức chọn]` |
| Hạ tầng / Cloud / VPS (dự phòng) | Kế thừa Task 03 file `05` | `[Điền]` | `[Điền]` | `[Ví dụ VPS + AI API]` |
| **Tổng trước dự phòng** | | | `[Tính]` | |
| **Dự phòng quản lý / rủi ro (10%)** | `10% × Tổng trước dự phòng` | — | `[Tính]` | |
| **Tổng BAC (Budget At Completion)** | | | `[Tính]` | Dùng làm giá gói thầu Tệp 04 |

### 1.2. Phân bổ PV (Planned Value) theo từng Milestone (WBS cấp 2)

| Milestone | WBS | Tổng E (giờ) | Tỷ trọng (%) | PV kế hoạch (VNĐ) | PV lũy kế (VNĐ) |
| :--- | :---: | ---: | ---: | ---: | ---: |
| `1.1` Khởi tạo và quản lý phạm vi | `1.1.1–1.1.7` | `82,3` | `25,05%` | `[Tính]` | `[Tính]` |
| `1.2` Nghiên cứu và đặc tả yêu cầu | `1.2.1–1.2.4` | `40,7` | `12,39%` | `[Tính]` | `[Tính]` |
| `1.3` Phân tích và thiết kế giải pháp | `1.3.1–1.3.4` | `40,2` | `12,24%` | `[Tính]` | `[Tính]` |
| `1.4` Xây dựng prototype Web tích hợp AI | `1.4.1–1.4.7` | `110,0` | `33,49%` | `[Tính]` | `[Tính]` |
| `1.5` Kiểm thử, đánh giá và bàn giao | `1.5.1–1.5.4` | `55,3` | `16,83%` | `[Tính]` | `[Tính]` |
| Dự phòng 10% (nếu phân bổ hoặc giữ riêng) | — | — | — | `[Ghi rõ cách xử lý]` | `[Tính]` |
| **Tổng** | **26 gói** | **328,5** | **100%** | **`[BAC]`** | **`[BAC]`** |

---

## 2. Bài toán EVM tại mốc giả lập 50% thời gian

- **Mốc đánh giá giả lập:** `50%` thời gian dự án — ngày `[Điền ngày cụ thể]`
- **Dữ liệu đầu vào giả lập:**
  - `BAC` = `[Điền từ Mục 1]` VNĐ
  - `PV` = `[Tính theo lịch]` VNĐ
  - `EV` = `[Chọn khối lượng hoàn thành thực tế × BAC]` VNĐ
  - `AC` = `[Chọn chi phí thực tế đã chi]` VNĐ

| Chỉ số | Công thức | Kết quả | Nhận định (tốt / cảnh báo) |
| :--- | :--- | ---: | :--- |
| **SV** (Schedule Variance) | `EV − PV` | `[Tính]` | `[Vượt / chậm tiến độ]` |
| **CV** (Cost Variance) | `EV − AC` | `[Tính]` | `[Tiết kiệm / vượt chi]` |
| **SPI** (Schedule Performance Index) | `EV / PV` | `[Tính]` | `[< 1 / = 1 / > 1]` |
| **CPI** (Cost Performance Index) | `EV / AC` | `[Tính]` | `[< 1 / = 1 / > 1]` |
| **EAC** (Estimate At Completion) | `BAC / CPI` | `[Tính]` | `[Dự báo tổng chi phí]` |
| **VAC** (Variance At Completion) | `BAC − EAC` | `[Tính]` | `[Dư / thiếu dự báo]` |

### 02 hành động điều chỉnh đề xuất
1. **Hành động 1:** `[Mô tả hành động, mục tiêu tác động SPI/CPI, người phụ trách]`
2. **Hành động 2:** `[Mô tả hành động, mục tiêu tác động SPI/CPI, người phụ trách]`

---

## 3. Sổ đăng ký rủi ro (Risk Register — tối thiểu 08–10 rủi ro)

> **Thang điểm:** `P` (Xác suất 1–5) × `I` (Tác động 1–5) = Điểm rủi ro (1–25).  
> **Chiến lược:** `Avoid` / `Mitigate` / `Transfer` / `Accept`.  
> **Bắt buộc:** Gắn `Issue #` cho **03 rủi ro mức cao nhất** (nhãn `risk:high`).

| Mã | Nhóm | Mô tả rủi ro | P (1–5) | I (1–5) | P × I | Chiến lược | Biện pháp phòng ngừa / ứng phó | Risk Owner | GitHub Issue # |
| :-: | :--- | :--- | :-: | :-: | :-: | :--- | :--- | :--- | :-: |
| `R-01` | Tiến độ / Lịch biểu | Trễ nhánh găng / rework do Fast Tracking (`#22→#24`, `#26/#27→#28`) | `[ ]` | `[ ]` | `[ ]` | `Mitigate` | `[Điền]` | `[Owner]` | `[#... risk:high]` |
| `R-02` | Kỹ thuật / Hạ tầng | API AI timeout, hết quota Free Tier hoặc cold start khi demo | `[ ]` | `[ ]` | `[ ]` | `Mitigate` | `[Điền]` | `[Owner]` | `[#... risk:high]` |
| `R-03` | Nguồn lực | Quá tải/SPOF ở Tech Lead & Dev/Docs; lịch học/thi làm giảm Capacity | `[ ]` | `[ ]` | `[ ]` | `Mitigate` | `[Điền]` | `[Owner]` | `[#... risk:high]` |
| `R-04` | Bảo mật | Lộ khóa API hoặc gửi dữ liệu cá nhân học sinh lên API bên thứ ba | `[ ]` | `[ ]` | `[ ]` | `Avoid` | `[Điền]` | `[Owner]` | — |
| `R-05` | Chất lượng AI | Đầu ra AI sai cấu trúc, thiếu chính xác chuyên môn sư phạm | `[ ]` | `[ ]` | `[ ]` | `Mitigate` | `[Điền]` | `[Owner]` | — |
| `R-06` | Phạm vi | Thay đổi yêu cầu (Scope Creep) không qua Change Request | `[ ]` | `[ ]` | `[ ]` | `Avoid` | `[Điền]` | `[Owner]` | — |
| `R-07` | Môi trường | Khác biệt phiên bản/môi trường cài đặt giữa 5 laptop thành viên | `[ ]` | `[ ]` | `[ ]` | `Mitigate` | `[Điền]` | `[Owner]` | — |
| `R-08` | Dữ liệu / Khảo sát | Thiếu mẫu phản hồi giáo viên để kiểm chứng chất lượng đầu ra | `[ ]` | `[ ]` | `[ ]` | `Accept/Mitigate` | `[Điền]` | `[Owner]` | — |
| `R-09` | `[Tùy chọn]` | `[Bổ sung rủi ro 9]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[Điền]` | `[Owner]` | — |
| `R-10` | `[Tùy chọn]` | `[Bổ sung rủi ro 10]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[Điền]` | `[Owner]` | — |
