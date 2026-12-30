# 01. Đặc tả yêu cầu chức năng và phi chức năng có truy vết

- **Gói WBS:** `1.2.3` – Đặc tả yêu cầu chức năng và phi chức năng có truy vết (Issue #11)
- **Deliverable:** D2 – Hồ sơ nghiên cứu và yêu cầu
- **Trách nhiệm:** R/A: Nguyễn Hải Nam (BA); C: Nguyễn Thị Thu Hoài, Dương Việt Anh, Nguyễn Cẩm Vân, Nguyễn Lê Anh Vũ
- **Tài liệu liên quan:** `02_dau_vao_dau_ra_va_ranh_gioi_du_lieu.md` (WBS `1.2.4`), `03_luong_giao_vien_ba_luong.md` (WBS `1.3.1`)

> **Trạng thái:** Bản đặc tả v0.1 do BA lập từ phạm vi đã duyệt. Mức ưu tiên là **đề xuất**, cần nhóm xác nhận tại buổi rà soát. Tổng hợp tài liệu đã có (`04`). Kết quả khảo sát 3 giáo viên (WBS `1.2.2`, Issue #10) đã có ngày 15/12/2026 và đã đối chiếu tại `05_khao_sat_giao_vien.md`, Mục 6.4: đề xuất nâng `FR-ED-05` từ Should lên Must, không phát sinh yêu cầu mới. Thêm, bớt hoặc đổi yêu cầu sau khi chốt phải đi qua quy trình Change Request (`05_kiem_soat_thay_doi_pham_vi.md`).

## 1. Quy ước

### 1.1. Mã yêu cầu

| Tiền tố | Nhóm yêu cầu |
|---|---|
| `FR-CTX` | Nhập và kiểm tra ngữ cảnh soạn bài (dùng chung cho ba luồng) |
| `FR-KHBD` | Luồng 1 – Bản nháp kế hoạch bài dạy |
| `FR-BG` | Luồng 2 – Dàn ý / nội dung bài giảng |
| `FR-HDCM` | Luồng 3 – Ý tưởng hoạt động chuyên môn |
| `FR-ED` | Xem, chỉnh sửa, lưu, loại bỏ bản nháp |
| `FR-ACC` | Tài khoản giáo viên demo |
| `NFR-SEC` | Bảo mật và quyền riêng tư dữ liệu |
| `NFR-AI` | Giới hạn và an toàn khi dùng AI |
| `NFR-USE` / `NFR-PERF` / `NFR-MNT` | Khả dụng, hiệu năng, bảo trì |

### 1.2. Mã nguồn truy vết

| Mã nguồn | Tài liệu gốc |
|---|---|
| `SC-x` | `projects/01-nckh/01-pham-vi-du-an/02_tuyen_bo_pham_vi.md`, mục x (ví dụ `SC-3` = Mục 3 In-Scope) |
| `OBJ-0x` | Mục tiêu SMART tại `01_tong_quan_va_muc_tieu.md` |
| `D1`–`D7` | Sản phẩm bàn giao và tiêu chí nghiệm thu tại `02_tuyen_bo_pham_vi.md`, Mục 2 |
| `NT-x` | Nguyên tắc tại `01_tong_quan_va_muc_tieu.md`, Mục 7 |
| `KS` | Khảo sát giáo viên, WBS `1.2.2`: `05_khao_sat_giao_vien.md` (đã có kết quả của 3 giáo viên, 15/12/2026) |
| `TL-xx` | Tổng hợp tài liệu nghiên cứu, WBS `1.2.1`: `04_tong_hop_tai_lieu_nghien_cuu.md` (ví dụ `TL-A1` = nguồn A1) |

### 1.3. Mức ưu tiên (MoSCoW)

- **M – Must:** bắt buộc để nghiệm thu D5. Thiếu thì không demo được ba luồng.
- **S – Should:** nên có, làm sau khi đủ Must.
- **C – Could:** làm nếu còn thời gian.
- **W – Won't (lần này):** ghi lại để khỏi tranh luận lại. Đây là các mục đã nằm ngoài phạm vi.

## 2. Yêu cầu chức năng

### 2.1. Nhập ngữ cảnh (dùng chung)

| Mã | Mô tả yêu cầu | Nguồn / truy vết | Ưu tiên (đề xuất) | Tiêu chí kiểm tra |
|---|---|---|:-:|---|
| FR-CTX-01 | Giáo viên chọn một trong ba loại nội dung cần tạo: kế hoạch bài dạy, bài giảng, hoạt động chuyên môn. | SC-1, SC-3, OBJ-02 | M | Màn hình có đủ 3 lựa chọn. Chọn loại nào thì form hiển thị đúng các trường của loại đó (theo tệp `02`). |
| FR-CTX-02 | Giáo viên nhập các trường ngữ cảnh bắt buộc: môn học, khối lớp, chủ đề/tên bài, mục tiêu (luồng 3 thay mục tiêu bằng mục đích hoạt động). | SC-3, D5 | M | Bỏ trống bất kỳ trường bắt buộc nào thì không gửi yêu cầu được và trường đó được đánh dấu lỗi. |
| FR-CTX-03 | Giáo viên nhập thêm các trường tùy chọn: thời lượng, đặc điểm chung của lớp (không định danh), yêu cầu riêng. | SC-3 | S | Gửi được cả khi trống và khi có các trường tùy chọn. Khi có, nội dung trường xuất hiện trong ngữ cảnh gửi AI (kiểm tra qua log backend đã ẩn khóa). |
| FR-CTX-04 | Hệ thống kiểm tra độ dài và giá trị hợp lệ của các trường (ví dụ khối lớp 1–12, thời lượng 1–300 phút, mỗi trường văn bản ≤ 1.000 ký tự). | NFR-SEC-03, NFR-AI-05 | M | Nhập giá trị ngoài miền thì nhận thông báo lỗi bằng tiếng Việt, yêu cầu không được gửi tới AI. |
| FR-CTX-05 | Form hiển thị nhắc nhở: không nhập họ tên, số điện thoại hay thông tin cá nhân của học sinh. | SC-4, SC-6, NFR-SEC-01 | M | Dòng nhắc nhở hiển thị cố định gần các trường văn bản tự do. |

### 2.2. Luồng 1 – Kế hoạch bài dạy

| Mã | Mô tả yêu cầu | Nguồn / truy vết | Ưu tiên (đề xuất) | Tiêu chí kiểm tra |
|---|---|---|:-:|---|
| FR-KHBD-01 | Từ ngữ cảnh hợp lệ, hệ thống gọi AI để tạo bản nháp kế hoạch bài dạy. | SC-1, SC-3, OBJ-02, D5 | M | Với 3 bộ ngữ cảnh mẫu thuộc 3 môn khác nhau, hệ thống đều trả về bản nháp. |
| FR-KHBD-02 | Bản nháp có đủ các phần: Mục tiêu; Thiết bị/học liệu; Tiến trình gồm các hoạt động (tên hoạt động, mục tiêu hoạt động, nội dung, cách tổ chức, sản phẩm dự kiến, thời gian ước tính). | SC-1, SC-3 | M | Kiểm tra bản nháp có đủ tiêu đề các phần. Thiếu phần nào thì ca kiểm thử không đạt. |
| FR-KHBD-03 | Tổng thời gian ước tính của các hoạt động bám theo thời lượng giáo viên nhập (khi có). | SC-3 | S | Lệch không quá ±10% so với thời lượng nhập, hoặc hệ thống hiển thị cảnh báo khi lệch. |

### 2.3. Luồng 2 – Bài giảng

| Mã | Mô tả yêu cầu | Nguồn / truy vết | Ưu tiên (đề xuất) | Tiêu chí kiểm tra |
|---|---|---|:-:|---|
| FR-BG-01 | Từ ngữ cảnh hợp lệ, hệ thống gọi AI để tạo dàn ý hoặc nội dung bản nháp bài giảng. | SC-1, SC-3, OBJ-02, D5 | M | Với 3 bộ ngữ cảnh mẫu, hệ thống đều trả về bản nháp. |
| FR-BG-02 | Giáo viên chọn mức chi tiết: **dàn ý** (các mục chính, ý chính) hoặc **nội dung chi tiết** (mỗi mục có đoạn giải thích, ví dụ, câu hỏi gợi mở). | SC-3 | S | Hai lựa chọn cho ra hai cấu trúc khác nhau đúng như mô tả. |
| FR-BG-03 | Bản nháp bài giảng có phần mở đầu, các mục nội dung chính và phần củng cố/tóm tắt. | SC-3 | M | Bản nháp có đủ 3 phần. |

### 2.4. Luồng 3 – Hoạt động chuyên môn

| Mã | Mô tả yêu cầu | Nguồn / truy vết | Ưu tiên (đề xuất) | Tiêu chí kiểm tra |
|---|---|---|:-:|---|
| FR-HDCM-01 | Từ chủ đề và mục đích hoạt động, hệ thống gọi AI để gợi ý ý tưởng hoạt động chuyên môn (ví dụ sinh hoạt tổ chuyên môn, nghiên cứu bài học, hoạt động trải nghiệm). | SC-1, SC-3, OBJ-02, D5 | M | Với 3 bộ ngữ cảnh mẫu, hệ thống đều trả về danh sách gợi ý. |
| FR-HDCM-02 | Mỗi gợi ý gồm: tên hoạt động, mục đích, đối tượng tham gia, các bước tổ chức, chuẩn bị, sản phẩm/minh chứng dự kiến. | SC-3 | M | Mỗi gợi ý có đủ 6 thành phần. |
| FR-HDCM-03 | Giáo viên chọn số lượng gợi ý từ 1 đến 5 (mặc định 3). | SC-3 | C | Hệ thống trả về đúng số gợi ý đã chọn. |

### 2.5. Xem, chỉnh sửa, lưu, loại bỏ bản nháp

| Mã | Mô tả yêu cầu | Nguồn / truy vết | Ưu tiên (đề xuất) | Tiêu chí kiểm tra |
|---|---|---|:-:|---|
| FR-ED-01 | Bản nháp hiển thị trong một vùng soạn thảo mà giáo viên sửa trực tiếp được (văn bản có định dạng cơ bản: tiêu đề, danh sách, in đậm). | SC-1, SC-3, D5, NT-1 | M | Sửa một đoạn bất kỳ rồi lưu và mở lại thì thấy nội dung đã sửa. |
| FR-ED-02 | Giáo viên lưu bản nháp kèm ngữ cảnh đã nhập, loại nội dung và thời điểm tạo/sửa. | SC-3, D5 | M | Bản nháp đã lưu xuất hiện trong danh sách với đủ thông tin đó. |
| FR-ED-03 | Giáo viên xem danh sách bản nháp đã lưu của mình, lọc theo loại nội dung và mở lại để sửa tiếp. | SC-3 | M | Danh sách chỉ hiển thị bản nháp của tài khoản đang đăng nhập. Bộ lọc theo 3 loại hoạt động đúng. |
| FR-ED-04 | Giáo viên loại bỏ bản nháp chưa lưu, hoặc xóa bản nháp đã lưu sau bước xác nhận. | SC-3, D5 | M | Xóa xong thì bản nháp không còn trong danh sách. Bấm Hủy ở hộp xác nhận thì bản nháp còn nguyên. |
| FR-ED-05 | Giáo viên yêu cầu "Tạo lại" với cùng ngữ cảnh, hoặc sửa ngữ cảnh rồi tạo lại. | SC-3 | S | Tạo lại cho ra bản nháp mới. Bản đang mở không bị mất nếu giáo viên chưa đồng ý thay thế. |
| FR-ED-06 | Khi rời trang mà có thay đổi chưa lưu, hệ thống hỏi xác nhận. | NFR-USE-02 | S | Sửa bản nháp rồi chuyển trang thì hộp xác nhận hiện ra. |
| FR-ED-07 | Giáo viên sao chép toàn bộ bản nháp vào bộ nhớ tạm hoặc tải xuống tệp `.md`/`.docx`. | SC-3 | C | Nội dung sao chép/tải xuống khớp với nội dung đang hiển thị. |

### 2.6. Tài khoản giáo viên demo

| Mã | Mô tả yêu cầu | Nguồn / truy vết | Ưu tiên (đề xuất) | Tiêu chí kiểm tra |
|---|---|---|:-:|---|
| FR-ACC-01 | Giáo viên đăng nhập bằng tài khoản demo (email/tên đăng nhập và mật khẩu) do nhóm cấp. | SC-3 ("Đăng nhập đơn giản") | M | Sai mật khẩu thì bị từ chối. Đúng thì vào được trang làm việc. |
| FR-ACC-02 | Giáo viên đăng xuất. Phiên hết hạn sau một khoảng thời gian không hoạt động. | NFR-SEC-04 | S | Sau khi đăng xuất, truy cập trực tiếp URL trang làm việc thì bị chuyển về trang đăng nhập. |
| FR-ACC-03 | Đăng ký công khai, quên mật khẩu, phân quyền nhiều vai trò. | SC-4 | W | Không xây dựng. Đã ghi rõ ở Out-of-Scope. |

## 3. Yêu cầu phi chức năng

### 3.1. Bảo mật và quyền riêng tư

| Mã | Mô tả yêu cầu | Nguồn / truy vết | Ưu tiên (đề xuất) | Tiêu chí kiểm tra |
|---|---|---|:-:|---|
| NFR-SEC-01 | Hệ thống không có trường nào yêu cầu dữ liệu cá nhân của học sinh, và không lưu dữ liệu đó một cách có chủ đích. | SC-4, SC-6, D5 | M | Rà soát form và lược đồ CSDL: không có trường họ tên, mã, ngày sinh, liên hệ của học sinh. |
| NFR-SEC-02 | Khóa API của dịch vụ AI chỉ nằm ở backend, đọc từ biến môi trường. Không xuất hiện ở frontend, trong log hay trên Git. | SC-3, SC-6, D5 | M | Tìm chuỗi khóa trong mã frontend đã build và trong lịch sử Git: không thấy. Tệp `.env` nằm trong `.gitignore`. |
| NFR-SEC-03 | Mọi dữ liệu đầu vào được kiểm tra ở backend (không chỉ ở frontend). Nội dung hiển thị được chống chèn mã (XSS). | SC-6 | M | Gửi trực tiếp tới API một yêu cầu vượt độ dài, hoặc chứa `<script>` thì bị từ chối hoặc được hiển thị dưới dạng văn bản thường. |
| NFR-SEC-04 | Mật khẩu tài khoản demo được lưu dạng băm (bcrypt/argon2). Phiên đăng nhập có thời hạn. | SC-3 | M | Kiểm tra bảng người dùng: không có mật khẩu dạng rõ. |
| NFR-SEC-05 | Mỗi giáo viên chỉ đọc, sửa, xóa được bản nháp của chính mình. | SC-3 | M | Dùng tài khoản A gọi API lấy bản nháp của tài khoản B thì nhận lỗi 403/404. |
| NFR-SEC-06 | Thông tin giáo viên tham gia khảo sát được ẩn danh trong mọi tài liệu nộp. | SC-6 | M | Báo cáo khảo sát chỉ dùng mã GV1, GV2, … |

### 3.2. Giới hạn và an toàn khi dùng AI

| Mã | Mô tả yêu cầu | Nguồn / truy vết | Ưu tiên (đề xuất) | Tiêu chí kiểm tra |
|---|---|---|:-:|---|
| NFR-AI-01 | Mọi bản nháp do AI tạo có nhãn cố định: "Nội dung do AI gợi ý, chỉ mang tính tham khảo. Giáo viên cần kiểm tra trước khi sử dụng." | SC-1, SC-3, D5, NT-1, NT-2 | M | Nhãn hiển thị ở cả 3 luồng, cả khi xem lại bản nháp đã lưu. |
| NFR-AI-02 | Hệ thống không tự động dùng hay chia sẻ bản nháp. Chỉ giáo viên quyết định lưu, sửa hoặc bỏ. | NT-1, SC-1 | M | Không có chức năng nào gửi hoặc xuất bản nội dung ra ngoài mà không do giáo viên thao tác. |
| NFR-AI-03 | Khi dịch vụ AI lỗi, quá thời gian chờ hoặc vượt hạn mức, hệ thống báo lỗi dễ hiểu, giữ nguyên ngữ cảnh đã nhập và cho phép thử lại. | SC-6, D6 | M | Giả lập lỗi API (khóa sai, timeout) thì nhận thông báo tiếng Việt, form vẫn còn dữ liệu. |
| NFR-AI-04 | Prompt gửi AI được thiết kế theo mẫu cho từng luồng và được quản lý tập trung ở backend (không ghép cứng rải rác). | SC-3 ("Thiết kế mẫu câu lệnh") | S | Mỗi luồng có một mẫu prompt riêng trong mã nguồn, có ghi phiên bản. |
| NFR-AI-05 | Giới hạn độ dài đầu vào và đầu ra, cùng số lần gọi AI trên mỗi tài khoản trong một khoảng thời gian, để kiểm soát chi phí. | SC-6 (Ngân sách) | S | Vượt giới hạn thì nhận thông báo, không phát sinh lời gọi API. |
| NFR-AI-06 | Hệ thống không tuyên bố nội dung AI "đúng chương trình" hay "đã thẩm định". | SC-4, NT-3 | M | Rà soát giao diện và tài liệu: không có câu khẳng định như vậy. |
| NFR-AI-07 | Nhóm ghi lại giới hạn quan sát được của AI (sai kiến thức, lệch khối lớp, thời gian không hợp lý, …) vào tài liệu đánh giá. | SC-2 (D6), OBJ-03 | M | D6 có mục giới hạn AI kèm ví dụ minh họa. |

### 3.3. Khả dụng, hiệu năng, bảo trì

| Mã | Mô tả yêu cầu | Nguồn / truy vết | Ưu tiên (đề xuất) | Tiêu chí kiểm tra |
|---|---|---|:-:|---|
| NFR-USE-01 | Giao diện tiếng Việt, dùng được trên trình duyệt máy tính phổ biến (Chrome, Edge bản mới), độ rộng từ 1280px. | SC-4 (chỉ Web trên máy tính) | M | Chạy 3 luồng trên Chrome và Edge đều không vỡ bố cục ở 1280px. |
| NFR-USE-02 | Giáo viên lần đầu dùng hoàn thành một luồng (nhập → nhận bản nháp → lưu) mà không cần hướng dẫn trực tiếp. | OBJ-02, KS | S | Thử với ít nhất 1 người dùng mục tiêu hoặc người đóng vai, ghi nhận số bước bị vướng. |
| NFR-PERF-01 | Trong lúc chờ AI, hệ thống hiển thị trạng thái đang xử lý. Thời gian chờ tối đa 60 giây thì báo lỗi quá thời gian. | NFR-AI-03 | M | Có chỉ báo đang xử lý. Quá 60 giây thì có thông báo timeout. |
| NFR-PERF-02 | Các thao tác không gọi AI (lưu, mở, xóa, liệt kê bản nháp) phản hồi dưới 2 giây trên môi trường demo. | D5 | S | Đo thủ công 5 lần mỗi thao tác. |
| NFR-MNT-01 | Có README hướng dẫn cài đặt và chạy, kèm tệp `.env.example` (không chứa giá trị thật). | D5, D7 | M | Một thành viên khác làm theo README chạy được prototype trên máy sạch. |

## 4. Ma trận truy vết tổng hợp

### 4.1. Yêu cầu theo luồng và chủ đề bắt buộc của Issue #11

| Chủ đề cần bao phủ | Yêu cầu |
|---|---|
| Luồng 1 – Kế hoạch bài dạy | FR-CTX-01…05, FR-KHBD-01…03 |
| Luồng 2 – Bài giảng | FR-CTX-01…05, FR-BG-01…03 |
| Luồng 3 – Hoạt động chuyên môn | FR-CTX-01…05, FR-HDCM-01…03 |
| Khả năng chỉnh sửa | FR-ED-01…07 |
| Bảo mật | NFR-SEC-01…06, FR-ACC-01…02 |
| Giới hạn AI | NFR-AI-01…07 |

### 4.2. Yêu cầu theo deliverable và WBS triển khai/kiểm thử

| Deliverable | Yêu cầu chính | WBS hiện thực | WBS kiểm thử |
|---|---|---|---|
| D5 – Prototype | FR-CTX, FR-KHBD, FR-BG, FR-HDCM, FR-ED, FR-ACC, NFR-SEC, NFR-AI-01…05 | `1.4.1`–`1.4.7` | `1.5.1`, `1.5.2` |
| D6 – Kiểm tra/đánh giá | NFR-AI-03, NFR-AI-07, NFR-USE-02 | — | `1.5.1`–`1.5.3` |
| D7 – Báo cáo/hướng dẫn | NFR-MNT-01, NFR-AI-06 | `1.5.4` | — |

### 4.3. Thống kê ưu tiên đề xuất

| Ưu tiên | Số yêu cầu |
|---|:-:|
| Must | 29 |
| Should | 10 |
| Could | 2 |
| Won't | 1 |
| **Tổng** | **42** |

## 5. Việc còn mở

- [x] Đối chiếu yêu cầu với kết quả khảo sát giáo viên (`1.2.2`): xem `05_khao_sat_giao_vien.md`, Mục 6.4 (15/12/2026). Đề xuất chính: nâng FR-ED-05 lên Must; chưa cần Change Request xuất Word; không phát sinh yêu cầu mới.
- [ ] Nhóm rà soát và chốt cột ưu tiên. Ghi ngày và người xác nhận vào bảng dưới.
- [ ] QA (Nguyễn Cẩm Vân) dùng cột "Tiêu chí kiểm tra" làm đầu vào cho bộ kiểm thử `1.5.1`.

| Phiên bản | Ngày | Nội dung | Người thực hiện / xác nhận |
|---|---|---|---|
| v0.1 | 10/12/2026 | Lập bản đặc tả đầu tiên từ phạm vi đã duyệt | Nguyễn Hải Nam |
| v1.0 | [Chờ rà soát] | Chốt ưu tiên và đối chiếu khảo sát | [Nhóm xác nhận] |
