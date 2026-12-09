# 02. Bảng ước lượng PERT theo WBS cấp 3

> **Người phụ trách:** Nguyễn Hải Nam (BA) – khung mẫu; từng người có tên ở cột R phải tự ước lượng phần việc mình đảm nhận. Các giá trị để trống là chủ ý, chưa phải số liệu đã được thành viên xác nhận.

## 1. Hướng dẫn điền

- Ước lượng **person-hours** cho toàn bộ effort thực tế của gói, gồm người thực hiện và phần phối hợp/review; không đếm trùng giờ giữa các thành viên.
- Điền ba điểm: `O` (thuận lợi), `M` (khả dĩ nhất), `P` (có trở ngại), bảo đảm `O ≤ M ≤ P`.
- Tính `E = (O + 4 × M + P) / 6`; `sigma = (P − O) / 6`. Ghi rõ Basis of Estimates: khối lượng, số đầu ra, giả định, dữ liệu/bài tập làm căn cứ.
- Nếu có nhiều người `R`, mỗi người thống nhất phần giờ của mình rồi cộng thành effort gói; ghi tên người tổng hợp.
- Ghép từng mã WBS cấp 3 với đúng một GitHub Issue Task02. Không tự tạo Issue ID, Estimate hoặc ngày lịch khi chưa đối chiếu Project thật.

## 2. Bảng PERT cho toàn bộ WBS cấp 3

| WBS | Công việc | Thành viên R theo RACI | O (giờ) | M (giờ) | P (giờ) | E (giờ) | sigma | Basis of Estimates / rủi ro / người ước lượng | GitHub Issue ID/title |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| `1.1.1` | Xác định mục tiêu và các bên liên quan | Nguyễn Hải Nam |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.1.2` | Lập kế hoạch và phân công công việc | Nguyễn Thị Thu Hoài |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.1.3` | Theo dõi tiến độ và quản lý dự án | Nguyễn Thị Thu Hoài |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.2.1` | Tìm hiểu tài liệu và giải pháp hiện có | Nguyễn Hải Nam |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.2.2` | Khảo sát nhu cầu giáo viên | Nguyễn Hải Nam |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.2.3` | Phân tích yêu cầu | Nguyễn Hải Nam |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.2.4` | Xác định phạm vi và yêu cầu sản phẩm | Nguyễn Hải Nam |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.3.1` | Phân tích quy trình sử dụng | Nguyễn Hải Nam |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.3.2` | Xây dựng sơ đồ chức năng | Nguyễn Hải Nam |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.3.3` | Thiết kế giao diện | Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.3.4` | Thiết kế kiến trúc hệ thống | Dương Việt Anh |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.4.1` | Xây dựng giao diện Web | Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.4.2` | Xử lý phía máy chủ | Dương Việt Anh, Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.4.3` | AI hỗ trợ soạn kế hoạch bài dạy | Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.4.4` | AI hỗ trợ xây dựng bài giảng | Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.4.5` | AI gợi ý hoạt động chuyên môn | Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.4.6` | Hoàn thiện bản mẫu Web | Dương Việt Anh, Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.5.1` | Xây dựng bộ kiểm thử | Nguyễn Cẩm Vân |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.5.2` | Kiểm thử chức năng | Nguyễn Cẩm Vân, Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.5.3` | Đánh giá kết quả AI | Nguyễn Cẩm Vân, Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.5.4` | Ghi nhận lỗi và cải tiến | Dương Việt Anh, Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.6.1` | Hoàn thiện tài liệu dự án | Nguyễn Hải Nam, Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.6.2` | Tổng hợp kết quả đánh giá | Nguyễn Cẩm Vân, Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.6.3` | Chuẩn bị báo cáo và hướng dẫn | Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.6.4` | Chuẩn bị demo | Dương Việt Anh, Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |
| `1.6.5` | Bàn giao dự án | Nguyễn Thị Thu Hoài, Nguyễn Lê Anh Vũ |  |  |  |  |  | [Người phụ trách ghi căn cứ và tên người ước lượng] | [Đối chiếu Task02] |

## 3. Tổng hợp Bottom-Up

