# Kết quả khảo sát MÔ PHỎNG (dữ liệu giả định)

> ⚠️ **KHÔNG PHẢI KẾT QUẢ KHẢO SÁT THẬT.** Toàn bộ 5 người trả lời (mã **MP1–MP5**) và mọi câu trả lời trong tệp này là **giả định do nhóm tự đặt ra**, không có giáo viên nào trả lời. Tệp chỉ dùng để:
> 1. Chạy thử trọn quy trình: Google Form → CSV → `tong_hop_ket_qua.py` → bảng tổng hợp → đối chiếu yêu cầu.
> 2. Làm mẫu cách trình bày Mục 6 của [`05_khao_sat_giao_vien.md`](../05_khao_sat_giao_vien.md).
> 3. Nêu các **giả thuyết** cần kiểm chứng bằng khảo sát thật.
>
> **Không** dùng số liệu ở đây làm căn cứ chốt ưu tiên yêu cầu, **không** chép vào Mục 6, **không** trích dẫn trong báo cáo như ý kiến giáo viên. Tiêu chí của Issue #10 (kết quả tối thiểu 3 giáo viên thật, hoặc phương án được GVHD chấp thuận) **chưa đạt**.

| Mục | Nội dung |
|---|---|
| Dữ liệu đầu vào | [`du_lieu_mo_phong.csv`](du_lieu_mo_phong.csv), cùng định dạng tệp xuất từ Google Forms do `tao_google_form.gs` tạo |
| Lệnh chạy | `python tong_hop_ket_qua.py du_lieu_mo_phong.csv --phong-van 3`, sau đó đổi mã GV thành MP |
| Cách đặt giả định | Đa dạng cấp học (1 tiểu học, 2 THCS, 2 THPT), môn học và mức kinh nghiệm; xu hướng trả lời dựa trên các nhận định của tài liệu đã tổng hợp ở [`04_tong_hop_tai_lieu_nghien_cuu.md`](../04_tong_hop_tai_lieu_nghien_cuu.md) (giáo viên tốn thời gian soạn bài, lo ngại AI sai kiến thức, cần giáo viên kiểm tra lại) |
| Ngày tạo | 15/12/2026 |
| Người thực hiện | Nguyễn Hải Nam |


### M.1. Danh sách người tham gia (đã ẩn danh)

| Mã | Cấp học | Môn | Kinh nghiệm | Hình thức | Ngày |
|---|---|---|---|---|---|
| MP1 | THCS | Toán | 5–10 năm | Google Forms | Mô phỏng |
| MP2 | THPT | Ngữ văn | 11–20 năm | Google Forms | Mô phỏng |
| MP3 | Tiểu học | Tiếng Việt | Trên 20 năm | Phỏng vấn (nhóm ghi vào form) | Mô phỏng |
| MP4 | THCS | Khoa học tự nhiên | Dưới 5 năm | Google Forms | Mô phỏng |
| MP5 | THPT | Tin học | 5–10 năm | Google Forms | Mô phỏng |

### M.2. Tổng hợp câu hỏi đóng

Tổng số người: **5**. Mẫu nhỏ nên chỉ báo số người, không suy rộng (xem Mục 7).

