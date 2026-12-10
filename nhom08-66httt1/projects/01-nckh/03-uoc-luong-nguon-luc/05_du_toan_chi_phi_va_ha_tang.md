# Dự Toán Chi Phí Và Hạ Tầng Dự Án

## Thông Tin Tài Liệu

- **Tên dự án:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn
- **Nhóm thực hiện:** nhom08-66httt1
- **Học phần:** Quản lý dự án công nghệ thông tin — **GVHD:** Đỗ Oanh Cường
- **Mã tài liệu:** Task 03 – Phần 05 (`05_du_toan_chi_phi_va_ha_tang.md`)
- **Người thực hiện:** Nguyễn Lê Anh Vũ (MSV: `2451160853` — Vai trò: Dev/Docs)
- **Người rà soát:** Nguyễn Cẩm Vân (QA/Risk), Nguyễn Thị Thu Hoài (PM)
- **Phiên bản:** `v0.1` *(Dự thảo — chờ đối chiếu khóa số liệu giờ công chính thức từ `02_bang_uoc_luong_pert_wbs.md` và `03_danh_gia_va_can_bang_nguon_luc.md`)*
- **Ngày lập:** 10/12/2026

---

## 1. Mục Tiêu Và Nguyên Tắc Lập Dự Toán

Tài liệu này xác định đường cơ sở chi phí (**Cost Baseline**), cơ cấu chi phí nhân sự, chi phí hạ tầng kỹ thuật, chi phí dịch vụ AI API và quỹ dự phòng cho toàn bộ **26 gói công việc WBS (`1.1.1` – `1.5.4`)** gắn với **7 sản phẩm bàn giao (`D1` – `D7`)**.

Để phản ánh đúng đặc thù của một dự án đồ án học phần có triển khai nguyên mẫu (prototype) tích hợp AI thực tế, dự toán được tách bạch theo **hai góc nhìn**:

1. **Chi phí quy đổi (Imputed / Effort Cost):** Quy đổi thời gian lao động của 5 thành viên theo đơn giá giờ công tham chiếu của nhân sự CNTT cấp độ thực tập sinh/Junior. Số liệu này dùng để hoạch định ngân sách tổng thể, cân bằng nguồn lực và theo dõi hiệu suất tiến độ – chi phí.
2. **Chi phí thực chi (Out-of-Pocket Cost):** Khoản tiền mặt thực tế nhóm cần chi trả cho hạ tầng triển khai thử nghiệm, tín dụng gọi API mô hình AI và in ấn tài liệu bảo vệ đồ án.

- **Đơn vị tiền tệ:** Đồng Việt Nam (**VNĐ**).
- **Tỷ giá quy đổi tham chiếu (dịch vụ quốc tế / AI API):** `1 USD = 25.500 VNĐ`.

---

## 2. Dự Toán Chi Phí Nhân Sự (Labor Cost)

### 2.1. Đơn giá giờ công tham chiếu theo vai trò

| STT | Vai trò trong dự án | Thành viên phụ trách | Đơn giá tham chiếu (VNĐ/giờ) | Ghi chú |
| :-: | :--- | :--- | :---: | :--- |
| 1 | Nhóm trưởng (PM) | Nguyễn Thị Thu Hoài | 70.000 | Quản lý tiến độ, phạm vi, điều phối chung |
| 2 | Phân tích nghiệp vụ (BA) | Nguyễn Hải Nam | 65.000 | Khảo sát giáo viên, đặc tả FR/NFR, luồng nghiệp vụ |
| 3 | Trưởng nhóm kỹ thuật (Tech Lead) | Dương Việt Anh | 75.000 | Kiến trúc hệ thống, thiết kế CSDL, tích hợp lõi |
| 4 | Đảm bảo chất lượng & Rủi ro (QA/Risk) | Nguyễn Cẩm Vân | 60.000 | Kiểm thử chức năng, kiểm soát chất lượng & rủi ro |
| 5 | Lập trình viên & Tài liệu (Dev/Docs) | Nguyễn Lê Anh Vũ | 65.000 | Phát triển Frontend/Backend, tích hợp AI API, tài liệu |

### 2.2. Bảng phân bổ giờ công và chi phí nhân sự theo giai đoạn WBS

> **Lưu ý đồng bộ:** Số giờ công dưới đây là mức ước lượng nền tảng trên 26 gói WBS; cần đối chiếu lại từng gói công việc với `02_bang_uoc_luong_pert_wbs.md` (Nguyễn Hải Nam) và `03_danh_gia_va_can_bang_nguon_luc.md` (Dương Việt Anh) trước khi chốt bản `v1.0`.

