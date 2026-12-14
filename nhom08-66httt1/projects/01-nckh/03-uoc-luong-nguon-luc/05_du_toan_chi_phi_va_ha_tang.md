# 05. Dự Toán Chi Phí Và Hạ Tầng Dự Án

- **Nhóm thực hiện:** `nhom08-66httt1`
- **Học phần:** Quản lý dự án công nghệ thông tin (QLDACNTT)
- **Đề tài:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn
- **Người phụ trách:** Nguyễn Lê Anh Vũ (`Zenom3224` – Thành viên Dev/Docs)
- **Căn cứ:** `02_tuyen_bo_pham_vi.md` (Mục 5, Mục 6), `03_wbs_phan_ra_cong_viec.md`, `01_dac_ta_yeu_cau.md` (`NFR-SEC-02`, `NFR-AI-05`), `03_phan_cong_va_can_bang_tai.md` (tổng ước lượng PERT 320,3 giờ)

> **Trạng thái tài liệu:** Bản dự thảo `v0.1` (ngày 14/12/2026) phục vụ Task 03. Các lựa chọn công nghệ triển khai và nhà cung cấp API AI là **phương án đề xuất**, chờ Tech Lead (`Dương Việt Anh`) và cả nhóm chốt tại gói WBS `1.3.4` (Issue `#16`).

---

## 1. Nguyên tắc và ràng buộc lập dự toán

Theo tuyên bố phạm vi (`02_tuyen_bo_pham_vi.md`, Mục 6), dự án tuân thủ các ràng buộc sau:

1. **Ràng buộc ngân sách học phần:** Dự án không có nguồn tài trợ chính thức; ưu tiên tuyệt đối phần mềm mã nguồn mở, công cụ miễn phí và gói miễn phí (Free Tier) của dịch vụ AI. Mọi chi phí phát sinh bằng tiền mặt (nếu cần) phải được 5 thành viên thống nhất trước khi chi.
2. **Phạm vi bàn giao (`D5`):** Nhóm cam kết bàn giao **prototype chạy được trên môi trường cục bộ (local) hoặc môi trường demo** phục vụ trình bày và đánh giá học phần; không cam kết hạ tầng chịu tải lớn hay vận hành thương mại tại trường học.
3. **An toàn và kiểm soát chi phí API (`NFR-SEC-02`, `NFR-AI-05`):** Khóa API chỉ lưu ở tệp `.env` phía backend (không đưa lên Git); hệ thống giới hạn độ dài ngữ cảnh đầu vào tối đa `3.000 ký tự`, giới hạn số token đầu ra và tần suất gọi AI theo từng tài khoản demo để tránh vượt hạn mức.

---

## 2. Dự toán nguồn lực nhân sự (Effort & Chi phí quy đổi)

Tổng khối lượng ước lượng kỳ vọng theo phương pháp PERT cho 26 gói WBS là **320,3 giờ công** (`person-hours`), phân bổ trong khoảng 10 tuần học phần (trung bình ~6,4 giờ/tuần/thành viên, phù hợp giả định 6–8 giờ/tuần tại `02_tuyen_bo_pham_vi.md`):

| STT | Thành viên | Vai trò | Số gói WBS (R) | Tổng giờ PERT $E$ (giờ) | Tỷ trọng (%) | Chi phí tiền mặt (VNĐ) | Chi phí cơ hội tham chiếu* (VNĐ) |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| 1 | Nguyễn Thị Thu Hoài | Nhóm trưởng (PM) | 2 | 33,0 | 10,3% | 0 | 1.650.000 |
| 2 | Nguyễn Hải Nam | Business Analyst (BA) | 6 | 57,1 | 17,8% | 0 | 2.855.000 |
| 3 | Dương Việt Anh | Tech Lead | 7 | 87,6 | 27,3% | 0 | 4.380.000 |
| 4 | Nguyễn Cẩm Vân | QA / Risk | 4 | 40,5 | 12,6% | 0 | 2.025.000 |
| 5 | Nguyễn Lê Anh Vũ | Dev / Docs | 7 | 102,1 | 31,9% | 0 | 5.105.000 |
| **Tổng** | **5 thành viên** | | **26** | **320,3** | **100%** | **0** | **16.015.000** |

*\*Ghi chú:* Mức đơn giá giả định `50.000 VNĐ/giờ` (mức tham chiếu thực tập sinh/sinh viên CNTT) chỉ dùng để lượng hóa quy mô công sức thực hiện đồ án, **không phải khoản chi thực tế**. Tải công việc của Dev/Docs (`102,1 giờ`) và Tech Lead (`87,6 giờ`) đang cao hơn mức trung bình `64,1 giờ/người`, nhóm sẽ rà soát cân bằng tải trước khi bước vào giai đoạn `1.4`.

