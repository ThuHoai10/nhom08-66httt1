# 04. Hồ sơ gói thầu CNTT rút gọn & Chấm thầu mẫu (Ch. 10)

> **Trạng thái:** Khung cấu trúc (cập nhật theo Hướng dẫn Đồ án Cuối kỳ CSE392) — chờ điền dữ liệu và xác nhận.  
> **Người phụ trách chính:** Nguyễn Hải Nam (`NguyenHNam241` – BA) · Phối hợp rà kỹ thuật: Dương Việt Anh (`VietAnh2301`).

---

## 1. Hồ sơ mời thầu (HSMT) rút gọn (4 phần)

### 1.1. Thông tin gói thầu
- **Tên gói thầu:** Xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn
- **Giá gói thầu:** `[Lấy đúng bằng BAC tại Tệp 02]` VNĐ
- **Thời gian thực hiện:** `[Khớp Baseline Task 04: 90 ngày / 23/12/2026–23/03/2027]`
- **Hình thức lựa chọn nhà thầu (theo Luật Đấu thầu 2023):** `[Chọn và giải thích: Đấu thầu rộng rãi / Hạn chế / Chào hàng cạnh tranh / Chỉ định thầu rút gọn]`
- **Loại hợp đồng (theo Luật Đấu thầu 2023):** `[Chọn và giải thích: Hợp đồng trọn gói / Đơn giá cố định / Thời gian]`

### 1.2. Yêu cầu năng lực & kinh nghiệm
- **Doanh thu bình quân năm:** `[Điền ngưỡng]`
- **Hợp đồng tương tự:** `[Số lượng, giá trị tối thiểu, lĩnh vực EdTech/Web/AI]`
- **Nhân sự chủ chốt:** PM, Tech Lead, QA (yêu cầu kinh nghiệm, bằng cấp/chứng chỉ)

### 1.3. Yêu cầu kỹ thuật (TOR)
- **Tóm tắt phân hệ từ WBS (Task 01):**
  - `[Phân hệ 1: Kế hoạch bài dạy]`
  - `[Phân hệ 2: Dàn ý / nội dung bài giảng]`
  - `[Phân hệ 3: Gợi ý hoạt động chuyên môn]`
  - `[Phân hệ 4: Quản lý bản nháp CRUD, đăng nhập demo, bảo mật API]`
- **SLA & Yêu cầu chất lượng (kế thừa Tệp 03):** `[Uptime, thời gian phản hồi, bảo mật API, không PII]`

### 1.4. Điều khoản Hợp đồng, Bảo đảm & Thang 100 điểm kỹ thuật
- **Tiến độ thanh toán (3 đợt):**
  - Đợt 1: `[%]` khi `[Điều kiện]`
  - Đợt 2: `[%]` khi `[Điều kiện]`
  - Đợt 3: `[%]` khi `[Điều kiện]`
- **Bảo đảm dự thầu (1–3%):** `[% → Số tiền VNĐ]`
- **Bảo đảm thực hiện hợp đồng (2–10%):** `[% → Số tiền VNĐ]`
- **Bảo hành:** `12 tháng` sau nghiệm thu bàn giao
- **Phạt chậm tiến độ:** `[Ví dụ: X%/tuần, tối đa Y% giá trị HĐ]`
- **Thang 100 điểm kỹ thuật (ngưỡng đạt ≥ 75/100):**

| STT | Tiêu chí kỹ thuật | Điểm tối đa | Ghi chú |
| :-: | :--- | :-: | :--- |
| 1 | Kiến trúc, giải pháp kỹ thuật & tích hợp AI | `[ ]` | |
| 2 | Đáp ứng yêu cầu nghiệp vụ 3 luồng & bảo mật dữ liệu | `[ ]` | |
| 3 | Năng lực, kinh nghiệm & nhân sự chủ chốt (PM, Tech Lead, QA) | `[ ]` | |
| 4 | Kế hoạch triển khai, kiểm thử & đảm bảo chất lượng (SLA) | `[ ]` | |
| 5 | Bảo hành, hỗ trợ & chuyển giao | `[ ]` | |
| **Tổng** | | **100** | Ngưỡng đạt: **`≥ 75`** |

---

## 2. Thực hành chấm thầu 3 nhà thầu (NT-A, NT-B, NT-C)

- **Phương pháp:** Kết hợp **Kỹ thuật (30%) + Giá (70%)**, ngưỡng đạt kỹ thuật `≥ 75/100`.
- **Công thức:**

$$Đ_{\text{Giá}, i} = \frac{G_{\min\text{ (đạt KT)}}}{G_i} \times 100$$

$$Đ_{\text{TH}, i} = 0{,}30 \cdot Đ_{\text{KT}, i} + 0{,}70 \cdot Đ_{\text{Giá}, i}$$

> **Yêu cầu bắt buộc:** Thiết kế **01 nhà thầu giá rẻ nhưng bị loại kỹ thuật** (`Đ_KT < 75`, **không** đưa vào tính $G_{\min}$).

| Nhà thầu | Giá dự thầu $G_i$ (VNĐ) | Điểm KT $Đ_{\text{KT}, i}$ (/100) | Đạt KT (≥ 75)? | Điểm Giá $Đ_{\text{Giá}, i}$ | Điểm tổng hợp $Đ_{\text{TH}, i}$ | Xếp hạng / Kết luận |
| :--- | ---: | ---: | :-: | ---: | ---: | :--- |
| **NT-A** | `[Điền]` | `[Điền]` | `[Có/Không]` | `[Tính]` | `[Tính]` | `[Kết luận]` |
| **NT-B** | `[Điền]` | `[Điền]` | `[Có/Không]` | `[Tính]` | `[Tính]` | `[Kết luận]` |
| **NT-C** *(giá rẻ, loại KT)* | `[Thấp nhất]` | `[< 75]` | **Không** | — *(loại, không xét $G_{\min}$)* | — | **Loại kỹ thuật** |

### Kết luận lựa chọn nhà thầu trúng thầu
- **Đơn vị trúng thầu đề xuất:** `[NT-A hoặc NT-B]`
- **Giải thích lý do:** `[So sánh điểm kỹ thuật, điểm giá, rủi ro triển khai và lý do loại NT-C]`
