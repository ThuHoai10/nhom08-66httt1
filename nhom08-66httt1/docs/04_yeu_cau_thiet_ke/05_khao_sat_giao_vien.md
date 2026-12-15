# 05. Khảo sát nhu cầu và khó khăn của giáo viên phổ thông

- **Gói WBS:** `1.2.2` – Khảo sát nhu cầu và khó khăn của giáo viên phổ thông (Issue #10)
- **Deliverable:** D2 – Hồ sơ nghiên cứu và yêu cầu
- **Trách nhiệm:** R/A: Nguyễn Hải Nam (BA); các thành viên hỗ trợ giới thiệu giáo viên tham gia
- **Căn cứ thiết kế câu hỏi:** tổng hợp tài liệu `04_tong_hop_tai_lieu_nghien_cuu.md`; đặc tả yêu cầu `01_dac_ta_yeu_cau.md`

> **Trạng thái:** ✅ Đã có công cụ khảo sát (Mục 2–4). ✅ Đã thu thập ý kiến của **3 giáo viên** đang dạy phổ thông ngày 15/12/2026 (Mục 6). Đạt tiêu chí hoàn thành của Issue #10 (Mục 9).

## 1. Phương pháp

| Mục | Nội dung |
|---|---|
| Mục tiêu | Xác minh các nhận định trong `01_tong_quan_va_muc_tieu.md` (Mục 2): mức độ tốn thời gian, khó khăn thường gặp, loại tài liệu cần ưu tiên, mức sẵn sàng dùng AI. Thu thập căn cứ để chốt mức ưu tiên các yêu cầu ở `01_dac_ta_yeu_cau.md`. |
| Đối tượng | Giáo viên đang dạy ở trường phổ thông (tiểu học, THCS, THPT). Ưu tiên đa dạng môn học và cấp học. |
| Cỡ mẫu tối thiểu | **3 giáo viên** (theo SMART OBJ-01 và tiêu chí của Issue #10). Mục tiêu mong muốn: 5–10 giáo viên. |
| Cách chọn mẫu | Chọn mẫu thuận tiện (*convenience sampling*): giáo viên là người quen, giáo viên trường cũ của các thành viên, hoặc do GVHD giới thiệu. |
| Hình thức | (1) **Bảng hỏi trực tuyến** (Google Forms) theo Mục 3, khoảng 10 phút; và/hoặc (2) **Phỏng vấn ngắn** 15–20 phút (gặp trực tiếp hoặc gọi video) theo Mục 4. |
| Biểu mẫu trực tuyến | [Google Form](https://docs.google.com/forms/d/e/1FAIpQLSf1v_WLz-dAWf3crW0_FApwY9uRdan9K4pJsiBds8yL6GftqQ/viewform), tạo ngày 15/12/2026 bằng `khao_sat/tao_google_form.gs` |
| Thời gian thu thập | 15/12/2026 |
| Đồng ý tham gia | Đọc lời mời ở Mục 2. Giáo viên đánh dấu đồng ý trước khi trả lời. Có quyền dừng bất cứ lúc nào. |
| Ẩn danh | Không thu thập họ tên, tên trường, số điện thoại, email trong dữ liệu báo cáo. Mỗi người được gán mã **GV1, GV2, …**. Nếu cần liên hệ lại, thông tin liên lạc được lưu riêng, không đưa lên GitHub và xóa khi kết thúc học phần. |
| Phân tích | Câu hỏi đóng: đếm số lượng và tỉ lệ (với mẫu nhỏ chỉ báo **số người**, không suy rộng). Câu hỏi mở: gom nhóm theo chủ đề (khó khăn, nhu cầu, lo ngại), trích dẫn ngắn có mã GV. |

## 2. Lời mời và đồng ý tham gia

> Kính gửi Thầy/Cô,
>
> Chúng em là nhóm sinh viên học phần Quản lý dự án CNTT. Nhóm đang tìm hiểu nhu cầu của giáo viên khi soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn, để thiết kế một công cụ Web có AI hỗ trợ tạo **bản nháp** mà giáo viên tự kiểm tra và chỉnh sửa.
>
> Khảo sát mất khoảng 10 phút. Câu trả lời chỉ dùng cho mục đích học tập, được **ẩn danh** (không ghi họ tên, tên trường) và Thầy/Cô có thể dừng bất cứ lúc nào. Xin Thầy/Cô **không ghi thông tin cá nhân của học sinh** trong câu trả lời.
>
> ☐ Tôi đồng ý tham gia khảo sát.

## 3. Bảng hỏi (dùng cho Google Forms)

Phương án được viết không có dấu phẩy để khớp với tệp xuất từ Google Forms. Form được tạo tự động bằng [`khao_sat/tao_google_form.gs`](khao_sat/tao_google_form.gs) (hướng dẫn ở [`khao_sat/README.md`](khao_sat/README.md)); không sửa tên câu hỏi trên form.

Ký hiệu: (1 lựa chọn) = chọn một; (nhiều lựa chọn) = chọn nhiều; (mở) = trả lời tự do. Cột "Phục vụ" ghi yêu cầu hoặc quyết định mà câu hỏi giúp kiểm chứng.

### Phần A – Thông tin chung (không định danh)

| Mã | Câu hỏi | Phương án | Phục vụ |
|---|---|---|---|
| A1 | Thầy/Cô đang dạy ở cấp học nào? | Tiểu học / THCS / THPT (1 lựa chọn) | Phân nhóm kết quả |
| A2 | Môn học chính Thầy/Cô dạy? | (mở, ngắn) | Danh sách `subject` |
| A3 | Số năm kinh nghiệm giảng dạy? | Dưới 5 / 5–10 / 11–20 / Trên 20 năm (1 lựa chọn) | Phân nhóm kết quả |
| A4 | Thầy/Cô có tham gia sinh hoạt tổ/nhóm chuyên môn định kỳ không? | Có / Không (1 lựa chọn) | Luồng 3 |

### Phần B – Soạn bài hiện nay

| Mã | Câu hỏi | Phương án | Phục vụ |
|---|---|---|---|
| B1 | Trung bình mỗi tuần Thầy/Cô dành bao nhiêu giờ để soạn kế hoạch bài dạy và bài giảng? | Dưới 2 / 2–5 / 6–10 / Trên 10 giờ (1 lựa chọn) | Xác minh mức tốn thời gian |
| B2 | Công việc nào tốn thời gian nhất? | Viết mục tiêu bài học / Thiết kế hoạt động học tập / Chuẩn bị học liệu và ví dụ / Soạn bài giảng/trình chiếu / Chuẩn bị hoạt động chuyên môn / Khác (nhiều lựa chọn, tối đa 2) | Ưu tiên luồng |
| B3 | Thầy/Cô thường gặp khó khăn gì khi soạn kế hoạch bài dạy? | (mở) | Nhu cầu, yêu cầu mới |
| B4 | Thầy/Cô soạn theo mẫu nào? | Theo Phụ lục IV Công văn 5512 / Mẫu riêng của trường/tổ / Không theo mẫu cố định / Khác (1 lựa chọn) | Cấu trúc đầu ra Luồng 1 (FR-KHBD-02) |
| B5 | Thầy/Cô thường chuẩn bị những loại hoạt động chuyên môn nào? | Sinh hoạt tổ theo nghiên cứu bài học / Chuyên đề / Dự giờ và rút kinh nghiệm / Hoạt động trải nghiệm / Khác (nhiều lựa chọn) | Trường `activity_type` (Luồng 3) |

### Phần C – Sử dụng AI

| Mã | Câu hỏi | Phương án | Phục vụ |
|---|---|---|---|
| C1 | Thầy/Cô đã từng dùng công cụ AI (ChatGPT, Gemini, Copilot, …) cho công việc giảng dạy chưa? | Thường xuyên / Thỉnh thoảng / Đã thử 1–2 lần / Chưa bao giờ (1 lựa chọn) | Mức sẵn sàng (đối chiếu nguồn B4) |
| C2 | Nếu đã dùng, Thầy/Cô dùng AI để làm gì? | Soạn kế hoạch bài dạy / Soạn bài giảng / Tạo câu hỏi/đề kiểm tra / Tìm ý tưởng hoạt động / Khác (nhiều lựa chọn) | Ưu tiên luồng |
| C3 | Vấn đề lớn nhất khi dùng AI để soạn bài là gì? | Nội dung sai hoặc không chính xác / Không đúng chương trình/khối lớp / Phải viết câu lệnh dài / Phải sửa nhiều / Lo ngại về dữ liệu / Khác (nhiều lựa chọn) | NFR-AI-03…07, FR-CTX |
| C4 | Thầy/Cô có sẵn sàng dùng một công cụ tạo **bản nháp** để mình tự kiểm tra và chỉnh sửa không? | Rất sẵn sàng / Sẵn sàng / Phân vân / Không sẵn sàng (1 lựa chọn) | Giả định chính của dự án |

### Phần D – Nhu cầu với công cụ dự kiến

| Mã | Câu hỏi | Phương án | Phục vụ |
|---|---|---|---|
| D1 | Xếp hạng mức hữu ích của 3 chức năng (1 = hữu ích nhất) | Bản nháp kế hoạch bài dạy / Dàn ý/nội dung bài giảng / Gợi ý hoạt động chuyên môn (xếp hạng) | Ưu tiên ba luồng |
| D2 | Thông tin nào Thầy/Cô sẵn sàng nhập để AI tạo bản nháp phù hợp hơn? | Môn học và khối lớp / Tên bài/chủ đề / Mục tiêu bài học / Thời lượng / Đặc điểm chung của lớp / Thiết bị sẵn có (nhiều lựa chọn) | Trường đầu vào (tệp `02`, Mục 1) |
| D3 | Thao tác nào **bắt buộc** phải có? | Sửa trực tiếp nội dung / Lưu và mở lại / Tạo lại phương án khác / Tải xuống Word / Sao chép nhanh (nhiều lựa chọn) | FR-ED-01…07 (xác nhận mức Must/Could) |
| D4 | Mức độ chi tiết mong muốn của bài giảng? | Dàn ý ngắn / Nội dung chi tiết / Cả hai – tự chọn (1 lựa chọn) | FR-BG-02 |
| D5 | Điều gì khiến Thầy/Cô **không tin tưởng** hoặc không dùng một công cụ như vậy? | (mở) | Rủi ro, NFR |
| D6 | Góp ý khác cho nhóm? | (mở) | — |

## 4. Hướng dẫn phỏng vấn ngắn (15–20 phút)

Dùng khi giáo viên tiện trao đổi trực tiếp. Người phỏng vấn ghi chép theo mã GV, không ghi âm nếu giáo viên không đồng ý.

1. *(Mở đầu)* Đọc lời mời ở Mục 2 và xin đồng ý. Hỏi nhanh các câu A1–A4.
2. Thầy/Cô kể lại lần gần nhất soạn một kế hoạch bài dạy: bắt đầu từ đâu, mất bao lâu, bước nào khó nhất?
3. Khi chuẩn bị hoạt động chuyên môn (sinh hoạt tổ, chuyên đề), Thầy/Cô thường cần chuẩn bị những gì?
4. Thầy/Cô đã dùng AI cho việc soạn bài chưa? Nếu có: tình huống nào hữu ích, tình huống nào gây phiền? Nếu chưa: vì sao?
5. *(Cho xem mô tả 3 luồng ở `03_luong_giao_vien_ba_luong.md`, Mục 2)* Luồng nào Thầy/Cô thấy hữu ích nhất? Còn thiếu bước nào?
6. Nếu AI tạo bản nháp, Thầy/Cô sẽ kiểm tra những gì trước khi dùng?
7. Điều gì sẽ khiến Thầy/Cô không dùng công cụ này?
8. *(Kết thúc)* Cảm ơn. Hỏi giáo viên có muốn góp ý khi có bản prototype không. Thông tin liên lạc lưu riêng, không đưa lên GitHub.

## 5. Phiếu ghi chép phỏng vấn (mỗi giáo viên một phiếu)

| Mục | Nội dung |
|---|---|
| Mã người tham gia | GV_ |
| Ngày / hình thức | [ngày] / [trực tiếp / gọi video] |
| Người phỏng vấn | [thành viên nhóm] |
| Đồng ý tham gia | ☐ Có |
| Cấp học / môn / kinh nghiệm | |
| Ý chính câu 2–7 | |
| Trích dẫn đáng chú ý (đã bỏ thông tin định danh) | |
| Yêu cầu mới hoặc yêu cầu cần đổi ưu tiên | |

## 6. Kết quả khảo sát

> **Nguồn dữ liệu:** Google Form ở Mục 1, thu thập ngày 15/12/2026. Có 4 lượt gửi: 3 lượt đồng ý tham gia (GV1–GV3), 1 lượt chọn "không đồng ý" và bị loại theo Mục 2. Cả 3 người đều tự điền form; không có lượt phỏng vấn điền hộ. Người thực hiện (Nguyễn Hải Nam) xác nhận ngày 15/12/2026 rằng cả 3 là giáo viên đang dạy phổ thông. Thông tin liên hệ của họ không đưa lên GitHub.
>
> Bảng 6.1 và 6.2 được sinh tự động từ tệp CSV bằng [`khao_sat/tong_hop_ket_qua.py`](khao_sat/tong_hop_ket_qua.py). Tệp CSV gốc không đưa lên GitHub. Bản chạy thử bằng **dữ liệu giả định** ở [`khao_sat/ket_qua_mo_phong.md`](khao_sat/ket_qua_mo_phong.md) **không** thuộc kết quả này.

### 6.1. Danh sách người tham gia (đã ẩn danh)

| Mã | Cấp học | Môn | Kinh nghiệm | Hình thức | Ngày |
|---|---|---|---|---|---|
| GV1 | THCS | Toán | Dưới 5 năm | Google Forms | 15/12/2026 |
| GV2 | Tiểu học | Toán | Dưới 5 năm | Google Forms | 15/12/2026 |
| GV3 | THPT | Văn | 5–10 năm | Google Forms | 15/12/2026 |

### 6.2. Tổng hợp câu hỏi đóng

Tổng số người: **3**. Mẫu nhỏ nên chỉ báo số người, không suy rộng (xem Mục 7).

| Câu | Kết quả (số người / tổng) |
|---|---|
| A4 – Tham gia sinh hoạt tổ/nhóm chuyên môn | Có: 3/3; Không: 0/3 |
| B1 – Giờ soạn bài mỗi tuần | Dưới 2 giờ: 1/3; 2–5 giờ: 2/3; 6–10 giờ: 0/3; Trên 10 giờ: 0/3 |
| B2 – Công việc tốn thời gian nhất (tối đa 2) | Viết mục tiêu bài học: 0/3; Thiết kế hoạt động học tập: 1/3; Chuẩn bị học liệu và ví dụ: 0/3; Soạn bài giảng/trình chiếu: 3/3; Chuẩn bị hoạt động chuyên môn: 2/3 |
| B4 – Mẫu kế hoạch bài dạy đang dùng | Theo Phụ lục IV Công văn 5512: 0/3; Mẫu riêng của trường/tổ: 3/3; Không theo mẫu cố định: 0/3 |
| B5 – Loại hoạt động chuyên môn thường chuẩn bị | Sinh hoạt tổ theo nghiên cứu bài học: 2/3; Chuyên đề: 3/3; Dự giờ và rút kinh nghiệm: 1/3; Hoạt động trải nghiệm: 0/3 |
| C1 – Mức độ đã dùng AI | Thường xuyên: 0/3; Thỉnh thoảng: 3/3; Đã thử 1–2 lần: 0/3; Chưa bao giờ: 0/3 |
| C2 – Đã dùng AI để làm gì | Soạn kế hoạch bài dạy: 1/3; Soạn bài giảng: 2/3; Tạo câu hỏi/đề kiểm tra: 1/3; Tìm ý tưởng hoạt động: 1/3 |
| C3 – Vấn đề khi dùng AI | Nội dung sai hoặc không chính xác: 1/3; Không đúng chương trình/khối lớp: 1/3; Phải viết câu lệnh dài: 1/3; Phải sửa nhiều: 2/3; Lo ngại về dữ liệu: 2/3 |
| C4 – Mức sẵn sàng dùng công cụ tạo bản nháp | Rất sẵn sàng: 1/3; Sẵn sàng: 2/3; Phân vân: 0/3; Không sẵn sàng: 0/3 |
| D1 – Xếp hạng 3 chức năng (1 = hữu ích nhất) | Bản nháp kế hoạch bài dạy: hạng 1 = 1, hạng 2 = 2, hạng 3 = 0 (TB 1.7)<br>Dàn ý/nội dung bài giảng: hạng 1 = 2, hạng 2 = 1, hạng 3 = 0 (TB 1.3)<br>Gợi ý hoạt động chuyên môn: hạng 1 = 0, hạng 2 = 0, hạng 3 = 3 (TB 3.0) |
| D2 – Thông tin sẵn sàng nhập | Môn học và khối lớp: 2/3; Tên bài/chủ đề: 2/3; Mục tiêu bài học: 2/3; Thời lượng: 1/3; Đặc điểm chung của lớp: 0/3; Thiết bị sẵn có: 0/3 |
| D3 – Thao tác bắt buộc | Sửa trực tiếp nội dung: 1/3; Lưu và mở lại: 2/3; Tạo lại phương án khác: 3/3; Tải xuống Word: 1/3; Sao chép nhanh: 0/3 |
| D4 – Mức chi tiết bài giảng | Dàn ý ngắn: 1/3; Nội dung chi tiết: 2/3; Cả hai – tự chọn: 0/3 |

### 6.3. Chủ đề rút ra từ câu hỏi mở

Câu hỏi mở được trả lời rất ngắn: GV2 và GV3 ghi "k có" ở B3 và D5; cả 3 ghi "k có" ở D6. Vì vậy phần này chủ yếu dựa vào câu hỏi đóng.

| Chủ đề | Mô tả | Giáo viên nêu (mã) |
|---|---|---|
| Thiếu tài liệu khi soạn bài | B3: "Thiếu tài liệu" | GV1 |
| AI không thay thế giáo viên | D5: "Vẫn là AI ko thể thay thế được con người". Giáo viên chấp nhận AI ở vai trò hỗ trợ, quyết định cuối thuộc về giáo viên | GV1 |
| Soạn bài giảng/trình chiếu tốn thời gian nhất | B2: cả 3/3 chọn | GV1, GV2, GV3 |
| Lo ngại phải sửa nhiều và về dữ liệu | C3: mỗi vấn đề 2/3 | GV2, GV3 (cả hai vấn đề); GV1 lo nội dung sai, lệch chương trình |
| Sẵn sàng dùng công cụ tạo bản nháp | C4: 1 rất sẵn sàng, 2 sẵn sàng; cả 3 đã thỉnh thoảng dùng AI | GV1, GV2, GV3 |

### 6.4. Đối chiếu với đặc tả yêu cầu

Mẫu 3 người, chọn thuận tiện, nên các đề xuất dưới đây là **căn cứ tham khảo** để nhóm xác nhận ưu tiên ở Issue #11, không phải kết luận thống kê.

| Phát hiện | Yêu cầu bị ảnh hưởng (`01_dac_ta_yeu_cau.md`) | Đề xuất (giữ / đổi ưu tiên / thêm mới / cần Change Request) |
|---|---|---|
| "Tạo lại phương án khác" được cả 3/3 chọn là thao tác bắt buộc (D3) | FR-ED-05 (đang S) | **Đề xuất nâng lên Must.** Nhóm xác nhận ở #11 |
| "Lưu và mở lại" 2/3 chọn bắt buộc | FR-ED-02, FR-ED-03 (M) | Giữ |
| "Sửa trực tiếp" chỉ 1/3 chọn bắt buộc | FR-ED-01 (M) | Giữ Must, vì đây là cơ chế để giáo viên rà soát bản nháp AI (NFR-AI-01, NFR-AI-02) |
| "Tải xuống Word" chỉ 1/3 chọn | FR-ED-07 (C) | Giữ Could; **chưa cần Change Request** xuất `.docx`. Giả thuyết ở bản mô phỏng không được xác nhận |
| Cả 3/3 soạn theo **mẫu riêng của trường/tổ**, không ai chọn Phụ lục IV CV 5512 (B4) | FR-KHBD-02 (M) | Giữ cấu trúc theo Phụ lục IV làm khung mặc định, vì mẫu của trường thường dựa trên khung này; ghi rõ giáo viên chỉnh tiêu đề mục qua FR-ED-01. Hỏi thêm về mẫu cụ thể nếu có khảo sát vòng sau |
| Bài giảng được xếp hữu ích nhất (D1: TB 1,3), kế hoạch bài dạy thứ hai (TB 1,7); soạn bài giảng/trình chiếu tốn thời gian nhất (B2: 3/3) | FR-BG-01…03 | Giữ Must. Đề xuất ưu tiên làm Luồng 2 sớm trong `1.4.4` |
| Gợi ý hoạt động chuyên môn bị cả 3/3 xếp cuối (D1: TB 3,0), dù cả 3 đều tham gia sinh hoạt tổ (A4) và hay chuẩn bị chuyên đề (B5: 3/3) | FR-HDCM-01…03 | Giữ trong phạm vi (đã cam kết ba luồng trong `02_tuyen_bo_pham_vi.md`), nhưng làm sau Luồng 1 và 2; FR-HDCM-03 giữ Could |
| 2/3 muốn bài giảng "nội dung chi tiết", 1/3 "dàn ý ngắn" (D4) | FR-BG-02 (S) | Giữ lựa chọn mức chi tiết; mặc định nên là "nội dung chi tiết" |
| Trường sẵn sàng nhập: môn và khối, tên bài, mục tiêu (2/3 mỗi trường); thời lượng 1/3; đặc điểm lớp, thiết bị 0/3 (D2) | FR-CTX-02 (M), FR-CTX-03 (S) | Giữ: môn, khối, chủ đề là bắt buộc; thời lượng, đặc điểm lớp, thiết bị là tùy chọn |
| Lo ngại dữ liệu 2/3, phải sửa nhiều 2/3, nội dung sai hoặc lệch chương trình 1/3 mỗi loại (C3) | NFR-SEC-01, NFR-AI-02, FR-CTX-05, NFR-AI-06, NFR-AI-07 | Giữ; bổ sung câu giải thích ngắn về việc dữ liệu được dùng thế nào trên form nhập (FR-CTX-05) |
| Thời gian soạn bài tự báo thấp hơn dự kiến: 2/3 ở mức 2–5 giờ/tuần, 1/3 dưới 2 giờ (B1) | Bối cảnh ở `01_tong_quan_va_muc_tieu.md` | Không đổi yêu cầu; khi viết báo cáo, mô tả lợi ích theo hướng giảm khối lượng soạn bài giảng/trình chiếu, không khẳng định giáo viên mất rất nhiều giờ |
| Không có yêu cầu mới từ câu hỏi mở | — | Không có Change Request |

## 7. Giới hạn của khảo sát

- **Mẫu nhỏ và chọn thuận tiện** (3–10 giáo viên quen biết), nên kết quả **không đại diện** cho giáo viên phổ thông nói chung và không dùng để suy rộng thống kê. Chỉ dùng để định hướng yêu cầu cho prototype.
- Người tham gia có thể nghiêng về những người quan tâm đến công nghệ, hoặc trả lời theo hướng nhóm mong muốn (thiên lệch thuận lòng).
- Số giờ soạn bài là **tự ước lượng**, không đo thực tế.
- Mẫu thực tế chỉ có **3 giáo viên**, đều đã từng dùng AI; 2/3 có dưới 5 năm kinh nghiệm; không có giáo viên chưa từng dùng AI. Câu hỏi mở được trả lời rất ngắn nên ít thông tin định tính.
- Câu hỏi về công cụ dự kiến dựa trên mô tả, chưa có prototype để dùng thử. Ý kiến có thể thay đổi khi thử thực tế, sẽ kiểm chứng thêm ở `1.5.3`.

## 8. Phương án dự phòng nếu không tiếp cận đủ 3 giáo viên

Theo tiêu chí của Issue #10, nếu không khả thi phải ghi rõ giới hạn và có **phương án được GVHD chấp thuận**. Nhóm đề xuất theo thứ tự:

1. Mở rộng qua GVHD, giáo viên trường cũ hoặc nhóm giáo viên trực tuyến, chỉ gửi bảng hỏi ẩn danh.
2. Nếu vẫn thiếu: bổ sung bằng **sinh viên sư phạm năm cuối đã đi thực tập**, có ghi rõ đây là nhóm thay thế, không phải giáo viên đang dạy.
3. Kết hợp với các số liệu đã công bố ở `04_tong_hop_tai_lieu_nghien_cuu.md` (nguồn B3, B4) làm căn cứ thứ cấp.

| Nội dung | Thông tin |
|---|---|
| Số giáo viên thực tế tiếp cận được | 3 giáo viên đồng ý tham gia (1 tiểu học, 1 THCS, 1 THPT); 1 lượt không đồng ý bị loại |
| Phương án dự phòng đã dùng | Không cần (đã đạt tối thiểu 3 giáo viên) |
| GVHD chấp thuận (ngày, hình thức: email/trên lớp) | Không áp dụng |

## 9. Kiểm tra theo tiêu chí hoàn thành của Issue #10

| Đầu việc / tiêu chí | Trạng thái |
|---|---|
| Chuẩn bị câu hỏi hoặc công cụ khảo sát | ✅ Mục 2–5; form tạo tự động và script tổng hợp ở `khao_sat/` |
| Thu thập ý kiến giáo viên | ✅ 3 giáo viên, ngày 15/12/2026 (Mục 6) |
| Ẩn danh thông tin cá nhân | ✅ Form không hỏi tên, trường, email; báo cáo chỉ dùng mã GV1–GV3; CSV gốc không đưa lên GitHub |
| Ghi rõ phương pháp và giới hạn | ✅ Mục 1, Mục 7 |
| Kết quả tối thiểu 3 giáo viên, hoặc phương án được GVHD chấp thuận | ✅ Đạt tối thiểu 3 giáo viên (Mục 6.1) |

| Phiên bản | Ngày | Nội dung | Người thực hiện |
|---|---|---|---|
| v0.1 | 10/12/2026 | Bộ công cụ khảo sát, phương pháp, giới hạn, mẫu tổng hợp | Nguyễn Hải Nam |
| v0.2 | 15/12/2026 | Bổ sung bộ công cụ `khao_sat/` (tạo Google Form tự động, tin nhắn mời, script tổng hợp); chuẩn hóa phương án không dấu phẩy | Nguyễn Hải Nam |
| v0.3 | 15/12/2026 | Thêm bản chạy thử quy trình tổng hợp bằng dữ liệu mô phỏng có ghi nhãn (`khao_sat/ket_qua_mo_phong.md`); Mục 6 vẫn chờ dữ liệu thật | Nguyễn Hải Nam |
| v1.0 | 15/12/2026 | Điền kết quả khảo sát 3 giáo viên (Mục 6), chủ đề, đối chiếu yêu cầu; cập nhật giới hạn và Mục 8–9 | Nguyễn Hải Nam |
