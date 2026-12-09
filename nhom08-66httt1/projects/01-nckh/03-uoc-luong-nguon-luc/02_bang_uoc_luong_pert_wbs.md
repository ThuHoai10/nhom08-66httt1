# 02. Bảng ước lượng PERT theo WBS cấp 3

> **Trạng thái:** Ước lượng lập từ WBS Task01 để làm baseline dự thảo. Task02/GitHub Issues chưa có trong workspace nên mã Issue và ngày lịch còn chờ đối chiếu; các tuần dưới đây là tuần tương đối kể từ ngày khởi động được nhóm xác nhận. Đơn vị là person-hours.

Công thức: `E = (O + 4M + P) / 6`; `sigma = (P - O) / 6`. E là tổng giờ công của gói (bao gồm phần phối hợp/review); cột RACI liệt kê người chịu trách nhiệm thực hiện trong ma trận hiện tại. Basis là giả định ước lượng cần cập nhật khi có thiết kế/Issue cụ thể.

| WBS | Công việc cấp 3 | R theo Task01 | O | M | P | E (giờ) | sigma | Cơ sở ước lượng / rủi ro | Tuần dự kiến | GitHub Issue |
|---|---|---|---:|---:|---:|---:|---:|---|---|---|
| `1.1.1` | Xác định mục tiêu và các bên liên quan | Nguyễn Hải Nam | 2 | 3 | 4 | 3.00 | 0.33 | Mục tiêu, stakeholder và baseline Task01. | W1 | Chờ Task02 |
| `1.1.2` | Lập kế hoạch và phân công công việc | Nguyễn Thị Thu Hoài | 2 | 4 | 6 | 4.00 | 0.67 | Kế hoạch khởi động, phân công, thiết lập Issues/Milestones. | W1 | Chờ Task02 |
| `1.1.3` | Theo dõi tiến độ và quản lý dự án | Nguyễn Thị Thu Hoài | 4 | 6 | 10 | 6.33 | 1.00 | Họp định kỳ, theo dõi và phối hợp trong 10 tuần. | W1–W10 | Chờ Task02 |
| `1.2.1` | Tìm hiểu tài liệu và giải pháp hiện có | Nguyễn Hải Nam | 4 | 6 | 10 | 6.33 | 1.00 | Tối thiểu 5 nguồn; đọc và tổng hợp nguồn liên quan. | W1–W2 | Chờ Task02 |
| `1.2.2` | Khảo sát nhu cầu giáo viên | Nguyễn Hải Nam | 4 | 6 | 12 | 6.67 | 1.33 | Chuẩn bị câu hỏi và tiếp cận tối thiểu 3 giáo viên; làm sạch ghi chú. | W2–W3 | Chờ Task02 |
| `1.2.3` | Phân tích yêu cầu | Nguyễn Hải Nam | 4 | 6 | 10 | 6.33 | 1.00 | Phân tích chức năng/phi chức năng và ưu tiên. | W3–W4 | Chờ Task02 |
| `1.2.4` | Xác định phạm vi và yêu cầu sản phẩm | Nguyễn Hải Nam | 2 | 4 | 6 | 4.00 | 0.67 | Chốt ranh giới, giả định và nghiệm thu. | W4 | Chờ Task02 |
| `1.3.1` | Phân tích quy trình sử dụng | Nguyễn Hải Nam | 3 | 5 | 8 | 5.17 | 0.83 | Mô tả ba luồng người dùng và các trạng thái. | W4 | Chờ Task02 |
| `1.3.2` | Xây dựng sơ đồ chức năng | Nguyễn Hải Nam | 2 | 4 | 6 | 4.00 | 0.67 | Sơ đồ chức năng theo yêu cầu đã ưu tiên. | W4–W5 | Chờ Task02 |
| `1.3.3` | Thiết kế giao diện | Nguyễn Lê Anh Vũ | 4 | 7 | 12 | 7.33 | 1.33 | Wireframe các màn hình nhập, xem và sửa bản nháp. | W4–W5 | Chờ Task02 |
| `1.3.4` | Thiết kế kiến trúc hệ thống | Dương Việt Anh | 4 | 6 | 10 | 6.33 | 1.00 | Kiến trúc prototype và điểm nối AI, chưa khóa vendor. | W5 | Chờ Task02 |
| `1.4.1` | Xây dựng giao diện Web | Nguyễn Lê Anh Vũ | 8 | 12 | 18 | 12.33 | 1.67 | Giao diện prototype responsive, ba luồng. **Rủi ro cao** | W5–W7 | Chờ Task02 |
| `1.4.2` | Xử lý phía máy chủ | Dương Việt Anh, Nguyễn Lê Anh Vũ | 8 | 12 | 20 | 12.67 | 2.00 | Backend/API mẫu, lưu trữ và xử lý lỗi. **Rủi ro cao** | W5–W7 | Chờ Task02 |
| `1.4.3` | AI hỗ trợ soạn kế hoạch bài dạy | Nguyễn Lê Anh Vũ | 6 | 10 | 16 | 10.33 | 1.67 | Prompt/luồng bản nháp kế hoạch bài dạy. **Rủi ro cao** | W6–W8 | Chờ Task02 |
| `1.4.4` | AI hỗ trợ xây dựng bài giảng | Nguyễn Lê Anh Vũ | 6 | 9 | 15 | 9.50 | 1.50 | Prompt/luồng dàn ý, nội dung bài giảng. **Rủi ro cao** | W6–W8 | Chờ Task02 |
| `1.4.5` | AI gợi ý hoạt động chuyên môn | Nguyễn Lê Anh Vũ | 6 | 9 | 15 | 9.50 | 1.50 | Prompt/luồng gợi ý hoạt động chuyên môn. **Rủi ro cao** | W6–W8 | Chờ Task02 |
| `1.4.6` | Hoàn thiện bản mẫu Web | Dương Việt Anh, Nguyễn Lê Anh Vũ | 4 | 8 | 14 | 8.33 | 1.67 | Tích hợp, kiểm tra luồng end-to-end, xử lý cấu hình. **Rủi ro cao** | W7–W8 | Chờ Task02 |
| `1.5.1` | Xây dựng bộ kiểm thử | Nguyễn Cẩm Vân | 3 | 5 | 8 | 5.17 | 0.83 | Bộ test tối thiểu 10 tình huống, dữ liệu giả lập. | W7–W8 | Chờ Task02 |
| `1.5.2` | Kiểm thử chức năng | Nguyễn Cẩm Vân, Nguyễn Lê Anh Vũ | 4 | 7 | 12 | 7.33 | 1.33 | Kiểm thử chức năng, trình duyệt, lỗi biên. | W8–W9 | Chờ Task02 |
| `1.5.3` | Đánh giá kết quả AI | Nguyễn Cẩm Vân, Nguyễn Lê Anh Vũ | 4 | 7 | 14 | 7.67 | 1.67 | Đánh giá độ phù hợp, ghi nhận giới hạn nội dung AI. **Rủi ro cao** | W8–W9 | Chờ Task02 |
| `1.5.4` | Ghi nhận lỗi và cải tiến | Dương Việt Anh, Nguyễn Lê Anh Vũ | 3 | 5 | 10 | 5.50 | 1.17 | Sửa lỗi, hồi quy, ưu tiên lỗi demo. | W9 | Chờ Task02 |
| `1.6.1` | Hoàn thiện tài liệu dự án | Nguyễn Hải Nam, Nguyễn Lê Anh Vũ | 4 | 6 | 10 | 6.33 | 1.00 | Rà soát và đồng bộ hồ sơ quản lý dự án. | W1–W10 | Chờ Task02 |
| `1.6.2` | Tổng hợp kết quả đánh giá | Nguyễn Cẩm Vân, Nguyễn Lê Anh Vũ | 3 | 5 | 8 | 5.17 | 0.83 | Tổng hợp kiểm thử, kết quả và giới hạn. | W9 | Chờ Task02 |
| `1.6.3` | Chuẩn bị báo cáo và hướng dẫn | Nguyễn Lê Anh Vũ | 5 | 8 | 12 | 8.17 | 1.17 | Báo cáo, hướng dẫn sử dụng/chạy demo. | W9–W10 | Chờ Task02 |
| `1.6.4` | Chuẩn bị demo | Dương Việt Anh, Nguyễn Lê Anh Vũ | 3 | 5 | 8 | 5.17 | 0.83 | Soạn slide và rehearsal/demo. | W10 | Chờ Task02 |
| `1.6.5` | Bàn giao dự án | Nguyễn Thị Thu Hoài, Nguyễn Lê Anh Vũ | 2 | 4 | 6 | 4.00 | 0.67 | Bàn giao tài liệu, mã nguồn, checklist cuối. | W10 | Chờ Task02 |