| Câu | Kết quả (số người / tổng) |
|---|---|
| A4 – Tham gia sinh hoạt tổ/nhóm chuyên môn | Có: 5/5; Không: 0/5 |
| B1 – Giờ soạn bài mỗi tuần | Dưới 2 giờ: 0/5; 2–5 giờ: 2/5; 6–10 giờ: 2/5; Trên 10 giờ: 1/5 |
| B2 – Công việc tốn thời gian nhất (tối đa 2) | Viết mục tiêu bài học: 0/5; Thiết kế hoạt động học tập: 4/5; Chuẩn bị học liệu và ví dụ: 2/5; Soạn bài giảng/trình chiếu: 2/5; Chuẩn bị hoạt động chuyên môn: 2/5 |
| B4 – Mẫu kế hoạch bài dạy đang dùng | Theo Phụ lục IV Công văn 5512: 4/5; Mẫu riêng của trường/tổ: 1/5; Không theo mẫu cố định: 0/5 |
| B5 – Loại hoạt động chuyên môn thường chuẩn bị | Sinh hoạt tổ theo nghiên cứu bài học: 3/5; Chuyên đề: 3/5; Dự giờ và rút kinh nghiệm: 3/5; Hoạt động trải nghiệm: 2/5 |
| C1 – Mức độ đã dùng AI | Thường xuyên: 2/5; Thỉnh thoảng: 1/5; Đã thử 1–2 lần: 1/5; Chưa bao giờ: 1/5 |
| C2 – Đã dùng AI để làm gì | Soạn kế hoạch bài dạy: 2/5; Soạn bài giảng: 2/5; Tạo câu hỏi/đề kiểm tra: 3/5; Tìm ý tưởng hoạt động: 3/5; _(1 người bỏ qua)_ |
| C3 – Vấn đề khi dùng AI | Nội dung sai hoặc không chính xác: 2/5; Không đúng chương trình/khối lớp: 2/5; Phải viết câu lệnh dài: 1/5; Phải sửa nhiều: 3/5; Lo ngại về dữ liệu: 2/5 |
| C4 – Mức sẵn sàng dùng công cụ tạo bản nháp | Rất sẵn sàng: 1/5; Sẵn sàng: 3/5; Phân vân: 1/5; Không sẵn sàng: 0/5 |
| D1 – Xếp hạng 3 chức năng (1 = hữu ích nhất) | Bản nháp kế hoạch bài dạy: hạng 1 = 3, hạng 2 = 2, hạng 3 = 0 (TB 1.4)<br>Dàn ý/nội dung bài giảng: hạng 1 = 1, hạng 2 = 1, hạng 3 = 3 (TB 2.4)<br>Gợi ý hoạt động chuyên môn: hạng 1 = 1, hạng 2 = 2, hạng 3 = 2 (TB 2.2) |
| D2 – Thông tin sẵn sàng nhập | Môn học và khối lớp: 5/5; Tên bài/chủ đề: 5/5; Mục tiêu bài học: 4/5; Thời lượng: 4/5; Đặc điểm chung của lớp: 2/5; Thiết bị sẵn có: 2/5 |
| D3 – Thao tác bắt buộc | Sửa trực tiếp nội dung: 5/5; Lưu và mở lại: 2/5; Tạo lại phương án khác: 2/5; Tải xuống Word: 5/5; Sao chép nhanh: 2/5 |
| D4 – Mức chi tiết bài giảng | Dàn ý ngắn: 2/5; Nội dung chi tiết: 1/5; Cả hai – tự chọn: 2/5 |

### M.3. Câu trả lời mở (giả định)

**B3 – Khó khăn khi soạn kế hoạch bài dạy**

- MP1: “Mất nhiều thời gian nghĩ hoạt động khởi động và tìm ví dụ gắn với thực tế cho từng bài.”
- MP2: “Mỗi bài phải viết đủ các hoạt động theo mẫu, phần tổ chức thực hiện rất dài.”
- MP3: “Khó tìm tranh ảnh và trò chơi phù hợp lứa tuổi; làm trình chiếu mất thời gian.”
- MP4: “Môn tích hợp nên phải tự tìm hiểu cả phần Lý, Hóa, Sinh; thiết kế thí nghiệm và phiếu học tập mất nhiều thời gian.”
- MP5: “Ngoài soạn bài còn chuẩn bị chuyên đề và sinh hoạt tổ nên thường bị dồn việc vào cuối tuần.”

**D5 – Điều khiến không tin tưởng/không dùng**

- MP1: “Nếu AI đưa kiến thức sai mà không cảnh báo thì tôi không dám dùng.”
- MP2: “Văn bản AI viết chung chung, không bám ngữ liệu của bộ sách giáo khoa đang dùng.”
- MP3: “Tôi không rành máy tính; nếu phải gõ nhiều hoặc thao tác phức tạp thì sẽ không dùng.”
- MP4: “Không rõ AI lấy nội dung từ đâu; cần đánh dấu phần nào giáo viên phải kiểm tra lại.”
- MP5: “Lo bài giảng của mình bị lưu lại hoặc bị dùng để huấn luyện AI.”

