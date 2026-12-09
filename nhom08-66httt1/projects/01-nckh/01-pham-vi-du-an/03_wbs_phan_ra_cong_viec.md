# 03. CẤU TRÚC PHÂN RÃ CÔNG VIỆC (WBS)

**Tên dự án:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn.

**Người phụ trách:** Dương Việt Anh – Tech Lead  

## 1. Mục đích và nguyên tắc phân rã

WBS phân rã phạm vi dự án thành các gói công việc có mã, mô tả và đầu ra dự kiến để lập kế hoạch, phân công RACI và theo dõi thay đổi. Cấu trúc gồm **3 cấp**: cấp 1 là dự án (`1.0`), cấp 2 là 6 hạng mục/giai đoạn (`1.1`–`1.6`), cấp 3 là các gói công việc có thể giao và theo dõi (`1.x.x`). WBS được giới hạn theo phạm vi dự kiến ở `02`; phần ngoài phạm vi không được tạo gói công việc nếu chưa có CR được duyệt.

**Quy tắc hoàn thành gói công việc:** có đầu ra kiểm tra được; không nhầm lẫn đầu ra dự kiến với sản phẩm đã hoàn tất; gói công việc ảnh hưởng phạm vi phải được đồng bộ với tiêu chí nghiệm thu và RACI.

## 2. Sơ đồ WBS

```text
1.0 DỰ ÁN: NỀN TẢNG WEB TÍCH HỢP AI HỖ TRỢ GIÁO VIÊN PHỔ THÔNG

    1.1. Khởi tạo và quản lý dự án
        1.1.1. Xác định mục tiêu và các bên liên quan
        1.1.2. Lập kế hoạch và phân công công việc
        1.1.3. Theo dõi tiến độ và quản lý dự án

    1.2. Nghiên cứu và xác định yêu cầu
        1.2.1. Tìm hiểu tài liệu và các giải pháp hiện có
        1.2.2. Khảo sát nhu cầu và khó khăn của giáo viên
        1.2.3. Phân tích yêu cầu chức năng và phi chức năng
        1.2.4. Xác định phạm vi và yêu cầu sản phẩm

    1.3. Phân tích và thiết kế hệ thống
        1.3.1. Phân tích quy trình sử dụng hệ thống
        1.3.2. Xây dựng sơ đồ chức năng
        1.3.3. Thiết kế giao diện người dùng
        1.3.4. Thiết kế kiến trúc tổng thể hệ thống

    1.4. Xây dựng nền tảng Web tích hợp AI
        1.4.1. Xây dựng giao diện Web
        1.4.2. Xây dựng xử lý phía máy chủ
        1.4.3. Tích hợp chức năng AI hỗ trợ soạn kế hoạch bài dạy
        1.4.4. Tích hợp chức năng AI hỗ trợ xây dựng nội dung bài giảng
        1.4.5. Tích hợp chức năng AI gợi ý hoạt động chuyên môn
        1.4.6. Hoàn thiện bản mẫu Web

    1.5. Kiểm thử và đánh giá
        1.5.1. Xây dựng bộ trường hợp kiểm thử
        1.5.2. Kiểm thử các chức năng chính
        1.5.3. Đánh giá kết quả đầu ra của AI
        1.5.4. Ghi nhận lỗi và đề xuất cải tiến

    1.6. Hoàn thiện và bàn giao dự án
        1.6.1. Hoàn thiện tài liệu dự án
        1.6.2. Tổng hợp kết quả kiểm thử và đánh giá
        1.6.3. Chuẩn bị báo cáo và hướng dẫn sử dụng
        1.6.4. Chuẩn bị nội dung trình bày và demo
        1.6.5. Bàn giao sản phẩm và tài liệu
```

## 3. Từ điển WBS (WBS Dictionary)

