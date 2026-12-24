# 05. Dự Toán Chi Phí Và Hạ Tầng Dự Án

- **Nhóm thực hiện:** `nhom08-66httt1`
- **Học phần:** Quản lý dự án công nghệ thông tin (QLDACNTT)
- **Đề tài:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn
- **Người phụ trách:** Nguyễn Lê Anh Vũ (`Zenom3224` – Thành viên Dev/Docs)
- **Căn cứ:** `02_tuyen_bo_pham_vi.md` (Mục 5, Mục 6), `03_wbs_phan_ra_cong_viec.md`, `01_dac_ta_yeu_cau.md` (`NFR-SEC-02`, `NFR-AI-05`), `02_bang_uoc_luong_pert_wbs.md` (baseline PERT 328,5 giờ, được nhóm trưởng duyệt ngày 17/12/2026)

> **Trạng thái tài liệu:** Baseline dự toán và phương án nguồn lực được nhóm trưởng duyệt ngày 17/12/2026. Ưu tiên local/Free Tier, dự phòng VPS/API trong mức ngân sách dự trù tại Mục 5. Nhà cung cấp/model, quota và giá thực tế được kiểm tra tại thời điểm Tech Lead lựa chọn và trước khi phát sinh chi phí; các con số dự trù không phải báo giá hoặc khoản đã chi.

---

## 1. Nguyên tắc và ràng buộc lập dự toán

Theo tuyên bố phạm vi (`02_tuyen_bo_pham_vi.md`, Mục 6), dự án tuân thủ các ràng buộc sau:

1. **Ràng buộc ngân sách học phần:** Dự án không có nguồn tài trợ chính thức; ưu tiên tuyệt đối phần mềm mã nguồn mở, công cụ miễn phí và gói miễn phí (Free Tier) của dịch vụ AI. Mọi chi phí phát sinh bằng tiền mặt (nếu cần) phải được 5 thành viên thống nhất trước khi chi.
2. **Phạm vi bàn giao (`D5`):** Nhóm cam kết bàn giao **prototype chạy được trên môi trường cục bộ (local) hoặc môi trường demo** phục vụ trình bày và đánh giá học phần; không cam kết hạ tầng chịu tải lớn hay vận hành thương mại tại trường học.
3. **An toàn và kiểm soát chi phí API (`NFR-SEC-02`, `NFR-AI-05`):** Khóa API chỉ lưu ở tệp `.env` phía backend (không đưa lên Git); hệ thống giới hạn độ dài ngữ cảnh đầu vào tối đa `3.000 ký tự`, giới hạn số token đầu ra và tần suất gọi AI theo từng tài khoản demo để tránh vượt hạn mức.

---

## 2. Dự toán nguồn lực nhân sự (Effort & Chi phí quy đổi)

Tổng effort PERT của 26 gói WBS là **328,5 giờ công** (`person-hours`); một số dòng vẫn cần R rà soát. Với quy ước 12 tuần, nhu cầu bình quân phép chia đều là khoảng **5,5 giờ công/người/tuần**. Capacity kế hoạch theo giả định là **423,63 giờ** toàn nhóm, với Focus Factor 0,75; cao hơn Demand 95,13 giờ. Trước leveling, tải cá nhân lệch 56,25–99,94%; phân công hỗ trợ 42,4 giờ đã thống nhất đưa tải kế hoạch toàn kỳ về 77,50–77,60% theo bảng `03`. Capacity theo lịch thực tế/Milestone còn cần đối chiếu.

| STT | Thành viên | Vai trò | Số gói WBS (R) | Tổng giờ PERT $E$ (giờ) | Tỷ trọng (%) | Chi phí tiền mặt (VNĐ) | Chi phí cơ hội tham chiếu* (VNĐ) |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| 1 | Nguyễn Thị Thu Hoài | Nhóm trưởng (PM) | 2 | 41,3 | 12,6% | 0 | 2.065.000 |
| 2 | Nguyễn Hải Nam | Business Analyst (BA) | 6 | 57,2 | 17,4% | 0 | 2.860.000 |
| 3 | Dương Việt Anh | Tech Lead | 7 | 87,5 | 26,6% | 0 | 4.375.000 |
| 4 | Nguyễn Cẩm Vân | QA / Risk | 4 | 40,5 | 12,3% | 0 | 2.025.000 |
| 5 | Nguyễn Lê Anh Vũ | Dev / Docs | 7 | 102,0 | 31,1% | 0 | 5.100.000 |
| **Tổng** | **5 thành viên** | | **26** | **328,5** | **100%** | **0** | **16.425.000** |