---

## 2. Dự toán nguồn lực nhân sự (Effort & Chi phí quy đổi)

Tổng khối lượng ước lượng kỳ vọng theo phương pháp PERT cho 26 gói WBS là **320,3 giờ công** (`person-hours`), phân bổ trong khoảng 10 tuần học phần (trung bình ~6,4 giờ/tuần/thành viên, phù hợp giả định 6–8 giờ/tuần tại `02_tuyen_bo_pham_vi.md`):

| STT | Thành viên | Vai trò | Số gói WBS (R) | Tổng giờ PERT $E$ (giờ) | Tỷ trọng (%) | Chi phí tiền mặt (VNĐ) | Chi phí cơ hội tham chiếu* (VNĐ) |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| 1 | Nguyễn Thị Thu Hoài | Nhóm trưởng (PM) | 2 | 33,0 | 10,3% | 0 | 1.650.000 |
| 2 | Nguyễn Hải Nam | Business Analyst (BA) | 6 | 57,1 | 17,8% | 0 | 2.855.000 |
| 3 | Dương Việt Anh | Tech Lead | 7 | 87,6 | 27,3% | 0 | 4.380.000 |
| 4 | Nguyễn Cẩm Vân | QA / Risk | 4 | 40,5 | 12,6% | 0 | 2.025.000 |
| 5 | Nguyễn Lê Anh Vũ | Dev / Docs | 7 | 102,1 | 31,9% | 0 | 5.105.000 |
| **Tổng** | **5 thành viên** | | **26** | **320,3** | **100%** | **0** | **16.015.000** |

*\*Ghi chú:* Mức đơn giá giả định `50.000 VNĐ/giờ` (mức tham chiếu thực tập sinh/sinh viên CNTT) chỉ dùng để lượng hóa quy mô công sức thực hiện đồ án, **không phải khoản chi thực tế**. Tải công việc của Dev/Docs (`102,1 giờ`) và Tech Lead (`87,6 giờ`) đang cao hơn mức trung bình `64,1 giờ/người`, nhóm sẽ rà soát cân bằng tải trước khi bước vào giai đoạn `1.4`.

---

## 3. Dự toán hạ tầng phát triển và triển khai Demo

### 3.1. Công cụ phát triển và quản lý dự án

| Hạng mục | Công cụ / Nền tảng dự kiến | Mục đích sử dụng | Gói sử dụng | Chi phí (VNĐ) |
| :--- | :--- | :--- | :--- | :-: |
| Máy trạm phát triển | 5 laptop cá nhân của thành viên (Windows 10/11) | Lập trình, chạy thử cục bộ, soạn tài liệu | Tài sản sẵn có | 0 |
| Quản lý mã nguồn & dự án | Git, GitHub (`ThuHoai10/nhom08-66httt1`), GitHub Projects v2 | Lưu trữ tài liệu/code, Issues, Board/Table/Roadmap | GitHub Free | 0 |
| Môi trường lập trình | VS Code, Node.js 24 LTS, Python 3.12+, PostgreSQL 16+ | Phát triển Frontend, Backend và CSDL cục bộ | Mã nguồn mở | 0 |
| Thiết kế wireframe & sơ đồ | Mermaid (Markdown), Draw.io / Figma Free | Vẽ luồng nghiệp vụ (`1.3.1`), wireframe (`1.3.2`), kiến trúc (`1.3.3`) | Free Tier | 0 |
| Khảo sát nhu cầu giáo viên | Google Forms (`05_khao_sat_giao_vien.md`) | Thu thập ý kiến ẩn danh tối thiểu 3 giáo viên (`1.2.2`) | Miễn phí | 0 |
| **Cộng mục 3.1** | | | | **0** |

### 3.2. Phương án hạ tầng chạy Prototype khi nghiệm thu (`D5`, `D7`)

Nhóm đề xuất 2 phương án hạ tầng chạy demo để Tech Lead và cả nhóm lựa chọn tại `1.3.4`:

