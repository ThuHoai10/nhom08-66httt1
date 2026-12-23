# 01. Quan hệ phụ thuộc và quy đổi thời lượng — baseline phục hồi

**Nhóm/lớp:** `nhom08-66httt1`
**Ngày chốt baseline phục hồi:** 23/12/2026
**Ngày mục tiêu:** 09/01/2027
**PERT đầu vào:** Task03; tổng 328,6 giờ theo các dòng (tổng hợp Task03 ghi 328,5 giờ, chênh 0,1 giờ được giữ nguyên).

## 1. Quy ước lịch và nguồn lực

Đây là lịch phục hồi từ ngày 23/12, không thay đổi PERT/Estimate. #11 và #12 được nhóm trưởng xác nhận Done; #13 đang In Review và còn 2 giờ review/sửa theo giả định đã dùng. Vì vậy Demand còn lại là **200,3 giờ**. Các WBS #1–#12 được xem là hoàn tất; ngày của chúng trong Gantt là mốc lịch sử/Project để trình bày, cần giữ ngày thực tế nếu Project đã ghi khác.

Để kiểm tra khả năng đạt 09/01, phương án này dùng **26 giờ rảnh/người/tuần × Focus Factor 0,75 × 5 người** trong 18 ngày lịch, tạo Capacity khoảng **250,7 giờ**, buffer **50,4 giờ** và utilization **79,9%**. Mức 26 giờ là giả định phục hồi dùng để dựng lịch, cần nhóm tự bảo đảm trên thực tế; không phải số liệu tự động lấy từ GitHub. Công việc được làm song song theo đội hình hỗ trợ trong file 03. Không chia Effort cho 8 giờ/ngày.

`D` trong bảng dưới là thời lượng lịch sau khi nén/fast-track theo kế hoạch nhân lực; `E` vẫn là PERT Effort. Các quan hệ dùng FS lag 0 trừ chỗ ghi SS/FF ở #24 và #28. Quan hệ song song chỉ áp dụng khi đầu ra trung gian đủ ổn định; nếu chưa có thì giữ tuần tự và mốc 09/01 không còn được bảo đảm.