**D6 – Góp ý khác**

- MP2: “Nên cho chọn bộ sách giáo khoa.”
- MP3: “Giao diện nên đơn giản, chữ to.”
- MP4: “Nên gợi ý kèm phiếu học tập.”

### M.4. Chủ đề rút ra (giả định)

| Chủ đề | Mô tả | Người nêu (mã) |
|---|---|---|
| Thiết kế hoạt động tốn thời gian | Khó nhất là nghĩ hoạt động, ví dụ thực tế, phiếu học tập, thí nghiệm cho từng bài | MP1, MP2, MP4 (B2: 4/5 chọn "Thiết kế hoạt động học tập") |
| Lo ngại độ chính xác và bám chương trình | Sợ AI sai kiến thức, viết chung chung, không bám bộ sách giáo khoa; cần đánh dấu phần phải kiểm tra | MP1, MP2, MP4 |
| Lo ngại dữ liệu | Sợ bài giảng bị lưu lại hoặc dùng để huấn luyện AI | MP3, MP5 |
| Cần thao tác đơn giản | Không muốn gõ nhiều hay viết câu lệnh dài; giao diện đơn giản, chữ to | MP3 |
| Cần xuất Word | Cả 5/5 chọn "Tải xuống Word" là thao tác bắt buộc | MP1–MP5 |

### M.5. Đối chiếu với đặc tả yêu cầu (giả thuyết cần kiểm chứng)

| Giả thuyết (nếu khảo sát thật cho kết quả tương tự) | Yêu cầu liên quan (`01_dac_ta_yeu_cau.md`) | Hướng xử lý khi đã có dữ liệu thật |
|---|---|---|
| Kế hoạch bài dạy là chức năng hữu ích nhất (D1: TB 1,4) | FR-KHBD-01…03 | Giữ mức Must; ưu tiên làm trước trong 1.4.3 |
| Đa số soạn theo Phụ lục IV CV 5512 (B4: 4/5) | FR-KHBD-02 | Giữ cấu trúc theo Phụ lục IV |
| Sửa trực tiếp là bắt buộc (D3: 5/5) | FR-ED-01 | Giữ Must |
| Tải xuống **Word** là bắt buộc (D3: 5/5), trong khi đặc tả hiện chỉ có sao chép hoặc tải `.md` | FR-ED-07 | Cân nhắc **Change Request** bổ sung xuất `.docx` theo quy trình ở `05_kiem_soat_thay_doi_pham_vi.md` |
| Giáo viên muốn tự chọn dàn ý hay nội dung chi tiết (D4: 2 dàn ý, 1 chi tiết, 2 cả hai) | FR-BG-02 | Giữ lựa chọn mức chi tiết |
| Lo ngại AI sai hoặc lệch chương trình (C3: 3/5 chọn ít nhất một trong hai) | NFR-AI-01, NFR-AI-06, NFR-AI-07 | Giữ nhãn "do AI gợi ý", không tuyên bố đúng chương trình; ghi nhận giới hạn ở 1.5.3 |
| Lo ngại dữ liệu (C3: 2/5) | NFR-SEC-01, NFR-AI-02 | Bổ sung thông báo rõ dữ liệu được dùng thế nào trên form nhập (FR-CTX-05) |
| Trường đầu vào được chấp nhận nhiều nhất: môn, khối lớp, tên bài (5/5), mục tiêu và thời lượng (4/5) | FR-CTX-02, FR-CTX-03 | Giữ các trường bắt buộc hiện có; đặc điểm lớp và thiết bị để tùy chọn |
| Tạo lại phương án khác ít được chọn là bắt buộc (2/5) | FR-ED-05 | Có thể xem xét hạ ưu tiên |

## Việc tiếp theo

1. Tạo form thật và gửi cho giáo viên (Bước 1–2 trong [`README.md`](README.md)).
2. Khi có kết quả thật, chạy lại cùng script trên tệp CSV thật và điền Mục 6 của `05_khao_sat_giao_vien.md`.
3. So sánh kết quả thật với các giả thuyết ở M.5, ghi rõ giả thuyết nào được xác nhận hay bị bác bỏ.
