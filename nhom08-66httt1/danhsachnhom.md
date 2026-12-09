# Danh Sách Nhóm Và Phân Công Nhiệm Vụ

## 1. Thông Tin Chung

- **Tên nhóm:** nhom08-66httt1
- **Tên lớp học phần:** Quản lý dự án công nghệ thông tin
- **Tên đề tài / dự án:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường
---

## 2. Danh Sách Thành Viên

| STT | Họ và Tên | Mã Sinh Viên | Lớp Sinh Hoạt | Vai Trò Trong Dự Án | Nhiệm Vụ Phân Công | Tỷ Lệ Đóng Góp (%) | Email |
| :-: | :--- | :-: | :-: | :--- | :--- | :-: | :--- |
| 1 | Nguyễn Thị Thu Hoài | 2351170594 | 65KTPM | Nhóm trưởng (PM) |  Task 01: `01_tong_quan_va_muc_tieu.md`<br>Task 03 (đề xuất phân công): `01_co_cau_va_nang_luc_nguon_luc.md` | 100% | hoaiarmy2005@gmail.com |
| 2 | Nguyễn Hải Nam | 2151170574 | 63KTPM2 | Thành viên (BA) | Task 01: `02_tuyen_bo_pham_vi.md`<br>Task 03 (đề xuất phân công): `02_bang_uoc_luong_pert_wbs.md`  | 100% |nguyenhnam241003@gmail.com  |
| 3 | Dương Việt Anh | 2451160742 | 66HTTT1 | Thành viên (Tech Lead) | Task 01: `03_wbs_phan_ra_cong_viec.md`<br>Task 03 (đề xuất phân công): `03_danh_gia_va_can_bang_nguon_luc.md` | 100% | anh519624@gmail.com |
| 4 | Nguyễn Cẩm Vân | 2451160850 | 66HTTT1  | Thành viên (QA/Risk) | Task 01: `04_raci_va_kiem_soat_pham_vi.md`<br>Task 03 (đề xuất phân công): `04_checklist_kiem_tra_uoc_luong.md`  | 100% | nvan61111@gmail.com  |
| 5 | Nguyễn Lê Anh Vũ | 2451160853 | 66HTTT1  | Thành viên (Dev/Docs) | Task 01:  `05_kiem_soat_thay_doi_pham_vi.md`<br>Task 03 (đề xuất phân công): `05_du_toan_chi_phi_va_ha_tang.md` | 100% |  zenom3224@gmail.com |

---

## 3. Cấu Trúc Thư Mục Và Danh Mục Bàn Giao (Deliverables)

Toàn bộ hồ sơ quản lý dự án và mã nguồn (nếu có) phải được đặt trong thư mục nhóm theo cấu trúc khuyến nghị:

```text
nhom08-66httt1/
├── danhsachnhom.md              # Thông tin nhóm và phân công nhiệm vụ
├── README.md                    # (Tùy chọn) Tổng quan dự án và hướng dẫn xem tài liệu/chạy demo
├── docs/                        # Hồ sơ quản lý dự án và báo cáo đồ án
│   ├── 01_project_charter/      # Tôn chỉ dự án, tuyên bố phạm vi
│   ├── 02_ke_hoach/             # WBS, biểu đồ Gantt, kế hoạch chi phí và nhân lực
│   ├── 03_giam_sat_rui_ro/      # Sổ đăng ký rủi ro, biên bản họp, báo cáo tiến độ
│   └── baocao_doan.pdf          # Báo cáo tổng kết đồ án
└── src/                         # (Nếu có) Mã nguồn sản phẩm / prototype minh họa
    ├── backend/
    ├── frontend/
    └── database/
```

---

## 4. Hướng Dẫn Mở Tài Liệu Và Thực Thi Mã Nguồn (Nếu Có)

### 4.1. Công cụ và môi trường yêu cầu
- Công cụ quản lý mã nguồn và phối hợp: **Git** và **GitHub**; nhóm theo dõi công việc bằng GitHub Issues/Projects, trao đổi thay đổi qua Pull Request và làm việc trên nhánh `nhom08-66httt1`.
- Hệ điều hành: **Windows 10/11 64-bit** (có thể dùng hệ điều hành khác nếu cài được các công cụ tương ứng).
- Frontend dự kiến: **React + TypeScript + Vite**, yêu cầu **Node.js 24 LTS** và npm đi kèm.
- Backend dự kiến: **Python 3.12 trở lên** với **FastAPI**.
- Cơ sở dữ liệu dự kiến: **PostgreSQL 16 trở lên**.
- Tích hợp AI: gọi API của nhà cung cấp mô hình AI do nhóm thống nhất; địa chỉ API, tên model và khóa truy cập được cấu hình ở môi trường cục bộ. Không commit API key, mật khẩu hoặc tệp `.env` lên GitHub.
- **Trạng thái công nghệ:** đây là bộ công nghệ đề xuất cho prototype; nhóm cần xác nhận trước khi triển khai và cập nhật phiên bản thực tế trong README nếu có thay đổi.

### 4.2. Các bước cài đặt và khởi chạy
Các lệnh dưới đây là hướng dẫn dự kiến; chúng chỉ chạy được sau khi nhóm bổ sung mã nguồn và các tệp cấu hình phụ thuộc.

1. Clone repo nếu chưa có bản local, sau đó chuyển sang nhánh nhóm và cập nhật mã mới nhất:
   ```powershell
   git clone https://github.com/ThuHoai10/nhom08-66httt1.git
   cd nhom08-66httt1
   git checkout nhom08-66httt1
   git pull origin nhom08-66httt1
   ```
2. Cài Node.js 24 LTS, Python 3.12 trở lên và PostgreSQL 16 trở lên; tạo database theo cấu hình mẫu của dự án.
3. Tạo cấu hình cục bộ từ `.env.example` nếu nhóm cung cấp tệp này. Điền thông tin kết nối database và API AI vào `.env` theo hướng dẫn; không đưa `.env` lên Git.
4. Khởi chạy backend trong một cửa sổ PowerShell (sau khi nhóm tạo `requirements.txt` và ứng dụng FastAPI):
   ```powershell
   cd src/backend
   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```
5. Khởi chạy frontend trong cửa sổ PowerShell khác (sau khi nhóm tạo `package.json`):
   ```powershell
   cd src/frontend
   npm install
   npm run dev
   ```
6. Mở địa chỉ local do Vite hiển thị trong terminal, dùng dữ liệu demo của nhóm và kiểm tra các luồng soạn kế hoạch bài dạy, bài giảng, hoạt động chuyên môn. Nếu cấu trúc hoặc lệnh chạy thực tế khác, làm theo README của mã nguồn.