| WBS | Issue | Gói công việc | R | Người trực tiếp | E (h) | Capacity lập lịch | D (ngày) | Tiền nhiệm | Lý do phụ thuộc |
|---|---:|---|---|---|---:|---:|---:|---|---|
| `1.1.1` | [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) | Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ | 3,2 | Đã Done | 3 | — (khởi đầu) | Điểm bắt đầu: kiểm tra kho và chuẩn Git mở các việc quản trị. |
| `1.1.2` | [#2](https://github.com/ThuHoai10/nhom08-66httt1/issues/2) | Chốt bối cảnh, mục tiêu SMART và các bên liên quan | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | 8,3 | Đã Done | 6 | `1.1.1` FS+0d | Cần kho và thông tin nhóm đã kiểm tra để chốt bối cảnh. |
| `1.1.3` | [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6) | Lập tuyên bố phạm vi ba luồng AI và tiêu chí nghiệm thu | Nguyễn Hải Nam | Nguyễn Hải Nam | 9,2 | Đã Done | 6 | `1.1.2` FS+0d | Phạm vi dựa trên bối cảnh, mục tiêu và stakeholder. |
| `1.1.4` | [#5](https://github.com/ThuHoai10/nhom08-66httt1/issues/5) | Phân rã WBS ba cấp và lập từ điển cho 26 gói công việc | Dương Việt Anh | Dương Việt Anh | 12,3 | Đã Done | 8 | `1.1.3` FS+0d | WBS phân rã phạm vi và tiêu chí nghiệm thu đã chốt. |
| `1.1.5` | [#3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3) | Lập RACI cho 26 gói và quy tắc kiểm soát phạm vi | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 8,2 | Đã Done | 6 | `1.1.4` FS+0d | RACI cần danh sách WBS cấp cuối ổn định. |
| `1.1.6` | [#7](https://github.com/ThuHoai10/nhom08-66httt1/issues/7) | Thiết lập quy trình Change Request và sổ theo dõi thay đổi | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ | 8,2 | Đã Done | 2 | `1.1.5` FS+0d | Quy trình CR cần phạm vi, mã WBS và vai trò RACI. |
| `1.1.7` | [#8](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) | Lập kế hoạch mốc, phân công, rủi ro và backlog dự án | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | 33 | Đã Done | 2 | `1.1.5` FS+0d | Backlog/mốc/phân công cần WBS và RACI; 5 người dự các buổi lập kế hoạch. |
| `1.2.1` | [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9) | Tổng hợp tài liệu nghiên cứu và giải pháp AI hỗ trợ giáo viên | Nguyễn Hải Nam | Nguyễn Hải Nam | 9,3 | Đã Done | 6 | `1.1.3` FS+0d | Nghiên cứu theo vấn đề và phạm vi đã xác định. |
| `1.2.2` | [#10](https://github.com/ThuHoai10/nhom08-66httt1/issues/10) | Khảo sát nhu cầu và khó khăn của giáo viên phổ thông | Nguyễn Hải Nam | Nguyễn Hải Nam | 12,7 | Đã Done | 9 | `1.1.2` FS+0d | Câu hỏi khảo sát cần bối cảnh, mục tiêu và đối tượng. |
| `1.2.3` | [#11](https://github.com/ThuHoai10/nhom08-66httt1/issues/11) | Đặc tả yêu cầu chức năng và phi chức năng có truy vết | Nguyễn Hải Nam | Nguyễn Hải Nam | 12,3 | Đã Done | 8 | `1.2.1` FS+0d, `1.2.2` FS+0d | Đặc tả cần kết quả nghiên cứu và khảo sát. |
| `1.2.4` | [#12](https://github.com/ThuHoai10/nhom08-66httt1/issues/12) | Chốt yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên | Nguyễn Hải Nam | Nguyễn Hải Nam | 6,3 | Đã Done | 2 | `1.2.3` FS+0d | Chốt dữ liệu theo yêu cầu truy vết. |
| `1.3.1` | [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động | Nguyễn Hải Nam | Nguyễn Hải Nam | 7,3 | Theo đội hình file 03 | 1 | `1.2.4` FS+0d | Luồng bám yêu cầu và ranh giới dữ liệu. |
| `1.3.2` | [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | Thiết kế wireframe responsive cho màn hình nhập và kết quả AI | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ | 12,3 | Theo đội hình file 03 | 2 | `1.2.3`, `1.2.4`, `1.3.1` FS+0d | Thiết kế giao diện cần yêu cầu, đầu ra dữ liệu và luồng giáo viên đã xác định; wireframe có thể bắt đầu khi #11/#12 ổn định. |
| `1.3.3` | [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | Lập sơ đồ chức năng và mô hình dữ liệu/luồng xử lý | Dương Việt Anh | Dương Việt Anh + 1 người hỗ trợ | 10,2 | Theo đội hình file 03 | 1 | `1.2.4` FS+0d | Sơ đồ chức năng/dữ liệu dựa trên yêu cầu truy vết. |
| `1.3.4` | [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | Đề xuất và xác nhận kiến trúc Web, tích hợp AI và công nghệ | Dương Việt Anh | Dương Việt Anh + 1 người hỗ trợ | 10,3 | Theo đội hình file 03 | 2 | `1.3.3` FS+0d | Kiến trúc cần mô hình chức năng, dữ liệu và giao tiếp. |
| `1.4.1` | [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | Dựng khung ứng dụng theo stack đã được nhóm xác nhận | Dương Việt Anh | Dương Việt Anh | 12,7 | Theo đội hình file 03 | 2 | `1.3.4` FS+0d | Khởi tạo code theo kiến trúc/stack đã xác nhận. |
| `1.4.2` | [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | Xây dựng giao diện nhập ngữ cảnh và hiển thị bản nháp | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + 1 người hỗ trợ | 21 | Theo đội hình file 03 | 3 | `1.3.2` FS+0d, `1.4.1` FS+0d | Hai đầu vào chính là wireframe và khung ứng dụng; hai đầu ra này phải sẵn sàng. |
| `1.4.3` | [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | Tạo bản nháp kế hoạch bài dạy từ ngữ cảnh giáo viên | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + 1 người hỗ trợ | 15,7 | Theo đội hình file 03 | 3 | `1.3.1` FS+0d, `1.4.2` FS+0d | Tạo bản nháp cần luồng nghiệp vụ/UI; Vân hỗ trợ kiểm tra đầu ra. |
| `1.4.4` | [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | Tạo dàn ý hoặc nội dung bản nháp bài giảng | Dương Việt Anh | Dương Việt Anh + 1 người hỗ trợ | 12,7 | Theo đội hình file 03 | 3 | `1.3.1` FS+0d, `1.4.2` FS+0d | Tạo bài giảng cần luồng nghiệp vụ/UI; Vân chuẩn bị kiểm thử. |
| `1.4.5` | [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | Tạo gợi ý hoạt động chuyên môn theo chủ đề và mục tiêu | Dương Việt Anh | Dương Việt Anh + 1 người hỗ trợ | 12,7 | Theo đội hình file 03 | 3 | `1.3.1` FS+0d, `1.4.2` FS+0d | Gợi ý hoạt động cần luồng nghiệp vụ/UI; Vân chuẩn bị kiểm thử. |
| `1.4.6` | [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | Tích hợp thao tác xem, chỉnh sửa, lưu hoặc loại bỏ bản nháp | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + 1 người hỗ trợ | 18,7 | Theo đội hình file 03 | 3 | `1.4.3`, `1.4.4`, `1.4.5` FS+0d | Tích hợp CRUD cần các nhánh tạo bản nháp #19/#20/#21. |
| `1.4.7` | [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | Tích hợp dịch vụ AI an toàn và xử lý lỗi/giới hạn API | Dương Việt Anh | Dương Việt Anh + 1 người hỗ trợ | 16,7 | Theo đội hình file 03 | 3 | `1.4.1`, `1.3.4` FS+0d | Tích hợp AI cần kiến trúc/khung ứng dụng; Vân hỗ trợ kiểm tra lỗi API. |
| `1.5.1` | [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | Lập bộ kiểm thử cho ba luồng và các ca lỗi chính | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 9,3 | Theo đội hình file 03 | 3 | `1.4.3`, `1.4.4`, `1.4.5`, `1.4.7` FS+0d; `1.4.6` SS+0/FF+0 | Test design bắt đầu song song với #22 sau khi #19–#21 và #23 có đầu ra ổn định; chốt cùng #22 theo SS+0/FF+0. |
| `1.5.2` | [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | Thực thi kiểm thử chức năng và lưu kết quả có minh chứng | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 12,7 | Theo đội hình file 03 | 2 | `1.5.1` FS+0d | Thực thi test theo test plan. |
| `1.5.3` | [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | Đánh giá chất lượng, giới hạn AI và tổng hợp cải tiến | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 10,3 | Theo đội hình file 03 | 2 | `1.5.2` FS+0d | Đánh giá dựa trên kết quả test. |
| `1.5.4` | [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) | Hoàn thiện báo cáo, hướng dẫn, demo và bàn giao | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + 1 người hỗ trợ | 23 | Theo đội hình file 03 | 4 | `1.1.7` FS+0d; `1.5.2` SS+0; `1.5.3` FF+0 | Bản báo cáo/demo được soạn song song với kiểm thử; bản cuối nhận kết quả đánh giá #27 theo FF+0. |

## 3. Ghi chú về trạng thái và quan hệ

- #11 (1.2.3) và #12 (1.2.4) đã Done theo xác nhận của nhóm trưởng. Vì vậy chúng là điều kiện đầu vào đã thỏa cho lịch phục hồi; không còn tính Effort vào Demand còn lại.
- #13 (1.3.1) đang In Review, còn 2 giờ. #14 (1.3.2) chờ #11, #12 và đầu ra luồng giáo viên #13; #15–#17 tạo nhánh mô hình/kiến trúc chạy song song.
- #24 bắt đầu test design song song với #22 sau khi #19–#21 và #23 có đầu ra ổn định; kết thúc không sớm hơn #22 (SS+0/FF+0). Nếu chưa đủ hợp đồng giao diện/API thì chuyển về FS và tính lại.
- #28 bắt đầu soạn báo cáo khi #26 đang kiểm thử; bản bàn giao cuối chờ kết quả #27 (SS+0 với #26, FF+0 với #27). Đây là fast-track có rủi ro chỉnh sửa tài liệu.
- Issue cũ #4 và #25 không thuộc 26 WBS hiện hành, không đưa vào lịch.