| Giai đoạn WBS | Phạm vi gói công việc | Sản phẩm bàn giao | PM (giờ) | BA (giờ) | Tech Lead (giờ) | QA/Risk (giờ) | Dev/Docs (giờ) | Tổng giờ | Chi phí quy đổi (VNĐ) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1.1. Khởi tạo & Quản lý dự án** | `1.1.1` – `1.1.7` (7 gói) | `D1`, `D3` | 24 | 10 | 10 | 10 | 8 | **62** | **4.200.000** |
| **1.2. Nghiên cứu & Phân tích yêu cầu** | `1.2.1` – `1.2.4` (4 gói) | `D2` | 8 | 24 | 8 | 8 | 8 | **56** | **3.720.000** |
| **1.3. Thiết kế hệ thống & Nghiệp vụ** | `1.3.1` – `1.3.4` (4 gói) | `D4` | 6 | 14 | 22 | 8 | 14 | **64** | **4.370.000** |
| **1.4. Phát triển & Kiểm thử Prototype** | `1.4.1` – `1.4.7` (7 gói) | `D5`, `D6` | 12 | 12 | 36 | 24 | 44 | **128** | **8.620.000** |
| **1.5. Đánh giá, Hoàn thiện & Bàn giao** | `1.5.1` – `1.5.4` (4 gói) | `D7` | 14 | 10 | 8 | 12 | 12 | **56** | **3.730.000** |
| **TỔNG CỘNG** | **26 gói công việc** | **`D1` – `D7`** | **64** | **70** | **84** | **62** | **86** | **366** | **24.640.000** |

### 2.3. Tổng hợp chi phí nhân sự theo từng thành viên

| Thành viên | Vai trò | Tổng giờ công | Đơn giá (VNĐ/giờ) | Chi phí quy đổi (VNĐ) | Chi phí thực chi (VNĐ) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Nguyễn Thị Thu Hoài | PM | 64 | 70.000 | 4.480.000 | 0 |
| Nguyễn Hải Nam | BA | 70 | 65.000 | 4.550.000 | 0 |
| Dương Việt Anh | Tech Lead | 84 | 75.000 | 6.300.000 | 0 |
| Nguyễn Cẩm Vân | QA/Risk | 62 | 60.000 | 3.720.000 | 0 |
| Nguyễn Lê Anh Vũ | Dev/Docs | 86 | 65.000 | 5.590.000 | 0 |
| **Tổng nhân sự** | **5 thành viên** | **366** | — | **24.640.000** | **0** |

---

## 3. Dự Toán Chi Phí Hạ Tầng, Công Cụ Và Dịch Vụ AI

### 3.1. Công cụ phát triển và môi trường làm việc cục bộ

Nhóm tận dụng thiết bị cá nhân sẵn có và bộ công cụ mã nguồn mở / miễn phí đã thống nhất trong `danhsachnhom.md`:

| Hạng mục | Công cụ / Nền tảng | Cấu hình / Gói sử dụng | Chi phí thực chi (VNĐ) |
| :--- | :--- | :--- | :---: |
| Máy trạm phát triển | Laptop cá nhân của 5 thành viên | Windows 10/11 64-bit | 0 |
| Quản lý mã nguồn & tiến độ | Git, GitHub (`ThuHoai10/nhom08-66httt1`) | GitHub Free (Repo, Issues, Projects, PR) | 0 |
| Môi trường lập trình & Runtime | VS Code, Node.js 24 LTS, Python 3.12+ | Mã nguồn mở / Free | 0 |
| Cơ sở dữ liệu cục bộ | PostgreSQL 16+ | Cài đặt local trên máy thành viên | 0 |
| Công cụ thiết kế & sơ đồ | Mermaid, Figma | Gói miễn phí (Free Tier) | 0 |
| **Cộng mục 3.1** | — | — | **0** |

### 3.2. Hạ tầng triển khai thử nghiệm (Staging / Demo – 2 tháng)

Dự toán cho giai đoạn kiểm thử tích hợp, khảo sát thử nghiệm giáo viên và bảo vệ đồ án (chu kỳ 02 tháng):

| Thành phần kiến trúc | Công nghệ dự kiến | Nền tảng triển khai | Phương án tối ưu (Free-tier) | Phương án dự phòng trả phí (2 tháng) | Chi phí dự toán (VNĐ) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Frontend** | React + TypeScript + Vite | Vercel / Netlify | 0 VNĐ (Hobby Free) | 0 VNĐ | 0 |
| **Backend API** | Python 3.12+ / FastAPI | Render / Railway | 0 VNĐ *(có độ trễ cold-start)* | `5 USD/tháng × 2 = 10 USD` | 255.000 |
| **Cơ sở dữ liệu** | PostgreSQL 16+ | Supabase / Neon | 0 VNĐ (Free 500 MB) | 0 VNĐ | 0 |
| **Tên miền & SSL** | Subdomain mặc định nền tảng | `.vercel.app` / `.onrender.com` | 0 VNĐ (kèm SSL miễn phí) | 0 VNĐ | 0 |
| **Cộng mục 3.2** | — | — | **0 VNĐ** | **10 USD** | **255.000** |