## Tổng hợp Bottom-Up theo hạng mục WBS cấp 2

| WBS cấp 2 | Hạng mục | Tổng E (giờ) |
|---|---|---:|
| `1.1` | Khởi tạo và quản lý dự án | 13.33 |
| `1.2` | Nghiên cứu và xác định yêu cầu | 23.33 |
| `1.3` | Phân tích và thiết kế hệ thống | 22.83 |
| `1.4` | Xây dựng nền tảng Web tích hợp AI | 62.67 |
| `1.5` | Kiểm thử và đánh giá | 25.67 |
| `1.6` | Hoàn thiện và bàn giao dự án | 28.83 |
| **Tổng nỗ lực kỳ vọng E** | 26 gói WBS cấp 3 | **176.67** |
| **Dự phòng rủi ro (15% E)** | Tách riêng, chỉ sử dụng khi rủi ro xảy ra | **26.50** |
| **Tổng kế hoạch có dự phòng** | E + dự phòng | **203.17** |

Độ lệch chuẩn tổng hợp theo giả định độc lập giữa các gói: `sqrt(sum(sigma_i^2)) = 6.11 giờ`. Đây là chỉ báo kế hoạch, không thay thế đánh giá rủi ro từng gói. Tổng `E` tính trên số chưa làm tròn; cộng các ô hiển thị 2 chữ số có thể lệch 0.01 giờ.

## Công việc ẩn được bao gồm trong ước lượng

