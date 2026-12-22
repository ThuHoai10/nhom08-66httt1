# 01. Quan hệ phụ thuộc và quy đổi thời lượng

**Nhóm/lớp:** `nhom08-66httt1`<br>
**Đề tài:** Nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn.<br>
**Kho fork:** https://github.com/ThuHoai10/nhom08-66httt1<br>
**Nhánh:** `nhom08-66httt1`<br>
**GitHub Project:** https://github.com/users/ThuHoai10/projects/4<br>
**Ngày 0:** 23/11/2026<br>
**Mốc mục tiêu theo TH03:** 02/01/2027 (40 ngày lịch sau Ngày 0).

## 1. Quy ước lịch và nguồn lực

Giữ đủ 26 WBS cấp 3 In-Scope và các giá trị PERT TH03. Công suất trước Focus Factor là 14,6 giờ/người/tuần; sau Focus Factor 0,75, mỗi thành viên có 10,95 giờ tập trung/tuần. Duration tính theo `ceil(E / tổng giờ tập trung/tuần của những người trực tiếp làm gói × 7)`, làm tròn lên ngày lịch. Không chia E cho 8 giờ/ngày.

Đã đưa hỗ trợ TH03 vào mô hình: Nam cùng làm `1.3.3–1.3.4` (#15–#16); Vân cùng làm `1.4.2–1.4.7` (#18–#23); Hoài hỗ trợ `1.5.4` (#28). Với `1.1.7` (#8), cả năm người dự họp; E còn gồm phần lập kế hoạch/backlog do Hoài làm, nên duration dùng capacity của Hoài để tránh giả định cả năm người làm toàn bộ gói. Các hỗ trợ khác được tính là đồng thực hiện theo phương án TH03; nếu nhóm chưa cập nhật RACI/Issue tương ứng thì đây vẫn là giả định lịch, chưa phải thay đổi đã đồng bộ trên GitHub.

| Quy ước | Giá trị |
|---|---:|
| Giờ khả dụng tập trung mỗi người | 10,95 giờ/tuần | 14,6 × Focus Factor 0,75 |
| Tuần thi | 21–27/12/2026 | Đã nằm trong bình quân Capacity TH03; chưa có lịch giờ theo từng ngày |
| Ngày 0 | 23/11/2026 | Mốc lịch kế hoạch |
| Mục tiêu | 02/01/2027 | 40 ngày lịch từ Ngày 0 |

## 2. PDM và quy đổi E → D cho 26 WBS cấp 3

Các quan hệ hiện dùng FS, lag 0. Cạnh biểu thị đầu ra cần có trước khi bắt đầu gói sau. Không thêm SS/FF/SF hoặc lead/lag khi chưa có căn cứ bàn giao từng phần.

| WBS | Issue | Gói công việc | R | Người trực tiếp | E (h) | Quỹ giờ tập trung/tuần | D (ngày) | Tiền nhiệm | Lý do phụ thuộc |
|---|---:|---|---|---|---:|---:|---:|---|---|
| `1.1.1` | [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) | Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ | 3,2 | 10,95 | 3 | — (khởi đầu) | Điểm bắt đầu: kiểm tra kho và chuẩn Git mở các việc quản trị. |
| `1.1.2` | [#2](https://github.com/ThuHoai10/nhom08-66httt1/issues/2) | Chốt bối cảnh, mục tiêu SMART và các bên liên quan | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | 8,3 | 10,95 | 6 | `1.1.1` FS+0d | Cần kho và thông tin nhóm đã kiểm tra để chốt bối cảnh. |
| `1.1.3` | [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6) | Lập tuyên bố phạm vi ba luồng AI và tiêu chí nghiệm thu | Nguyễn Hải Nam | Nguyễn Hải Nam | 9,2 | 10,95 | 6 | `1.1.2` FS+0d | Phạm vi dựa trên bối cảnh, mục tiêu và stakeholder. |
| `1.1.4` | [#5](https://github.com/ThuHoai10/nhom08-66httt1/issues/5) | Phân rã WBS ba cấp và lập từ điển cho 26 gói công việc | Dương Việt Anh | Dương Việt Anh | 12,3 | 10,95 | 8 | `1.1.3` FS+0d | WBS phân rã phạm vi và tiêu chí nghiệm thu đã chốt. |
| `1.1.5` | [#3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3) | Lập RACI cho 26 gói và quy tắc kiểm soát phạm vi | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 8,2 | 10,95 | 6 | `1.1.4` FS+0d | RACI cần danh sách WBS cấp cuối ổn định. |
| `1.1.6` | [#7](https://github.com/ThuHoai10/nhom08-66httt1/issues/7) | Thiết lập quy trình Change Request và sổ theo dõi thay đổi | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ | 8,2 | 10,95 | 6 | `1.1.5` FS+0d | Quy trình CR cần phạm vi, mã WBS và vai trò RACI. |
| `1.1.7` | [#8](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) | Lập kế hoạch mốc, phân công, rủi ro và backlog dự án | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | 33 | 10,95 | 22 | `1.1.5` FS+0d | Backlog/mốc/phân công cần WBS và RACI; 5 người dự các buổi lập kế hoạch. |
| `1.2.1` | [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9) | Tổng hợp tài liệu nghiên cứu và giải pháp AI hỗ trợ giáo viên | Nguyễn Hải Nam | Nguyễn Hải Nam | 9,3 | 10,95 | 6 | `1.1.3` FS+0d | Nghiên cứu theo vấn đề và phạm vi đã xác định. |
| `1.2.2` | [#10](https://github.com/ThuHoai10/nhom08-66httt1/issues/10) | Khảo sát nhu cầu và khó khăn của giáo viên phổ thông | Nguyễn Hải Nam | Nguyễn Hải Nam | 12,7 | 10,95 | 9 | `1.1.2` FS+0d | Câu hỏi khảo sát cần bối cảnh, mục tiêu và đối tượng. |
| `1.2.3` | [#11](https://github.com/ThuHoai10/nhom08-66httt1/issues/11) | Đặc tả yêu cầu chức năng và phi chức năng có truy vết | Nguyễn Hải Nam | Nguyễn Hải Nam | 12,3 | 10,95 | 8 | `1.2.1` FS+0d, `1.2.2` FS+0d | Đặc tả cần kết quả nghiên cứu và khảo sát. |
| `1.2.4` | [#12](https://github.com/ThuHoai10/nhom08-66httt1/issues/12) | Chốt yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên | Nguyễn Hải Nam | Nguyễn Hải Nam | 6,3 | 10,95 | 5 | `1.2.3` FS+0d | Chốt dữ liệu theo yêu cầu truy vết. |
| `1.3.1` | [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động | Nguyễn Hải Nam | Nguyễn Hải Nam | 7,3 | 10,95 | 5 | `1.2.4` FS+0d | Luồng bám yêu cầu và ranh giới dữ liệu. |
| `1.3.2` | [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | Thiết kế wireframe responsive cho màn hình nhập và kết quả AI | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ | 12,3 | 10,95 | 8 | `1.2.4` FS+0d | Wireframe cần đầu vào, đầu ra và thao tác đã xác định. |
| `1.3.3` | [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | Lập sơ đồ chức năng và mô hình dữ liệu/luồng xử lý | Dương Việt Anh | Dương Việt Anh + 1 người hỗ trợ | 10,2 | 21,9 | 4 | `1.2.4` FS+0d | Sơ đồ chức năng/dữ liệu dựa trên yêu cầu truy vết. |
| `1.3.4` | [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | Đề xuất và xác nhận kiến trúc Web, tích hợp AI và công nghệ | Dương Việt Anh | Dương Việt Anh + 1 người hỗ trợ | 10,3 | 21,9 | 4 | `1.3.3` FS+0d | Kiến trúc cần mô hình chức năng, dữ liệu và giao tiếp. |
| `1.4.1` | [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | Dựng khung ứng dụng theo stack đã được nhóm xác nhận | Dương Việt Anh | Dương Việt Anh | 12,7 | 10,95 | 9 | `1.3.4` FS+0d | Khởi tạo code theo kiến trúc/stack đã xác nhận. |
| `1.4.2` | [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | Xây dựng giao diện nhập ngữ cảnh và hiển thị bản nháp | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + 1 người hỗ trợ | 21 | 21,9 | 7 | `1.3.2` FS+0d, `1.4.1` FS+0d | UI cần wireframe và khung ứng dụng; Vân hỗ trợ rà/test. |
| `1.4.3` | [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | Tạo bản nháp kế hoạch bài dạy từ ngữ cảnh giáo viên | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + 1 người hỗ trợ | 15,7 | 21,9 | 6 | `1.3.1` FS+0d, `1.4.2` FS+0d | Tạo bản nháp cần luồng nghiệp vụ/UI; Vân hỗ trợ kiểm tra đầu ra. |
| `1.4.4` | [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | Tạo dàn ý hoặc nội dung bản nháp bài giảng | Dương Việt Anh | Dương Việt Anh + 1 người hỗ trợ | 12,7 | 21,9 | 5 | `1.3.1` FS+0d, `1.4.2` FS+0d | Tạo bài giảng cần luồng nghiệp vụ/UI; Vân chuẩn bị kiểm thử. |
| `1.4.5` | [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | Tạo gợi ý hoạt động chuyên môn theo chủ đề và mục tiêu | Dương Việt Anh | Dương Việt Anh + 1 người hỗ trợ | 12,7 | 21,9 | 5 | `1.3.1` FS+0d, `1.4.2` FS+0d | Gợi ý hoạt động cần luồng nghiệp vụ/UI; Vân chuẩn bị kiểm thử. |
| `1.4.6` | [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | Tích hợp thao tác xem, chỉnh sửa, lưu hoặc loại bỏ bản nháp | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + 1 người hỗ trợ | 18,7 | 21,9 | 6 | `1.4.3` FS+0d, `1.4.4` FS+0d, `1.4.5` FS+0d | CRUD cần các dạng bản nháp đã tạo; Vân hỗ trợ kiểm thử. |
| `1.4.7` | [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | Tích hợp dịch vụ AI an toàn và xử lý lỗi/giới hạn API | Dương Việt Anh | Dương Việt Anh + 1 người hỗ trợ | 16,7 | 21,9 | 6 | `1.4.1` FS+0d, `1.3.4` FS+0d | Tích hợp AI cần kiến trúc/khung ứng dụng; Vân hỗ trợ kiểm tra lỗi API. |
| `1.5.1` | [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | Lập bộ kiểm thử cho ba luồng và các ca lỗi chính | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 9,3 | 10,95 | 6 | `1.4.3` FS+0d, `1.4.4` FS+0d, `1.4.5` FS+0d, `1.4.6` FS+0d, `1.4.7` FS+0d | Test plan cần các luồng tích hợp. |
| `1.5.2` | [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | Thực thi kiểm thử chức năng và lưu kết quả có minh chứng | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 12,7 | 10,95 | 9 | `1.5.1` FS+0d | Thực thi test theo test plan. |
| `1.5.3` | [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | Đánh giá chất lượng, giới hạn AI và tổng hợp cải tiến | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 10,3 | 10,95 | 7 | `1.5.2` FS+0d | Đánh giá dựa trên kết quả test. |
| `1.5.4` | [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) | Hoàn thiện báo cáo, hướng dẫn, demo và bàn giao | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + 1 người hỗ trợ | 23 | 21,9 | 8 | `1.5.3` FS+0d, `1.1.7` FS+0d | Báo cáo/demo cần kết quả đánh giá; Hoài hỗ trợ tài liệu bàn giao. |

## 3. Kiểm tra mạng

- Có 26 nút; `1.1.1` là điểm đầu, `1.5.4` là điểm cuối; không có vòng lặp và các gói đều nối vào mạng.
- Issue cũ `#4` và `#25` không thuộc 26 WBS hiện hành nên không tính vào mạng.
- Phân công hỗ trợ lấy từ phương án Resource Leveling TH03; cần đồng bộ RACI/Assignee trên Project sau khi nhóm xác nhận.

> Tổng E của các dòng PERT là **328,6 giờ**, còn tổng hợp TH03 ghi **328,5 giờ**, lệch 0,1 giờ. CPM dùng từng giá trị dòng và giữ nguyên chênh lệch để nhóm rà soát.

## 4. Kịch bản cập nhật trạng thái tại 22/12/2026

Theo ảnh Project, coi 10 gói sau là Done: `1.1.1–1.1.7`, `1.2.1`, `1.2.2`, `1.2.4`. Coi `1.2.3` (#11) là chưa làm (Ready), `1.3.1` (#13) đang In review; các WBS còn lại chưa bắt đầu. Đây là trạng thái mô phỏng từ ảnh, không phải ngày hoàn thành thực tế.

PERT E của 10 gói Done cộng lại `110,7h`; E còn lại theo các gói chưa Done là `217,9h`. Kịch bản recovery giả định `1.3.1` chỉ còn `2,0h` review/sửa, nên Demand còn lại dùng để lập sprint là `212,6h`. Cần thay giả định 2,0h bằng số giờ review còn lại nếu nhóm có số liệu khác.

> Mô hình PDM baseline hiện có cạnh `1.2.3 → 1.2.4`, trong khi ảnh cho thấy `1.2.4` Done và `1.2.3` Ready. Cần xác nhận lại cạnh này trước khi tính CPM theo trạng thái hiện tại; đề xuất cho `1.2.4` dựa trên nghiên cứu/khảo sát (`1.2.1`, `1.2.2`) và để `1.2.3` tổng hợp thêm đầu ra `1.2.4`.