| Phương án | Kiến trúc triển khai | Ưu điểm | Hạn chế / Rủi ro | Chi phí dự kiến |
| :--- | :--- | :--- | :--- | :-: |
| **Phương án A (Ưu tiên – Baseline):** Localhost hoặc PaaS Free Tier | Chạy trực tiếp trên máy tính khi demo (theo cam kết `D5`), hoặc deploy miễn phí: **Vercel** (Frontend) + **Render / Railway Free** (Backend FastAPI) + **Neon / Supabase Free** (PostgreSQL) | Chi phí `0 VNĐ`, đúng ràng buộc ngân sách, đủ cho 1–3 tài khoản demo | Render Free tự ngủ sau 15 phút không truy cập (cold start 30–50 giây); Neon/Supabase giới hạn ~500 MB lưu trữ | **0 VNĐ** |
| **Phương án B (Dự phòng):** Thuê VPS tối thiểu 1 tháng cuối kỳ | 1 VPS cấu hình cơ bản (1–2 vCPU, 1–2 GB RAM, 20 GB SSD) chạy Docker Compose (Frontend + FastAPI + PostgreSQL) trong 30 ngày nghiệm thu | Không bị cold start khi trình bày trực tiếp trước giảng viên, chủ động cấu hình | Phát sinh chi phí thuê máy chủ 1 tháng (~100.000 – 150.000 VNĐ) | **100.000 – 150.000 VNĐ** |

---

## 4. Dự toán chi phí dịch vụ AI (LLM API)

### 4.1. Ước tính lưu lượng sử dụng trong suốt dự án

Mỗi lượt gọi AI cho 3 luồng (Kế hoạch bài dạy, Bài giảng, Hoạt động chuyên môn) có kích thước trung bình ước tính:
* **Đầu vào (System Prompt + Ngữ cảnh tối đa 3.000 ký tự):** ~`900 – 1.200 tokens`.
* **Đầu ra (Bản nháp có cấu trúc Markdown):** ~`1.200 – 1.800 tokens`.
* **Tổng trung bình mỗi lượt gọi:** ~`2.500 tokens/lượt`.

| Giai đoạn sử dụng | Số lượt gọi ước tính | Tổng token ước tính | Ghi chú |
| :--- | :-: | :-: | :--- |
| Phát triển và tinh chỉnh Prompt (`1.4.3`–`1.4.7`) | 80 – 120 lượt | ~250.000 tokens | Thử nghiệm 3 luồng và xử lý lỗi/timeout |
| Kiểm thử chức năng & đánh giá chất lượng (`1.5.1`–`1.5.3`) | 40 – 60 lượt | ~125.000 tokens | Tối thiểu 10 test case + kiểm thử hồi quy |
| Demo và dự phòng buổi báo cáo (`1.5.4`) | 20 – 30 lượt | ~65.000 tokens | Trình bày trực tiếp 3 luồng chính |
| **Tổng cộng toàn dự án** | **140 – 210 lượt** | **~440.000 – 500.000 tokens** | Rất thấp so với hạn mức thử nghiệm phổ biến |

### 4.2. So sánh phương án nhà cung cấp AI (đề xuất cho gói `1.3.4`)

| Nhà cung cấp / Mô hình đề xuất | Gói cước & Hạn mức | Chi phí ước tính cho ~500.000 tokens | Lưu ý kỹ thuật & Ranh giới dữ liệu (`02_dau_vao_dau_ra...`) |
| :--- | :--- | :-: | :--- |
| **Phương án AI-1 (Ưu tiên):** Google Gemini API (`gemini-2.5-flash` / `gemini-2.0-flash`) | Có gói miễn phí (Free Tier) trên Google AI Studio với giới hạn số lượt/phút (RPM) và lượt/ngày (RPD) | **0 VNĐ** | Hỗ trợ tiếng Việt tốt, tốc độ phản hồi nhanh (< 60s theo `NFR-PERF-01`). **Bắt buộc** tuân thủ `NFR-SEC-01` (không gửi dữ liệu cá nhân học sinh vì gói miễn phí có thể dùng dữ liệu để cải thiện dịch vụ theo điều khoản nhà cung cấp). |
| **Phương án AI-2 (Dự phòng):** OpenAI API (`gpt-4o-mini`) hoặc nhà cung cấp trả theo token | Trả trước tối thiểu (`$5` nạp ban đầu; đơn giá thực tế ~$0,15/1M input tokens và ~$0,60/1M output tokens) | **~0,25 USD (~6.500 VNĐ)** tiêu thụ thực tế *(cần nạp tối thiểu ~$5 ≈ 130.000 VNĐ)* | Ổn định cao, API không dùng dữ liệu để huấn luyện mặc định; chỉ dùng nếu Phương án AI-1 bị giới hạn quota vào sát ngày demo. |

---

## 5. Tổng hợp ngân sách và quỹ dự phòng

