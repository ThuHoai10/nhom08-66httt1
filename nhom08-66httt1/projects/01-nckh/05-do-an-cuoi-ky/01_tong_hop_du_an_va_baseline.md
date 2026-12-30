# 01. Tổng hợp dự án và khóa Baseline cuối kỳ

> **Trạng thái:** Khung cấu trúc (cập nhật theo Hướng dẫn Đồ án Cuối kỳ CSE392) — chờ điền dữ liệu và xác nhận.  
> **Người phụ trách chính:** Nguyễn Thị Thu Hoài (`ThuHoai10` – PM)  
> **Hạn dự kiến:** Trước buổi bảo vệ chính thức 24 giờ (tạm tính `14/01/2027`, cập nhật khi có lịch thi).

---

## 1. Project Charter rút gọn (1 trang)

- **Tên đề tài:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn
- **Bài toán / Vấn đề cần giải quyết:** `[Kế thừa từ Task 01 - 01_tong_quan_va_muc_tieu.md]`
- **03 mục tiêu SMART:**
  1. `[Mục tiêu 1]`
  2. `[Mục tiêu 2]`
  3. `[Mục tiêu 3]`
- **Thành viên và vai trò:**

| STT | Họ tên | MSSV | GitHub Username | Vai trò |
| :-: | :--- | :---: | :--- | :--- |
| 1 | Nguyễn Thị Thu Hoài | `2351170594` | `ThuHoai10` | Nhóm trưởng / PM |
| 2 | Nguyễn Hải Nam | `2151170574` | `NguyenHNam241` | BA |
| 3 | Dương Việt Anh | `2451160742` | `VietAnh2301` | Tech Lead |
| 4 | Nguyễn Cẩm Vân | `2451160850` | `CamVan3` | QA / Risk |
| 5 | Nguyễn Lê Anh Vũ | `2451160853` | `Zenom3224` | Dev / Docs |

- **Ràng buộc chính:** `[Thời gian, ngân sách, phạm vi prototype, bảo mật API/dữ liệu]`

---

## 2. Tóm tắt 3 Baseline kế thừa từ Task 01–04

> *Chỉ chốt số liệu sau khi sửa dứt điểm các lỗi tồn đọng ở Mục 3 để đảm bảo đồng bộ WBS – PERT – CPM – BAC (tiêu chí F01).*

| Baseline | Chỉ số chính cần khóa | Giá trị (từ Task 01–04) | Nguồn đối chiếu | Trạng thái |
| :--- | :--- | :--- | :--- | :-: |
| **Scope Baseline** | Số gói WBS In-Scope (cấp 3) / Out-of-Scope | `26` gói In-Scope / `[Điền danh mục Out-of-Scope]` | Task 01 (`02`, `03`) | `[ ]` |
| **Resource Baseline** | Tổng PERT `E` (giờ), Focus Factor, dự phòng rủi ro, Utilization sau cân bằng tải | `E = 328,5h` (`σ = 9,5h`); FF = `0,75`; DP `15%` = `49,3h`; sau leveling `63,56%–89,79%` | Task 03 (`01`, `02`, `03`) | `[ ]` |
| **Schedule Baseline** | Đường găng, $D_{CP}$, ngày bắt đầu/kết thúc, `Z-score` | `#15 → #16 → #17 → #18 → #19 → #22 → #24 → #26 → #27/#28`; $D_{CP} = 86$ ngày (`23/12/2026–18/03/2027`); `Z ≈ 0,80 / 0,76` | Task 04 (`02`, `03`) | `[ ]` |

---

## 3. Nhật ký sửa lỗi tồn đọng Task 01–04

| STT | Nguồn (Task / File) | Lỗi / Nhận xét tồn đọng | Người sửa | Trạng thái | Commit SHA |
| :-: | :--- | :--- | :--- | :-: | :--- |
| 1 | Task 03 (`02_bang_uoc_luong_pert_wbs.md`) | Xác nhận O/M/P & Basis of Estimates cá nhân của Tech Lead (7 gói: `1.1.4`, `1.3.3`, `1.3.4`, `1.4.1`, `1.4.4`, `1.4.5`, `1.4.7`) | Dương Việt Anh | `[ ]` | `[Điền SHA]` |
| 2 | Task 03 (`03`) vs Task 04 (`03`) | Đồng bộ người hỗ trợ gói `1.4.6` / `#22` (3,0h: Cẩm Vân vs Thu Hoài) | PM & Tech Lead | `[ ]` | `[Điền SHA]` |
| 3 | Task 03 (`01`, `03`, `04` - C09, C11, C12) | Chốt xác nhận lịch rảnh, self-assessment Skill Matrix (3 bạn còn lại) & thông số máy/API/dữ liệu | Cả nhóm | `[ ]` | `[Điền SHA]` |
| 4 | Task 02 / Issues `#4`, `#25` | Chốt xử lý (đóng/gộp) 2 Issue mã WBS cũ | Nguyễn Thị Thu Hoài | `[ ]` | `[Điền SHA]` |
| 5 | `[Bổ sung nhận xét khác của GVHD nếu có]` | `[Nội dung]` | `[Tên]` | `[ ]` | `[Điền SHA]` |