### 3.3. Dự toán chi phí tích hợp AI API (3 luồng nghiệp vụ chính)

Chi phí AI API được tính dựa trên đặc tả 3 luồng nghiệp vụ trong `03_luong_giao_vien_ba_luong.md` và định dạng dữ liệu đầu vào/đầu ra trong `02_dau_vao_dau_ra_va_ranh_gioi_du_lieu.md`:

| Luồng nghiệp vụ AI | Đặc điểm dữ liệu & Prompt | Token đầu vào TB / lượt | Token đầu ra TB / lượt | Số lượt dự kiến (Dev + QA + Demo) | Tổng Input Tokens | Tổng Output Tokens |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Luồng 1:** Soạn Kế hoạch bài dạy (Giáo án 5512) | Khung chuẩn 4 hoạt động, mục tiêu năng lực/phẩm chất | 1.500 | 3.000 | 180 | 270.000 | 540.000 |
| **Luồng 2:** Xây dựng Bài giảng / Slide & Học liệu | Dàn ý slide, nội dung trình chiếu, câu hỏi tương tác | 1.200 | 2.200 | 120 | 144.000 | 264.000 |
| **Luồng 3:** Hỗ trợ Hoạt động chuyên môn | Ma trận đề, rubric đánh giá, biên bản/kế hoạch chuyên môn | 1.200 | 2.000 | 100 | 120.000 | 200.000 |
| **Tổng khối lượng ước tính** | — | — | — | **400 lượt** | **534.000** | **1.004.000** |

- **Ước tính chi phí gọi API:** Với nhóm mô hình cân bằng hiệu năng/chi phí (mức tham chiếu `~0,15 USD / 1M input tokens` và `~0,60 USD / 1M output tokens`), chi phí tiêu thụ thuần túy cho 400 lượt thử nghiệm là khoảng `0,68 USD`.
- **Ngân sách nạp tín dụng API (API Credit):** Dự toán nạp gói tối thiểu **`10 USD` (`255.000 VNĐ`)** cho toàn nhóm dùng chung qua biến môi trường cục bộ, đảm bảo đủ dư địa tinh chỉnh prompt (prompt tuning), kiểm thử các nhánh lỗi `E1`–`E6` và chạy demo trực tiếp trước hội đồng.

### 3.4. Chi phí khảo sát và in ấn tài liệu bàn giao

| Hạng mục | Hình thức thực hiện | Chi phí thực chi (VNĐ) |
| :--- | :--- | :---: |
| Khảo sát nhu cầu & đánh giá thử nghiệm giáo viên (`1.2.2`, `1.5.1`) | Google Forms trực tuyến & phỏng vấn nhanh | 0 |
| In ấn báo cáo tổng kết đồ án (`baocao_doan.pdf`) & tài liệu bảo vệ | In màu/đen trắng đóng quyển (02 bản) | 100.000 |
| **Cộng mục 3.4** | — | **100.000** |

---

## 4. Tổng Hợp Đường Cơ Sở Chi Phí (Cost Baseline) Và Quỹ Dự Phòng

| STT | Khoản mục ngân sách | Chi phí quy đổi (VNĐ) | Chi phí thực chi (VNĐ) | Tỷ trọng trên tổng quy đổi |
| :-: | :--- | :---: | :---: | :---: |
| 1 | Chi phí nhân sự thực hiện dự án (366 giờ công) | 24.640.000 | 0 | 88,71% |
| 2 | Chi phí hạ tầng triển khai thử nghiệm (Backend hosting 2 tháng) | 255.000 | 255.000 | 0,92% |
| 3 | Chi phí dịch vụ AI API (API Credit cho Dev, QA & Demo) | 255.000 | 255.000 | 0,92% |
| 4 | Chi phí in ấn báo cáo & tài liệu bàn giao | 100.000 | 100.000 | 0,36% |
| — | **Tổng chi phí cơ sở trước dự phòng (Base Cost)** | **25.250.000** | **610.000** | **90,91%** |
| 5 | **Quỹ dự phòng rủi ro (Contingency Reserve — 10%)** | **2.525.000** | **60.000** | **9,09%** |
| — | **TỔNG NGÂN SÁCH DỰ ÁN (COST BASELINE)** | **27.775.000** | **670.000** | **100,00%** |