| Khoản mục | Kịch bản 1: Baseline (100% Free Tier / Local Demo) | Kịch bản 2: Dự phòng (Có dùng gói trả phí / VPS demo) | Điều kiện kích hoạt |
| :--- | :-: | :-: | :--- |
| 1. Chi phí nhân lực thực hiện (320,3 giờ) | 0 VNĐ | 0 VNĐ | Sinh viên tự thực hiện trong học phần |
| 2. Công cụ phát triển, GitHub, CSDL cục bộ | 0 VNĐ | 0 VNĐ | Sử dụng gói miễn phí và mã nguồn mở |
| 3. Hạ tầng chạy Demo (`D5`, `D7`) | 0 VNĐ | 120.000 VNĐ | Chỉ thuê VPS 1 tháng nếu mạng/PaaS Free không ổn định |
| 4. Dịch vụ AI API (~500.000 tokens) | 0 VNĐ | 130.000 VNĐ | Chỉ nạp credit API trả phí nếu hết quota miễn phí |
| 5. Quỹ dự phòng phát sinh (~10%) | 0 VNĐ | 25.000 VNĐ | Xử lý chênh lệch tỷ giá hoặc tài nguyên bổ sung |
| **Tổng cộng ngân sách** | **0 VNĐ** | **275.000 VNĐ** *(~55.000 VNĐ/người)* | **Kịch bản 2 chỉ chi khi cả 5 thành viên thống nhất** |

---

## 6. Kiểm soát rủi ro chi phí và hạ tầng

Liên kết trực tiếp với rủi ro **`R-04`** trong `03_phan_cong_va_can_bang_tai.md`:

| Mã rủi ro | Tình huống rủi ro | Biện pháp phòng ngừa và kiểm soát | Người theo dõi |
| :--- | :--- | :--- | :--- |
| **CF-01** | Gọi lặp API vô hạn khi lập trình hoặc kiểm thử làm hết hạn mức miễn phí trong ngày | Áp dụng giới hạn độ dài đầu vào (`≤ 3.000 ký tự`), giới hạn số lượt gọi/phút trên backend (`NFR-AI-05`), dùng dữ liệu mock khi test giao diện frontend | Dương Việt Anh (Tech Lead), Nguyễn Lê Anh Vũ |
| **CF-02** | Lộ khóa API trên GitHub dẫn đến bị bên thứ ba chiếm dụng quota/chi phí | Lưu khóa duy nhất trong `.env` (đã chặn bởi `.gitignore`), cung cấp `.env.example` giá trị rỗng, rà soát commit trước khi push (`NFR-SEC-02`) | Dương Việt Anh, Nguyễn Cẩm Vân (QA/Risk) |
| **CF-03** | Dịch vụ PaaS miễn phí bị ngủ đông (cold start) hoặc lỗi mạng đúng lúc nghiệm thu | Chuẩn bị sẵn bản chạy cục bộ (`localhost`) đã cài đủ môi trường và dữ liệu mẫu trên laptop trình chiếu làm phương án dự phòng tức thời | Nguyễn Lê Anh Vũ, Dương Việt Anh |

---

## 7. Checklist kiểm tra và xác nhận phiên bản

- [x] Khớp tổng số giờ công PERT `320,3 giờ` cho 26 gói WBS trong hồ sơ nhóm.
- [x] Phản ánh đúng ràng buộc ngân sách `0 VNĐ` (ưu tiên Free Tier) và phạm vi prototype trong `02_tuyen_bo_pham_vi.md`.
- [x] Đánh dấu rõ các lựa chọn công nghệ/API là **phương án đề xuất**, chưa chốt cứng trước gói `1.3.4`.
- [x] Bám sát yêu cầu bảo mật khóa API (`NFR-SEC-02`), ranh giới dữ liệu không PII học sinh (`NFR-SEC-01`) và giới hạn token/tần suất (`NFR-AI-05`).
- [ ] Tech Lead (`Dương Việt Anh`) rà soát phương án hạ tầng và nhà cung cấp AI.
- [ ] Nhóm trưởng (`Nguyễn Thị Thu Hoài`) rà soát đồng bộ với bảng PERT và báo cáo tổng hợp Task 03.

| Phiên bản | Ngày | Nội dung cập nhật | Người thực hiện | Người rà soát |
| :-: | :-: | :--- | :--- | :--- |
| `v0.1` | 14/12/2026 | Lập dự toán chi phí nhân lực quy đổi, hạ tầng demo, lưu lượng token AI và cơ chế kiểm soát ngân sách | Nguyễn Lê Anh Vũ | Dương Việt Anh, Nguyễn Thị Thu Hoài |