| Mã WBS | Tên gói công việc | Mô tả công việc | Đầu ra dự kiến |
|---|---|---|---|
| 1.1.1 | Xác định mục tiêu và các bên liên quan | Xác định mục tiêu, đối tượng sử dụng và các bên liên quan của dự án. | Tài liệu mục tiêu và danh sách bên liên quan |
| 1.1.2 | Lập kế hoạch và phân công công việc | Xây dựng kế hoạch thực hiện, phân chia nhiệm vụ cho các thành viên. | Kế hoạch và bảng phân công |
| 1.1.3 | Theo dõi tiến độ và quản lý dự án | Theo dõi tiến độ, ghi nhận vấn đề và phối hợp xử lý công việc. | Báo cáo tiến độ dự án |
| 1.2.1 | Tìm hiểu tài liệu và giải pháp hiện có | Thu thập tài liệu, nghiên cứu các công cụ hỗ trợ giáo viên và ứng dụng AI. | Tài liệu nghiên cứu |
| 1.2.2 | Khảo sát nhu cầu giáo viên | Tìm hiểu khó khăn và nhu cầu của giáo viên trong quá trình chuẩn bị bài dạy. | Kết quả khảo sát hoặc phỏng vấn |
| 1.2.3 | Phân tích yêu cầu | Phân tích các yêu cầu chức năng và phi chức năng của nền tảng. | Tài liệu yêu cầu hệ thống |
| 1.2.4 | Xác định phạm vi và yêu cầu sản phẩm | Tổng hợp và thống nhất các nội dung nằm trong và ngoài phạm vi dự án. | Tài liệu phạm vi dự án |
| 1.3.1 | Phân tích quy trình sử dụng | Xác định các bước người dùng nhập thông tin, nhận kết quả AI và chỉnh sửa nội dung. | Mô tả quy trình sử dụng |
| 1.3.2 | Xây dựng sơ đồ chức năng | Xác định và biểu diễn các chức năng chính của hệ thống. | Sơ đồ chức năng |
| 1.3.3 | Thiết kế giao diện | Xây dựng bố cục và giao diện cho các màn hình chính. | Bản thiết kế giao diện |
| 1.3.4 | Thiết kế kiến trúc hệ thống | Xác định cấu trúc tổng thể và cách kết nối các thành phần hệ thống. | Tài liệu thiết kế kiến trúc |
| 1.4.1 | Xây dựng giao diện Web | Xây dựng các màn hình để giáo viên nhập thông tin và xem kết quả. | Giao diện Web |
| 1.4.2 | Xử lý phía máy chủ | Xây dựng phần xử lý dữ liệu và kết nối giữa giao diện với chức năng AI nếu thuộc phạm vi được duyệt. | Thành phần xử lý phía máy chủ |
| 1.4.3 | AI hỗ trợ soạn kế hoạch bài dạy | Xây dựng chức năng tạo bản nháp kế hoạch bài dạy dựa trên thông tin đầu vào. | Bản nháp kế hoạch bài dạy |
| 1.4.4 | AI hỗ trợ xây dựng bài giảng | Xây dựng chức năng gợi ý dàn ý và nội dung bài giảng. | Dàn ý hoặc nội dung bài giảng |
| 1.4.5 | AI gợi ý hoạt động chuyên môn | Xây dựng chức năng đề xuất ý tưởng hoạt động chuyên môn cho giáo viên. | Danh sách ý tưởng hoạt động |
| 1.4.6 | Hoàn thiện bản mẫu Web | Tích hợp và rà soát các chức năng trong bản mẫu. | Bản mẫu Web tích hợp AI |
| 1.5.1 | Xây dựng bộ kiểm thử | Xác định dữ liệu đầu vào và các trường hợp cần kiểm tra. | Danh sách trường hợp kiểm thử |
| 1.5.2 | Kiểm thử chức năng | Kiểm tra hoạt động của các chức năng chính trên nền tảng. | Kết quả kiểm thử chức năng |
| 1.5.3 | Đánh giá kết quả AI | Đánh giá mức độ phù hợp, tính hữu ích và khả năng chỉnh sửa của nội dung AI tạo ra. | Báo cáo đánh giá kết quả AI |
| 1.5.4 | Ghi nhận lỗi và cải tiến | Tổng hợp lỗi, hạn chế và đề xuất điều chỉnh. | Danh sách lỗi và đề xuất cải tiến |
| 1.6.1 | Hoàn thiện tài liệu dự án | Rà soát và hoàn thiện các tài liệu quản lý dự án. | Bộ tài liệu dự án |
| 1.6.2 | Tổng hợp kết quả đánh giá | Tổng hợp kết quả kiểm thử và đánh giá sản phẩm. | Báo cáo tổng hợp |
| 1.6.3 | Chuẩn bị báo cáo và hướng dẫn | Xây dựng báo cáo cuối kỳ và tài liệu hướng dẫn sử dụng. | Báo cáo và hướng dẫn sử dụng |
| 1.6.4 | Chuẩn bị demo | Chuẩn bị dữ liệu, kịch bản và nội dung trình diễn sản phẩm. | Kịch bản demo |
| 1.6.5 | Bàn giao dự án | Tổng hợp và bàn giao sản phẩm cùng các tài liệu liên quan. | Sản phẩm và bộ tài liệu bàn giao |