*Ghi chú:* Mức đơn giá giả định `50.000 VNĐ/giờ` chỉ dùng để lượng hóa quy mô công sức, **không phải khoản chi thực tế**. Capacity theo người là Hoài 72h, Nam 90h, Việt Anh 87,57h, Vân 72h và Anh Vũ 102,06h theo kịch bản 12 tuần; Demand theo người R vẫn là 328,5 giờ toàn nhóm. Đây là phân bổ trước leveling, giờ khả dụng chưa được cả nhóm xác nhận. Task04 hiện dùng thời lượng dự án 3 tháng; khi ngày bắt đầu/kết thúc mới được chốt, Capacity cần tính lại theo đúng lịch thay vì tự dùng 12 tuần.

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

Nhóm trưởng duyệt 2 phương án hạ tầng để Tech Lead lựa chọn cấu hình cụ thể tại `1.3.4`:

| Phương án | Kiến trúc triển khai | Ưu điểm | Hạn chế / Rủi ro | Chi phí dự kiến |
| :--- | :--- | :--- | :--- | :-: |
| **Phương án A (Ưu tiên – Baseline):** Localhost hoặc PaaS Free Tier | Chạy trực tiếp trên máy tính khi demo (theo cam kết `D5`), hoặc deploy miễn phí: **Vercel** (Frontend) + **Render / Railway Free** (Backend FastAPI) + **Neon / Supabase Free** (PostgreSQL) | Chi phí `0 VNĐ`, đúng ràng buộc ngân sách, đủ cho 1–3 tài khoản demo | Render Free tự ngủ sau 15 phút không truy cập (cold start 30–50 giây); Neon/Supabase giới hạn ~500 MB lưu trữ | **0 VNĐ** |
| **Phương án B (Dự phòng):** Thuê VPS tối thiểu 1 tháng cuối kỳ | 1 VPS cấu hình cơ bản (1–2 vCPU, 1–2 GB RAM, 20 GB SSD) chạy Docker Compose (Frontend + FastAPI + PostgreSQL) trong 30 ngày nghiệm thu | Không bị cold start khi trình bày trực tiếp trước giảng viên, chủ động cấu hình | Phát sinh chi phí thuê máy chủ 1 tháng (~100.000 – 150.000 VNĐ) | **100.000 – 150.000 VNĐ** |

> Nhóm trưởng đã duyệt phương án local/Free Tier làm baseline và VPS làm phương án dự phòng. Các mức phí là **dự trù kế hoạch được duyệt**, không phải báo giá hoặc giá đã kiểm tra tại thời điểm mua. Tech Lead vẫn cần xác minh nhà cung cấp, cấu hình, hạn mức và giá hiện hành trước khi triển khai; chỉ phát sinh chi phí trong mức dự phòng đã duyệt.

---

## 4. Dự toán chi phí dịch vụ AI (LLM API)

### 4.1. Ước tính lưu lượng sử dụng trong suốt dự án

Mỗi lượt gọi AI cho 3 luồng (Kế hoạch bài dạy, Bài giảng, Hoạt động chuyên môn) có kích thước trung bình ước tính:
* **Đầu vào (System Prompt + Ngữ cảnh tối đa 3.000 ký tự):** ~`900 – 1.200 tokens`.
* **Đầu ra (Bản nháp có cấu trúc Markdown):** ~`1.200 – 1.800 tokens`.
* **Tổng trung bình mỗi lượt gọi:** ~`2.500 tokens/lượt`.

| Giai đoạn sử dụng | Số lượt gọi ước tính | Tổng token ước tính | Ghi chú |
| :--- | :-: | :-: | :--- |
| Phát triển và tinh chỉnh Prompt (`1.4.3`–`1.4.7`) | 80 – 120 lượt | ~200.000 – 300.000 tokens | 2.500 tokens/lượt; thử nghiệm 3 luồng và xử lý lỗi/timeout |
| Kiểm thử chức năng & đánh giá chất lượng (`1.5.1`–`1.5.3`) | 40 – 60 lượt | ~100.000 – 150.000 tokens | 2.500 tokens/lượt; tối thiểu 10 test case + kiểm thử hồi quy |
| Demo và dự phòng buổi báo cáo (`1.5.4`) | 20 – 30 lượt | ~50.000 – 75.000 tokens | 2.500 tokens/lượt; trình bày trực tiếp 3 luồng chính |
| **Tổng cộng toàn dự án** | **140 – 210 lượt** | **~350.000 – 525.000 tokens** | Kịch bản ngân sách làm tròn khoảng 500.000 tokens |

### 4.2. Phương án nhà cung cấp AI trong baseline (lựa chọn kỹ thuật tại gói `1.3.4`)