| Hạng mục WBS cấp 2 | Tổng E từ các gói con (giờ) | Ghi chú/Issue Milestone |
|---|---:|---|
| `1.1` – Khởi tạo và quản lý dự án |  | [Cộng E các gói cấp 3] |
| `1.2` – Nghiên cứu và xác định yêu cầu |  | [Cộng E các gói cấp 3] |
| `1.3` – Phân tích và thiết kế hệ thống |  | [Cộng E các gói cấp 3] |
| `1.4` – Xây dựng nền tảng Web tích hợp AI |  | [Cộng E các gói cấp 3] |
| `1.5` – Kiểm thử và đánh giá |  | [Cộng E các gói cấp 3] |
| `1.6` – Hoàn thiện và bàn giao dự án |  | [Cộng E các gói cấp 3] |

| **Tổng E dự án** |  | [Cộng các hạng mục cấp 2] |
| **Dự phòng rủi ro (10%–20% E)** |  | [Ghi tỷ lệ được nhóm thống nhất và phép tính] |
| **Tổng effort gồm dự phòng** |  | [Tổng E + contingency reserve] |

## 4. Công việc ẩn cần gắn với gói WBS

Ghi effort cho các công việc này trong gói WBS liên quan để tránh bỏ sót hoặc cộng hai lần.

| Công việc ẩn | Gói WBS nhận effort | Giờ/PERT đã tính? | Căn cứ / ghi chú |
|---|---|---|---|
| Họp định kỳ và cập nhật tiến độ | `1.1.3` | [ ] | [Số họp × thời lượng × người tham dự] |
| Thu thập/làm sạch tài liệu và dữ liệu khảo sát | `1.2.1`–`1.2.2` | [ ] | [Nguồn, số phản hồi, thời lượng xử lý] |
| Tích hợp hệ thống | `1.4.2`, `1.4.6` | [ ] | [Các giao diện/thành phần tích hợp] |
| Kiểm thử, sửa lỗi và hồi quy | `1.5.1`–`1.5.4` | [ ] | [Số test, lượt sửa/hồi quy] |
| Báo cáo và chuẩn bị slide/rehearsal | `1.6.3`–`1.6.4` | [ ] | [Số đầu ra và lần diễn tập] |

## 5. Đồng bộ dự kiến với GitHub Projects

| WBS/Issue | Estimate E (giờ) | Start Date | Target Date | Đã đối chiếu Issue ID và cập nhật chưa? | Minh chứng |
|---|---:|---|---|---|---|
| `1.1.1` – Xác định mục tiêu và các bên liên quan |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.1.2` – Lập kế hoạch và phân công công việc |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.1.3` – Theo dõi tiến độ và quản lý dự án |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.2.1` – Tìm hiểu tài liệu và giải pháp hiện có |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.2.2` – Khảo sát nhu cầu giáo viên |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.2.3` – Phân tích yêu cầu |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.2.4` – Xác định phạm vi và yêu cầu sản phẩm |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.3.1` – Phân tích quy trình sử dụng |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.3.2` – Xây dựng sơ đồ chức năng |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.3.3` – Thiết kế giao diện |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.3.4` – Thiết kế kiến trúc hệ thống |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.4.1` – Xây dựng giao diện Web |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.4.2` – Xử lý phía máy chủ |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.4.3` – AI hỗ trợ soạn kế hoạch bài dạy |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.4.4` – AI hỗ trợ xây dựng bài giảng |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.4.5` – AI gợi ý hoạt động chuyên môn |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.4.6` – Hoàn thiện bản mẫu Web |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.5.1` – Xây dựng bộ kiểm thử |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.5.2` – Kiểm thử chức năng |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.5.3` – Đánh giá kết quả AI |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.5.4` – Ghi nhận lỗi và cải tiến |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.6.1` – Hoàn thiện tài liệu dự án |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.6.2` – Tổng hợp kết quả đánh giá |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.6.3` – Chuẩn bị báo cáo và hướng dẫn |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.6.4` – Chuẩn bị demo |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |
| `1.6.5` – Bàn giao dự án |  |  |  | [ ] | [Link/ảnh hoặc ghi rõ chưa cập nhật] |

> Start/Target Date phải là ngày lịch dựa trên lịch học phần và milestone đã xác nhận. Nếu Task02 hoặc quyền cập nhật Project chưa có, ghi “chờ đối chiếu”, không tự điền ngày giả định.
