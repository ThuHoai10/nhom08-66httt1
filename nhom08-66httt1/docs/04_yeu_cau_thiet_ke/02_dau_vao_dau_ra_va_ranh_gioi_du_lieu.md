# 02. Yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên

- **Gói WBS:** `1.2.4` – Chốt yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên (Issue #12)
- **Deliverable:** D2 – Hồ sơ nghiên cứu và yêu cầu
- **Trách nhiệm:** R/A: Nguyễn Hải Nam (BA); C: Dương Việt Anh (Tech Lead), Nguyễn Cẩm Vân (QA)
- **Căn cứ:** `02_tuyen_bo_pham_vi.md` (Mục 1, 3, 4, 6); đặc tả yêu cầu `01_dac_ta_yeu_cau.md`

> **Trạng thái:** Bản v0.1 để nhóm rà soát. Danh sách trường và cấu trúc đầu ra là yêu cầu nghiệp vụ. Tên kỹ thuật (cột "Khóa") chỉ là gợi ý để Tech Lead dùng khi thiết kế API/CSDL (`1.3.3`, `1.3.4`) và có thể đổi.

## 1. Đầu vào – trường ngữ cảnh cho từng luồng

Ký hiệu: **B** = bắt buộc, **T** = tùy chọn, **—** = không dùng trong luồng.

| Trường | Khóa (gợi ý) | Kiểu / miền giá trị | Luồng 1 – Kế hoạch bài dạy | Luồng 2 – Bài giảng | Luồng 3 – Hoạt động chuyên môn | Yêu cầu |
|---|---|---|:-:|:-:|:-:|---|
| Môn học | `subject` | Chọn từ danh sách môn của chương trình phổ thông, kèm lựa chọn "Khác" (≤ 50 ký tự) | B | B | B | FR-CTX-02 |
| Khối lớp | `grade` | Số nguyên 1–12 | B | B | T | FR-CTX-02, FR-CTX-04 |
| Chủ đề / tên bài | `topic` | Văn bản 3–200 ký tự | B | B | B | FR-CTX-02 |
| Mục tiêu bài học | `objectives` | Văn bản ≤ 1.000 ký tự (có thể nhiều dòng) | B | B | — | FR-CTX-02 |
| Mục đích hoạt động | `purpose` | Văn bản ≤ 1.000 ký tự | — | — | B | FR-CTX-02 |
| Thời lượng (phút) | `duration_min` | Số nguyên 1–300 | T (mặc định 45) | T | T | FR-CTX-03, FR-KHBD-03 |
| Đặc điểm chung của lớp | `class_notes` | Văn bản ≤ 500 ký tự, **không định danh** (ví dụ "lớp 40 HS, đa số học khá") | T | T | — | FR-CTX-03, NFR-SEC-01 |
| Hình thức hoạt động | `activity_type` | Chọn: sinh hoạt tổ chuyên môn / nghiên cứu bài học / hoạt động trải nghiệm / chuyên đề / khác | — | — | T | FR-HDCM-01 |
| Đối tượng tham gia | `participants` | Văn bản ≤ 200 ký tự (ví dụ "giáo viên tổ Toán", "học sinh khối 10") | — | — | T | FR-HDCM-02 |
| Mức chi tiết | `detail_level` | `outline` (dàn ý) / `full` (chi tiết), mặc định `outline` | — | T | — | FR-BG-02 |
| Số gợi ý | `num_ideas` | Số nguyên 1–5, mặc định 3 | — | — | T | FR-HDCM-03 |
| Yêu cầu thêm | `extra` | Văn bản ≤ 500 ký tự | T | T | T | FR-CTX-03 |

**Quy tắc kiểm tra chung** (FR-CTX-04, NFR-SEC-03):

- Kiểm tra ở cả frontend và backend. Cắt khoảng trắng thừa. Từ chối giá trị ngoài miền và báo lỗi theo từng trường.
- Tổng độ dài ngữ cảnh gửi AI không vượt 3.000 ký tự (NFR-AI-05).
- Các trường văn bản tự do có dòng nhắc "Không nhập họ tên hoặc thông tin cá nhân của học sinh" (FR-CTX-05).

## 2. Đầu ra – cấu trúc bản nháp cho từng luồng

Mọi bản nháp đều có **nhãn AI tham khảo** (NFR-AI-01) và được hiển thị trong vùng soạn thảo sửa được (FR-ED-01).

| Luồng | Cấu trúc đầu ra tối thiểu | Định dạng | Yêu cầu |
|---|---|---|---|
| **1 – Kế hoạch bài dạy** | 1. Thông tin chung (môn, khối, bài, thời lượng)<br>2. Mục tiêu (kiến thức, năng lực, phẩm chất)<br>3. Thiết bị dạy học và học liệu<br>4. Tiến trình dạy học: mỗi hoạt động gồm *tên hoạt động – mục tiêu – nội dung – cách tổ chức – sản phẩm dự kiến – thời gian ước tính*<br>5. Ghi chú/gợi ý điều chỉnh | Văn bản có tiêu đề và danh sách (Markdown) | FR-KHBD-02, FR-KHBD-03 |
| **2 – Bài giảng** | *Dàn ý:* mở đầu, các mục chính kèm 2–4 ý mỗi mục, củng cố/tóm tắt<br>*Chi tiết:* như dàn ý, mỗi mục thêm đoạn giải thích, ví dụ minh họa và câu hỏi gợi mở | Markdown | FR-BG-02, FR-BG-03 |
| **3 – Hoạt động chuyên môn** | Danh sách `num_ideas` gợi ý. Mỗi gợi ý gồm *tên hoạt động – mục đích – đối tượng tham gia – các bước tổ chức – chuẩn bị – sản phẩm/minh chứng dự kiến* | Markdown, mỗi gợi ý là một mục | FR-HDCM-02, FR-HDCM-03 |

**Khi AI trả về kết quả thiếu phần bắt buộc:** hệ thống vẫn hiển thị bản nháp, kèm cảnh báo "Bản nháp có thể thiếu: <tên phần>". Giáo viên có thể bổ sung tay hoặc bấm **Tạo lại** (FR-ED-05).

## 3. Thao tác với bản nháp

| Thao tác | Điều kiện | Kết quả | Dữ liệu bị ảnh hưởng | Yêu cầu |
|---|---|---|---|---|
| **Xem** | Vừa tạo xong, hoặc mở từ danh sách | Hiển thị nội dung, ngữ cảnh đã nhập, nhãn AI | Không đổi | FR-ED-01, FR-ED-03 |
| **Sửa** | Bản nháp đang mở | Nội dung trong vùng soạn thảo thay đổi. Đánh dấu "chưa lưu" | Chỉ ở trình duyệt, chưa ghi CSDL | FR-ED-01, FR-ED-06 |
| **Lưu** | Đã đăng nhập; nội dung không rỗng | Ghi bản nháp mới, hoặc cập nhật bản cũ; ghi thời điểm sửa | Bảng bản nháp của giáo viên đó | FR-ED-02, NFR-SEC-05 |
| **Tạo lại** | Có ngữ cảnh hợp lệ | Gọi AI lần nữa. Hỏi giáo viên muốn **thay thế** bản đang mở hay **giữ cả hai** | Chỉ ghi CSDL khi giáo viên bấm Lưu | FR-ED-05 |
| **Bỏ** (bản chưa lưu) | Bản nháp chưa từng lưu | Xóa khỏi màn hình, quay về form ngữ cảnh (giữ ngữ cảnh) | Không có | FR-ED-04 |
| **Xóa** (bản đã lưu) | Giáo viên xác nhận ở hộp thoại | Xóa vĩnh viễn khỏi CSDL | Bảng bản nháp | FR-ED-04, NFR-SEC-05 |
| **Sao chép / tải xuống** | Bản nháp đang mở | Sao chép vào bộ nhớ tạm, hoặc tải tệp `.md`/`.docx` | Không đổi | FR-ED-07 (Could) |

## 4. Ranh giới dữ liệu

### 4.1. Dữ liệu hệ thống xử lý và lưu

| Dữ liệu | Mục đích | Lưu ở đâu | Gửi tới dịch vụ AI? | Thời gian giữ |
|---|---|---|:-:|---|
| Tài khoản demo: tên đăng nhập, tên hiển thị, mật khẩu đã băm | Đăng nhập, tách dữ liệu từng giáo viên | CSDL | Không | Đến khi kết thúc học phần |
| Ngữ cảnh soạn bài (các trường ở Mục 1) | Tạo bản nháp, cho phép tạo lại | CSDL, gắn với bản nháp đã lưu | **Có** (chỉ các trường của luồng đang dùng) | Theo bản nháp |
| Nội dung bản nháp (bản AI tạo và bản đã sửa) | Xem, sửa, lưu | CSDL | Không (trừ khi giáo viên chủ động tạo lại) | Đến khi giáo viên xóa, hoặc khi kết thúc học phần |
| Loại luồng, thời điểm tạo/sửa | Liệt kê, lọc | CSDL | Không | Theo bản nháp |
| Log kỹ thuật (mã lỗi, thời gian phản hồi, mã yêu cầu) | Gỡ lỗi, đánh giá hiệu năng | Log backend | Không | Tối đa đến khi kết thúc học phần. **Không ghi khóa API, mật khẩu, toàn văn ngữ cảnh** |

### 4.2. Dữ liệu **không** thu thập, **không** xử lý

| Dữ liệu | Lý do | Biện pháp |
|---|---|---|
| Họ tên, mã số, ngày sinh, ảnh, điểm số, thông tin liên hệ hay hoàn cảnh của **học sinh** | Ngoài phạm vi (SC-4); ràng buộc dữ liệu (SC-6) | Không có trường nào cho dữ liệu này; nhắc nhở ở form (FR-CTX-05); đặc điểm lớp chỉ ở mức tổng quát |
| Thông tin cá nhân thật của giáo viên ngoài tài khoản demo (CCCD, số điện thoại, trường công tác) | Không cần cho chức năng | Tài khoản demo do nhóm cấp, dùng tên hiển thị tùy chọn |
| Tài liệu, giáo án gốc do giáo viên tải lên | Không có chức năng tải tệp trong phạm vi | Không xây dựng chức năng upload |
| Dữ liệu từ hệ thống trường học, sổ điểm, LMS | Ngoài phạm vi (SC-4) | Không tích hợp |
| Dữ liệu để huấn luyện hay tinh chỉnh mô hình AI | Ngoài phạm vi (SC-4) | Không lưu riêng để train. Kiểm tra điều khoản nhà cung cấp AI về việc dùng dữ liệu API |
| Khóa API, mật khẩu trong mã nguồn hoặc Git | Ràng buộc bảo mật (SC-6) | Biến môi trường, `.env` trong `.gitignore` (NFR-SEC-02) |

### 4.3. Dữ liệu gửi ra bên ngoài

Bên ngoài duy nhất nhận dữ liệu là **nhà cung cấp dịch vụ AI** đã được nhóm chọn. Chỉ gửi: mẫu prompt của luồng và các trường ngữ cảnh ở Mục 1. Không gửi thông tin tài khoản, danh sách bản nháp khác hay log. Khi khảo sát giáo viên (`1.2.2`), ý kiến được ẩn danh (GV1, GV2, …) và không nhập vào hệ thống.

## 5. Kiểm tra tính nhất quán với phạm vi

| Tiêu chí của Issue #12 | Kết quả |
|---|---|
| Có trường ngữ cảnh tối thiểu cho từng luồng | Mục 1: mỗi luồng có 4 trường bắt buộc (luồng 3 có 3 trường bắt buộc và khối lớp tùy chọn) |
| Có dạng đầu ra cho ba luồng | Mục 2 |
| Có thao tác xem, sửa, lưu, bỏ | Mục 3 |
| Ghi rõ dữ liệu không thu thập | Mục 4.2 |
| Không yêu cầu dữ liệu cá nhân học sinh | Không trường nào ở Mục 1 yêu cầu. `class_notes` chỉ nhận mô tả tổng quát, có nhắc nhở |
| Nhất quán với In-Scope / Out-of-Scope (`02_tuyen_bo_pham_vi.md`) | Các trường khớp với SC-3 "Nhập ngữ cảnh soạn bài". Không có upload, tích hợp LMS hay dữ liệu học sinh (SC-4) |

| Phiên bản | Ngày | Nội dung | Người thực hiện / xác nhận |
|---|---|---|---|
| v0.1 | 10/12/2026 | Lập bảng đầu vào/đầu ra và ranh giới dữ liệu | Nguyễn Hải Nam |
| v1.0 | [Chờ rà soát] | Tech Lead xác nhận tính khả thi; nhóm chốt | [Nhóm xác nhận] |
