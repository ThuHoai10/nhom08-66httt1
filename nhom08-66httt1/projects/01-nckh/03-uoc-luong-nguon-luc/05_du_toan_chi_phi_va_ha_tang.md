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