| Công việc thường bị bỏ quên | Đã tính trong gói WBS | Basis |
|---|---|---|
| Họp nhóm định kỳ, cập nhật Issue và phối hợp | `1.1.3` | 10 tuần, khoảng 1 giờ/tuần toàn nhóm + ghi nhận tiến độ; phân bổ giờ công thành viên trong mục đánh giá. |
| Tìm nguồn, thu thập và làm sạch ghi chú khảo sát | `1.2.1`, `1.2.2` | 5 nguồn và tối thiểu 3 phản hồi mục tiêu; chưa khẳng định đã thu thập. |
| Chuẩn bị dữ liệu demo/test | `1.5.1` | Dữ liệu giả lập, không dùng dữ liệu cá nhân học sinh. |
| Tích hợp hệ thống và cấu hình | `1.4.2`, `1.4.6` | Một luồng tích hợp prototype, có thời gian xử lý lỗi cấu hình. |
| Kiểm thử, sửa lỗi và hồi quy | `1.5.2`–`1.5.4` | Tối thiểu 10 tình huống và một lượt sửa/hồi quy các lỗi ưu tiên. |
| Báo cáo, slide và rehearsal | `1.6.3`, `1.6.4` | Một bản báo cáo/hướng dẫn và một lần chạy thử demo. |

## Quy đổi sang GitHub Projects Task02

Mỗi mã WBS cấp 3 ghép 1–1 với Issue có cùng mã/tiêu đề. Đặt `Estimate = E` theo đơn vị giờ nếu trường Project cho phép; nếu trường đang dùng đơn vị khác, thống nhất quy đổi trước khi nhập. Ngày chỉ được nhập sau khi biết ngày bắt đầu thực tế. Hiện chưa có thư mục `02-github-projects/`, nên bảng này chưa chứng minh cập nhật trực tiếp lên GitHub.

| WBS/Issue title | Estimate E (giờ) | Start Date dự kiến | Target Date dự kiến | Trạng thái đồng bộ |
|---|---:|---|---|---|
| `1.1.1` – Xác định mục tiêu và các bên liên quan | 3.00 | W1 (tuần tương đối) | W2 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.1.2` – Lập kế hoạch và phân công công việc | 4.00 | W1 (tuần tương đối) | W2 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.1.3` – Theo dõi tiến độ và quản lý dự án | 6.33 | W1 (tuần tương đối) | W2 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.2.1` – Tìm hiểu tài liệu và giải pháp hiện có | 6.33 | W2 (tuần tương đối) | W4 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.2.2` – Khảo sát nhu cầu giáo viên | 6.67 | W2 (tuần tương đối) | W4 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.2.3` – Phân tích yêu cầu | 6.33 | W2 (tuần tương đối) | W4 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.2.4` – Xác định phạm vi và yêu cầu sản phẩm | 4.00 | W2 (tuần tương đối) | W4 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.3.1` – Phân tích quy trình sử dụng | 5.17 | W4 (tuần tương đối) | W5 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.3.2` – Xây dựng sơ đồ chức năng | 4.00 | W4 (tuần tương đối) | W5 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.3.3` – Thiết kế giao diện | 7.33 | W4 (tuần tương đối) | W5 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.3.4` – Thiết kế kiến trúc hệ thống | 6.33 | W4 (tuần tương đối) | W5 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.4.1` – Xây dựng giao diện Web | 12.33 | W5 (tuần tương đối) | W8 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.4.2` – Xử lý phía máy chủ | 12.67 | W5 (tuần tương đối) | W8 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.4.3` – AI hỗ trợ soạn kế hoạch bài dạy | 10.33 | W5 (tuần tương đối) | W8 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.4.4` – AI hỗ trợ xây dựng bài giảng | 9.50 | W5 (tuần tương đối) | W8 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.4.5` – AI gợi ý hoạt động chuyên môn | 9.50 | W5 (tuần tương đối) | W8 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.4.6` – Hoàn thiện bản mẫu Web | 8.33 | W5 (tuần tương đối) | W8 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.5.1` – Xây dựng bộ kiểm thử | 5.17 | W8 (tuần tương đối) | W9 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.5.2` – Kiểm thử chức năng | 7.33 | W8 (tuần tương đối) | W9 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.5.3` – Đánh giá kết quả AI | 7.67 | W8 (tuần tương đối) | W9 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.5.4` – Ghi nhận lỗi và cải tiến | 5.50 | W8 (tuần tương đối) | W9 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.6.1` – Hoàn thiện tài liệu dự án | 6.33 | W9 (tuần tương đối) | W10 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.6.2` – Tổng hợp kết quả đánh giá | 5.17 | W9 (tuần tương đối) | W10 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.6.3` – Chuẩn bị báo cáo và hướng dẫn | 8.17 | W9 (tuần tương đối) | W10 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.6.4` – Chuẩn bị demo | 5.17 | W9 (tuần tương đối) | W10 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
| `1.6.5` – Bàn giao dự án | 4.00 | W9 (tuần tương đối) | W10 (tuần tương đối) | Chưa cập nhật; chờ Task02/Issue ID và lịch thực tế |