## 4. Đối chiếu sản phẩm bàn giao với WBS

Mã sản phẩm và tiêu chí dưới đây đồng bộ với `02_tuyen_bo_pham_vi.md`.

| Deliverable | Các gói WBS liên quan | Đầu ra/điểm kiểm tra |
|---|---|---|
| **D1 – Hồ sơ xác định phạm vi** | `1.1.1`–`1.1.3`, `1.2.4`, `1.6.1` | Bộ 5 tài liệu TASK01 và danh sách nhóm; nội dung nhất quán. |
| **D2 – Hồ sơ nghiên cứu và yêu cầu** | `1.2.1`–`1.2.3` | Nguồn tham khảo, kết quả thu thập ý kiến (nếu có), danh sách yêu cầu ưu tiên. |
| **D3 – Hồ sơ quản lý dự án** | `1.1.2`–`1.1.3`, `1.6.1`–`1.6.2` | Kế hoạch, phân công, theo dõi tiến độ và rủi ro theo yêu cầu học phần. |
| **D4 – Tài liệu thiết kế** | `1.3.1`–`1.3.4` | Quy trình, sơ đồ chức năng, giao diện và kiến trúc dự kiến cho ba luồng. |
| **D5 – Prototype Web tích hợp AI** | `1.4.1`–`1.4.6` | Demo ba luồng: soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn. |
| **D6 – Tài liệu kiểm tra và đánh giá** | `1.5.1`–`1.5.4`, `1.6.2` | Bộ tình huống, kết quả đạt/chưa đạt, lỗi và giới hạn được ghi nhận. |
| **D7 – Báo cáo, hướng dẫn và demo** | `1.6.3`–`1.6.5` | Báo cáo, hướng dẫn và nội dung trình bày/demo theo tiêu chí `02`. |

### 4.1. Liên kết các luồng chức năng cốt lõi

| Luồng | Gói WBS xây dựng | Kiểm thử/đánh giá |
|---|---|---|
| Kế hoạch bài dạy | `1.4.3` | `1.5.2`–`1.5.3` |
| Nội dung bài giảng | `1.4.4` | `1.5.2`–`1.5.3` |
| Hoạt động chuyên môn | `1.4.5` | `1.5.2`–`1.5.3` |
| Tích hợp, rà soát và bản mẫu chung | `1.4.1`, `1.4.2`, `1.4.6` | `1.5.1`–`1.5.4` |

## 5. Tiêu chí hoàn thành WBS

- Các công việc chính của dự án được phân chia thành các giai đoạn rõ ràng.
- Mỗi gói công việc có mã WBS riêng.
- Mỗi gói công việc có mô tả và đầu ra dự kiến.
- Các công việc được sắp xếp theo trình tự từ khởi tạo đến bàn giao.
- Các sản phẩm bàn giao được liên kết với các nhóm công việc tương ứng.
- Nội dung WBS được đối chiếu với tài liệu phạm vi dự án trước khi thống nhất chính thức.

## 6. Giả định và lưu ý

- Dự án hướng đến xây dựng bản mẫu nền tảng Web tích hợp AI phục vụ mục đích nghiên cứu, minh họa và đánh giá trong khuôn khổ học phần.
- AI tạo nội dung dự thảo và gợi ý; giáo viên là người xem xét, chỉnh sửa và quyết định sử dụng.
- Ba nhóm chức năng chính gồm: hỗ trợ soạn kế hoạch bài dạy, hỗ trợ xây dựng nội dung bài giảng và gợi ý hoạt động chuyên môn.
- Thông tin đầu vào có thể gồm môn học, khối lớp, chủ đề, mục tiêu bài học và thời lượng.
- Công nghệ và phương án triển khai cụ thể sẽ được xác định trong giai đoạn phân tích, thiết kế và theo phạm vi được nhóm thống nhất.
- WBS này là bản dự thảo, cần được rà soát và điều chỉnh sau khi tài liệu tuyên bố phạm vi dự án được hoàn thiện và thống nhất.

---

**Người phụ trách xây dựng WBS:** Dương Việt Anh – Tech Lead  
**Trạng thái:** Bản phân rã phục vụ TASK01; cần được rà soát cùng tuyên bố phạm vi và RACI trước khi chốt baseline.
