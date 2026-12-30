# 03. Quản lý Chất lượng (QA/QC) và Truyền thông dự án (Ch. 6 & 8)

> **Trạng thái:** Khung cấu trúc (cập nhật theo Hướng dẫn Đồ án Cuối kỳ CSE392) — chờ điền dữ liệu và xác nhận.  
> **Phụ trách:** Nguyễn Cẩm Vân (`CamVan3` – Phần 1: QA/QC) · Nguyễn Thị Thu Hoài (`ThuHoai10` – Phần 2: Truyền thông & 2 biên bản họp).

---

## Phần 1: Kế hoạch Chất lượng (Chương 6)

### 1.1. 05 chỉ tiêu chất lượng theo ISO/IEC 25010

| STT | Đặc tính ISO/IEC 25010 | Chỉ tiêu định lượng cho đề tài | Cách đo / Phương pháp kiểm tra | Ngưỡng đạt |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Chức năng (Functional Suitability)** | `[Ví dụ: Tỷ lệ Pass test case 3 luồng AI & CRUD]` | `[Kiểm thử chức năng #26]` | `[Điền %]` |
| 2 | **Hiệu năng (Performance Efficiency)** | `[Ví dụ: Thời gian phản hồi tạo bản nháp AI / tải trang]` | `[Đo thời gian thực tế / timeout]` | `[Điền giây]` |
| 3 | **An toàn thông tin (Security)** | `[Ví dụ: 0 khóa API lộ trên Git, 0 dữ liệu PII học sinh]` | `[Quét repo, kiểm tra .env/validation]` | `[Điền]` |
| 4 | **Tính sử dụng (Usability)** | `[Ví dụ: Responsive desktop/mobile, thao tác ≤ N bước]` | `[Đánh giá wireframe/UI thực tế]` | `[Điền]` |
| 5 | **Khả năng bảo trì (Maintainability)** | `[Ví dụ: Tách module frontend/backend, có README chạy local]` | `[Code review & chạy thử máy khác]` | `[Điền]` |

### 1.2. Definition of Done (DoD) — 4–5 điều kiện tối thiểu

Một GitHub Issue chỉ được phép kéo sang cột **`Done`** khi đạt đủ:
- [ ] `[Điều kiện 1: Hoàn thành đúng đầu ra (Deliverable) và tiêu chí nghiệm thu của Issue]`
- [ ] `[Điều kiện 2: Đã được reviewer / QA kiểm tra đạt tiêu chí chất lượng]`
- [ ] `[Điều kiện 3: Commit đúng chuẩn nhánh nhóm, gắn Refs/Closes #<issue-id>]`
- [ ] `[Điều kiện 4: Không còn lỗi nghiêm trọng hoặc tệp rác/secret]`
- [ ] `[Điều kiện 5 (tùy chọn): Đã cập nhật đồng bộ tài liệu liên quan & trường Estimate/Date]`

### 1.3. Nhật ký kiểm soát chất lượng / Review mẫu (tối thiểu 05 dòng)

| STT | Ngày | Đối tượng (Tài liệu / Issue / PR) | Người kiểm tra | Nội dung kiểm tra | Kết quả (Pass / Fail) | Ghi chú / Hành động |
| :-: | :---: | :--- | :--- | :--- | :-: | :--- |
| 1 | `[DD/MM]` | `[Issue / File]` | `[Tên]` | `[Nội dung]` | `[Pass/Fail]` | `[Ghi chú]` |
| 2 | `[DD/MM]` | `[Issue / File]` | `[Tên]` | `[Nội dung]` | `[Pass/Fail]` | `[Ghi chú]` |
| 3 | `[DD/MM]` | `[Issue / File]` | `[Tên]` | `[Nội dung]` | `[Pass/Fail]` | `[Ghi chú]` |
| 4 | `[DD/MM]` | `[Issue / File]` | `[Tên]` | `[Nội dung]` | `[Pass/Fail]` | `[Ghi chú]` |
| 5 | `[DD/MM]` | `[Issue / File]` | `[Tên]` | `[Nội dung]` | `[Pass/Fail]` | `[Ghi chú]` |

---

## Phần 2: Truyền thông & Các bên liên quan (Chương 8)

### 2.1. Độ phức tạp kênh giao tiếp

Với số thành viên nhóm `n = 5`:

$$K = \frac{n(n - 1)}{2} = \frac{5 \times 4}{2} = 10 \text{ kênh}$$

*(Nếu tính thêm Giảng viên hướng dẫn `n = 6` thì `K = 15` kênh — ghi chú rõ phạm vi tính.)*

### 2.2. Stakeholder Register (Ma trận Power / Interest)

| STT | Bên liên quan | Vai trò | Quyền lực (Power) | Mức quan tâm (Interest) | Nhóm chiến lược | Cách quản lý / trao đổi |
| :-: | :--- | :--- | :-: | :-: | :--- | :--- |
| 1 | Giảng viên hướng dẫn (Đỗ Oanh Cường) | Đánh giá, định hướng | Cao | Cao | Manage Closely | `[Điền]` |
| 2 | Nguyễn Thị Thu Hoài | PM / Nhóm trưởng | `[ ]` | `[ ]` | `[ ]` | `[Điền]` |
| 3 | Dương Việt Anh | Tech Lead | `[ ]` | `[ ]` | `[ ]` | `[Điền]` |
| 4 | Nguyễn Hải Nam, Nguyễn Lê Anh Vũ | BA / Dev | `[ ]` | `[ ]` | `[ ]` | `[Điền]` |
| 5 | Nguyễn Cẩm Vân | QA / Risk | `[ ]` | `[ ]` | `[ ]` | `[Điền]` |
| 6 | Giáo viên phổ thông (người dùng thử nghiệm) | Khảo sát / đánh giá | `[ ]` | `[ ]` | `[ ]` | `[Điền]` |

### 2.3. Communication Matrix

| Nội dung truyền thông | Người gửi | Người nhận | Kênh | Tần suất | Đầu ra lưu trữ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Cập nhật tiến độ & blocker | Cả nhóm | PM & nhóm | GitHub Issues/Project + Zalo/Discord | `[Điền]` | Comment Issue / Board |
| Họp định kỳ tuần | PM | Cả nhóm | Online / Trực tiếp | 1 lần/tuần | Biên bản họp (Mục 2.4) |
| Báo cáo mốc & xin phản hồi | PM | GVHD | Email / Buổi hướng dẫn | `[Điền]` | Repo / Slide |
| Báo lỗi / kết quả review | QA/Risk | Dev/Tech Lead | GitHub Issues / PR | Khi phát sinh | Nhật ký QC (Mục 1.3) |

### 2.4. 02 Biên bản họp định kỳ thực tế (tính từ 28/12/2026 trở đi)

#### Biên bản họp số 01
- **Ngày họp:** `[DD/MM/YYYY — từ 28/12/2026]` | **Thành viên tham gia:** `[Danh sách]` | **Vắng:** `[Không / Tên]`
- **Việc đã hoàn thành:** `[Liệt kê]`
- **Vướng mắc / Rủi ro:** `[Liệt kê]`
- **Phân công tiếp theo & Deadline:** `[Người – Việc – Hạn]`

#### Biên bản họp số 02
- **Ngày họp:** `[DD/MM/YYYY]` | **Thành viên tham gia:** `[Danh sách]` | **Vắng:** `[Không / Tên]`
- **Việc đã hoàn thành:** `[Liệt kê]`
- **Vướng mắc / Rủi ro:** `[Liệt kê]`
- **Phân công tiếp theo & Deadline:** `[Người – Việc – Hạn]`
