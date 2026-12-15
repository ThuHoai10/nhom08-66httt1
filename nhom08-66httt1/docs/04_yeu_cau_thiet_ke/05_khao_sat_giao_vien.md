# 05. Khảo sát nhu cầu và khó khăn của giáo viên phổ thông

- **Gói WBS:** `1.2.2` – Khảo sát nhu cầu và khó khăn của giáo viên phổ thông (Issue #10)
- **Deliverable:** D2 – Hồ sơ nghiên cứu và yêu cầu
- **Trách nhiệm:** R/A: Nguyễn Hải Nam (BA); các thành viên hỗ trợ giới thiệu giáo viên tham gia
- **Căn cứ thiết kế câu hỏi:** tổng hợp tài liệu `04_tong_hop_tai_lieu_nghien_cuu.md`; đặc tả yêu cầu `01_dac_ta_yeu_cau.md`

> **Trạng thái:** ✅ Đã có **công cụ khảo sát** (Mục 2–4). ⏳ **Chưa thu thập dữ liệu.** Bảng kết quả ở Mục 6 để trống có chủ đích. Chỉ điền sau khi có câu trả lời thật của giáo viên. Không điền số liệu giả định.

## 1. Phương pháp

| Mục | Nội dung |
|---|---|
| Mục tiêu | Xác minh các nhận định trong `01_tong_quan_va_muc_tieu.md` (Mục 2): mức độ tốn thời gian, khó khăn thường gặp, loại tài liệu cần ưu tiên, mức sẵn sàng dùng AI. Thu thập căn cứ để chốt mức ưu tiên các yêu cầu ở `01_dac_ta_yeu_cau.md`. |
| Đối tượng | Giáo viên đang dạy ở trường phổ thông (tiểu học, THCS, THPT). Ưu tiên đa dạng môn học và cấp học. |
| Cỡ mẫu tối thiểu | **3 giáo viên** (theo SMART OBJ-01 và tiêu chí của Issue #10). Mục tiêu mong muốn: 5–10 giáo viên. |
| Cách chọn mẫu | Chọn mẫu thuận tiện (*convenience sampling*): giáo viên là người quen, giáo viên trường cũ của các thành viên, hoặc do GVHD giới thiệu. |
| Hình thức | (1) **Bảng hỏi trực tuyến** (Google Forms) theo Mục 3, khoảng 10 phút; và/hoặc (2) **Phỏng vấn ngắn** 15–20 phút (gặp trực tiếp hoặc gọi video) theo Mục 4. |
| Biểu mẫu trực tuyến | [Google Form](https://docs.google.com/forms/d/e/1FAIpQLSf1v_WLz-dAWf3crW0_FApwY9uRdan9K4pJsiBds8yL6GftqQ/viewform), tạo ngày 15/12/2026 bằng `khao_sat/tao_google_form.gs` |
| Thời gian thu thập | Bắt đầu 15/12/2026; [điền ngày kết thúc] |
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

## 6. Kết quả khảo sát (chờ thu thập)

> ⚠️ **Để trống cho đến khi có dữ liệu thật.** Mỗi dòng ứng với một giáo viên đã đồng ý tham gia. Không điền số liệu ước đoán.
>
> Bảng 6.1 và 6.2 được sinh từ tệp CSV của Google Forms bằng [`khao_sat/tong_hop_ket_qua.py`](khao_sat/tong_hop_ket_qua.py) (Bước 4 trong [`khao_sat/README.md`](khao_sat/README.md)). Tệp CSV gốc không đưa lên GitHub.
>
> Bản chạy thử quy trình bằng **dữ liệu giả định** (không phải kết quả thật, không dùng làm căn cứ) ở [`khao_sat/ket_qua_mo_phong.md`](khao_sat/ket_qua_mo_phong.md).

### 6.1. Danh sách người tham gia (đã ẩn danh)

| Mã | Cấp học | Môn | Kinh nghiệm | Hình thức | Ngày |
|---|---|---|---|---|---|
| GV1 | | | | | |
| GV2 | | | | | |
| GV3 | | | | | |

### 6.2. Tổng hợp câu hỏi đóng

| Câu | Kết quả (số người / tổng) |
|---|---|
| B1 – Giờ soạn bài mỗi tuần | |
| B2 – Công việc tốn thời gian nhất | |
| B4 – Mẫu kế hoạch bài dạy đang dùng | |
| C1 – Mức độ đã dùng AI | |
| C3 – Vấn đề khi dùng AI | |
| C4 – Mức sẵn sàng dùng công cụ tạo bản nháp | |
| D1 – Xếp hạng 3 chức năng | |
| D3 – Thao tác bắt buộc | |

### 6.3. Chủ đề rút ra từ câu hỏi mở

| Chủ đề | Mô tả | Giáo viên nêu (mã) |
|---|---|---|
| | | |

### 6.4. Đối chiếu với đặc tả yêu cầu

| Phát hiện | Yêu cầu bị ảnh hưởng (`01_dac_ta_yeu_cau.md`) | Đề xuất (giữ / đổi ưu tiên / thêm mới / cần Change Request) |
|---|---|---|
| | | |

## 7. Giới hạn của khảo sát

- **Mẫu nhỏ và chọn thuận tiện** (3–10 giáo viên quen biết), nên kết quả **không đại diện** cho giáo viên phổ thông nói chung và không dùng để suy rộng thống kê. Chỉ dùng để định hướng yêu cầu cho prototype.
- Người tham gia có thể nghiêng về những người quan tâm đến công nghệ, hoặc trả lời theo hướng nhóm mong muốn (thiên lệch thuận lòng).
- Số giờ soạn bài là **tự ước lượng**, không đo thực tế.
- Câu hỏi về công cụ dự kiến dựa trên mô tả, chưa có prototype để dùng thử. Ý kiến có thể thay đổi khi thử thực tế, sẽ kiểm chứng thêm ở `1.5.3`.

## 8. Phương án dự phòng nếu không tiếp cận đủ 3 giáo viên

Theo tiêu chí của Issue #10, nếu không khả thi phải ghi rõ giới hạn và có **phương án được GVHD chấp thuận**. Nhóm đề xuất theo thứ tự:

1. Mở rộng qua GVHD, giáo viên trường cũ hoặc nhóm giáo viên trực tuyến, chỉ gửi bảng hỏi ẩn danh.
2. Nếu vẫn thiếu: bổ sung bằng **sinh viên sư phạm năm cuối đã đi thực tập**, có ghi rõ đây là nhóm thay thế, không phải giáo viên đang dạy.
3. Kết hợp với các số liệu đã công bố ở `04_tong_hop_tai_lieu_nghien_cuu.md` (nguồn B3, B4) làm căn cứ thứ cấp.

| Nội dung | Thông tin |
|---|---|
| Số giáo viên thực tế tiếp cận được | [Điền] |
| Phương án dự phòng đã dùng | [Điền hoặc "Không cần"] |
| GVHD chấp thuận (ngày, hình thức: email/trên lớp) | [Điền] |

## 9. Kiểm tra theo tiêu chí hoàn thành của Issue #10

| Đầu việc / tiêu chí | Trạng thái |
|---|---|
| Chuẩn bị câu hỏi hoặc công cụ khảo sát | ✅ Mục 2–5; form tạo tự động và script tổng hợp ở `khao_sat/` |
| Thu thập ý kiến giáo viên | ⏳ Chưa thực hiện, cần điền Mục 6 |
| Ẩn danh thông tin cá nhân | ✅ Quy trình ở Mục 1; mã GV ở Mục 6 |
| Ghi rõ phương pháp và giới hạn | ✅ Mục 1, Mục 7 |
| Kết quả tối thiểu 3 giáo viên, hoặc phương án được GVHD chấp thuận | ⏳ Mục 6 hoặc Mục 8 |

| Phiên bản | Ngày | Nội dung | Người thực hiện |
|---|---|---|---|
| v0.1 | 10/12/2026 | Bộ công cụ khảo sát, phương pháp, giới hạn, mẫu tổng hợp | Nguyễn Hải Nam |
| v0.2 | 15/12/2026 | Bổ sung bộ công cụ `khao_sat/` (tạo Google Form tự động, tin nhắn mời, script tổng hợp); chuẩn hóa phương án không dấu phẩy | Nguyễn Hải Nam |
| v0.3 | 15/12/2026 | Thêm bản chạy thử quy trình tổng hợp bằng dữ liệu mô phỏng có ghi nhãn (`khao_sat/ket_qua_mo_phong.md`); Mục 6 vẫn chờ dữ liệu thật | Nguyễn Hải Nam |
| v1.0 | [Sau khi thu thập] | Điền kết quả và đối chiếu yêu cầu | Nguyễn Hải Nam |
