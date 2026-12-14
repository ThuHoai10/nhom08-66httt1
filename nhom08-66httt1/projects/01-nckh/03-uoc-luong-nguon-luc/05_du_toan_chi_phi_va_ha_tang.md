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