- **Mức đóng góp thực tế dự kiến:** Trung bình **`134.000 VNĐ/thành viên`** (tính trên kịch bản chi tối đa `670.000 VNĐ`). Nếu nhóm khai thác hoàn toàn gói miễn phí (Free Tier) của Render/Railway và Google AI Studio / OpenAI tier miễn phí, mức thực chi có thể giảm xuống còn khoảng **`100.000 – 355.000 VNĐ`** cho cả nhóm.

---

## 5. Phân Bổ Ngân Sách Theo Giai Đoạn Và Sản Phẩm Bàn Giao (`D1` – `D7`)

| Giai đoạn | Sản phẩm bàn giao chính | Nhân sự quy đổi (VNĐ) | Hạ tầng & Vận hành (VNĐ) | Dự phòng 10% (VNĐ) | Tổng ngân sách giai đoạn (VNĐ) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **1.1. Khởi tạo & Quản lý** | `D1` (Phạm vi), `D3` (Kế hoạch & Rủi ro) | 4.200.000 | 0 | 420.000 | **4.620.000** |
| **1.2. Nghiên cứu & Yêu cầu** | `D2` (Nghiên cứu, Khảo sát, SRS, Data) | 3.720.000 | 0 | 372.000 | **4.092.000** |
| **1.3. Thiết kế hệ thống** | `D4` (Luồng nghiệp vụ, Wireframe, Kiến trúc) | 4.370.000 | 0 | 437.000 | **4.807.000** |
| **1.4. Phát triển & Kiểm thử** | `D5` (Mã nguồn Prototype), `D6` (Báo cáo QA) | 8.620.000 | 382.500 | 900.250 | **9.902.750** |
| **1.5. Hoàn thiện & Bàn giao** | `D7` (Báo cáo tổng kết & Slide bảo vệ) | 3.730.000 | 227.500 | 395.750 | **4.353.250** |
| **TỔNG CỘNG** | **`D1` – `D7`** | **24.640.000** | **610.000** | **2.525.000** | **27.775.000** |

---

## 6. Biện Pháp Kiểm Soát, Tối Ưu Chi Phí Và Xử Lý Vượt Ngưỡng

### 6.1. Biện pháp kỹ thuật tối ưu chi phí hạ tầng & AI API

- **Sử dụng dữ liệu giả lập (Mock AI Response) khi phát triển giao diện:** Trong giai đoạn dựng UI Frontend (`React + TypeScript`) và kiểm thử luồng cơ bản, sử dụng JSON mẫu cục bộ; chỉ gọi API thật ở bước kiểm thử tích hợp và đánh giá chất lượng nội dung.
- **Tối ưu độ dài Prompt & `max_tokens`:** Chuẩn hóa System Prompt ngắn gọn theo đúng cấu trúc Công văn 5512; thiết lập giới hạn `max_tokens` cho từng luồng để tránh sinh văn bản dư thừa gây tốn chi phí đầu ra.
- **Lưu bộ nhớ đệm (Cache) kết quả mẫu:** Lưu các bài soạn mẫu đã sinh vào PostgreSQL để phục vụ trình diễn lặp lại nhiều lần mà không phát sinh lượt gọi API mới.
- **Bảo mật khóa API & Giới hạn hạn mức:** Lưu khóa truy cập trong tệp `.env` cục bộ (tuyệt đối không đưa lên GitHub `ThuHoai10/nhom08-66httt1`); cài đặt ngưỡng cảnh báo chi tiêu (**Hard Limit = 10 USD**) trên bảng điều khiển của nhà cung cấp AI.

### 6.2. Quy trình kiểm soát thay đổi ngân sách

Mọi phát sinh làm thay đổi chi phí hoặc hạ tầng công nghệ đều tuân thủ quy trình kiểm soát thay đổi tại `05_kiem_soat_thay_doi_pham_vi.md` (Task 01):

- **Biến động `< 10%` quỹ dự phòng (`≤ 6.000 VNĐ` thực chi hoặc điều chỉnh nội bộ dưới 4 giờ công):** Tech Lead và Dev/Docs chủ động tối ưu kỹ thuật và báo cáo lại PM trong buổi họp tuần.
- **Biến động `≥ 10%` quỹ dự phòng hoặc thay đổi nhà cung cấp dịch vụ AI / CSDL:** Dev/Docs hoặc Tech Lead lập phiếu yêu cầu thay đổi (**Change Request – CR**), phân tích tác động ngân sách và trình Hội đồng kiểm soát thay đổi (**CCB**) phê duyệt trước khi thực hiện.