| Nhà cung cấp / Mô hình đề xuất | Gói cước & Hạn mức | Chi phí ước tính cho ~500.000 tokens | Lưu ý kỹ thuật & Ranh giới dữ liệu (`02_dau_vao_dau_ra...`) |
| :--- | :--- | :-: | :--- |
| **Phương án AI-1 (ưu tiên trong baseline):** Google Gemini API (mô hình Flash phù hợp tại thời điểm triển khai) | Free Tier, giới hạn RPM/RPD và điều khoản cần kiểm tra trước khi sử dụng | **Dự kiến 0 VNĐ** | Nhóm trưởng duyệt Free Tier làm phương án kế hoạch ưu tiên; Tech Lead xác nhận giá/quota/model/chính sách dữ liệu hiện hành trước khi cấu hình. Không gửi dữ liệu cá nhân học sinh. |
| **Phương án AI-2 (dự phòng trong baseline):** OpenAI API hoặc nhà cung cấp trả theo token | Tính theo giá input/output và mức nạp tối thiểu tại thời điểm sử dụng | **Dự trù trong khoản 130.000 VNĐ** | Nhóm trưởng duyệt khoản dự phòng; Tech Lead cập nhật đơn giá thực tế khi chọn nhà cung cấp. Chỉ sử dụng nếu phương án miễn phí không đáp ứng và chi phí nằm trong ngân sách đã duyệt. |

---

## 5. Tổng hợp ngân sách và quỹ dự phòng

| Khoản mục | Kịch bản 1: Baseline (100% Free Tier / Local Demo) | Kịch bản 2: Dự phòng (dự trù sơ bộ, chưa xác minh giá) | Điều kiện kích hoạt |
| :--- | :-: | :-: | :--- |
| 1. Chi phí nhân lực thực hiện (328,5 giờ) | 0 VNĐ | 0 VNĐ | Sinh viên tự thực hiện trong học phần |
| 2. Công cụ phát triển, GitHub, CSDL cục bộ | 0 VNĐ | 0 VNĐ | Sử dụng gói miễn phí và mã nguồn mở |
| 3. Hạ tầng chạy Demo (`D5`, `D7`) | 0 VNĐ | ~120.000 VNĐ | Mức giữa của khoảng 100.000–150.000 VNĐ; chỉ thuê VPS nếu phương án miễn phí không đáp ứng và nhóm duyệt |
| 4. Dịch vụ AI API (~500.000 tokens) | 0 VNĐ nếu Free Tier đáp ứng | ~130.000 VNĐ dự trù | Khoản dự phòng đã được nhóm trưởng duyệt; xác minh giá/quota thực tế trước khi dùng và không vượt ngân sách dự phòng |
| 5. Quỹ dự phòng phát sinh (~10%) | 0 VNĐ | ~25.000 VNĐ | Tạm tính 10% của khoản dự phòng VPS/API 250.000 VNĐ |
| **Tổng cộng ngân sách dự trù** | **0 VNĐ** | **~275.000 VNĐ** *(~55.000 VNĐ/người)* | **Mức dự phòng kế hoạch đã được nhóm trưởng duyệt; đây không phải khoản đã chi. Đối chiếu giá thực tế trước khi mua/thuê.** |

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

- [x] Dùng baseline PERT `328,5 giờ` cho 26 gói WBS; nhóm trưởng duyệt tổng và phương án dự phòng ngày 17/12/2026.
- [x] Phản ánh đúng ràng buộc ngân sách `0 VNĐ` (ưu tiên Free Tier) và phạm vi prototype trong `02_tuyen_bo_pham_vi.md`.
- [x] Ghi nhận phương án local/Free Tier, API ưu tiên và phương án dự phòng VPS/API theo baseline nhóm trưởng duyệt; Tech Lead kiểm tra chi tiết triển khai tại gói `1.3.4`.
- [x] Bám sát yêu cầu bảo mật khóa API (`NFR-SEC-02`), ranh giới dữ liệu không PII học sinh (`NFR-SEC-01`) và giới hạn token/tần suất (`NFR-AI-05`).
- [ ] Tech Lead (`Dương Việt Anh`) rà soát phương án hạ tầng và nhà cung cấp AI.
- [x] Nhóm trưởng (`Nguyễn Thị Thu Hoài`) duyệt baseline dự toán và đồng bộ với PERT ngày 17/12/2026.

| Phiên bản | Ngày | Nội dung cập nhật | Người thực hiện | Người rà soát |
| :-: | :-: | :--- | :--- | :--- |
| `v0.1` | 14/12/2026 | Lập dự toán chi phí nhân lực quy đổi, hạ tầng demo, lưu lượng token AI và cơ chế kiểm soát ngân sách | Nguyễn Lê Anh Vũ | Dương Việt Anh, Nguyễn Thị Thu Hoài |
| `v0.2` | 17/12/2026 | Ghi nhận PM duyệt baseline effort, phương án local/Free Tier, dự phòng VPS/API và ngân sách dự trù; phân biệt khoản kế hoạch với giá/chi phí thực tế | Nguyễn Thị Thu Hoài | Nguyễn Lê Anh Vũ |
