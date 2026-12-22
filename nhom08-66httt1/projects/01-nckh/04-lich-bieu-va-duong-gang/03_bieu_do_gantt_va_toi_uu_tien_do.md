# 03. Gantt và tối ưu tiến độ

## 1. Gantt theo CPM draft

Ngày bắt đầu 23/11/2026; ngày kết thúc theo mô hình 03/03/2027. Mốc mục tiêu 02/01/2027 không đạt. Đây là Gantt phân tích, chưa phải baseline cam kết.

```mermaid
gantt
  title CPM draft - nhom08-66httt1
  dateFormat YYYY-MM-DD
  axisFormat %d/%m
  section 1.1 Phạm vi và quản trị
  1.1.1 Kiểm tra kho lưu trữ nhóm, dan :crit, w111, 2026-11-23, 3d
  1.1.2 Chốt bối cảnh, mục tiêu SMART  :crit, w112, 2026-11-26, 6d
  1.1.3 Lập tuyên bố phạm vi ba luồng  :crit, w113, 2026-12-02, 6d
  1.1.4 Phân rã WBS ba cấp và lập từ đ :w114, 2026-12-08, 8d
  1.1.5 Lập RACI cho 26 gói và quy tắc :w115, 2026-12-16, 6d
  1.1.6 Thiết lập quy trình Change Req :w116, 2026-12-22, 6d
  1.1.7 Lập kế hoạch mốc, phân công, r :w117, 2026-12-22, 22d
  section 1.2 Nghiên cứu yêu cầu
  1.2.1 Tổng hợp tài liệu nghiên cứu v :crit, w121, 2026-12-08, 6d
  1.2.2 Khảo sát nhu cầu và khó khăn c :w122, 2026-12-02, 9d
  1.2.3 Đặc tả yêu cầu chức năng và ph :crit, w123, 2026-12-14, 8d
  1.2.4 Chốt yêu cầu đầu vào, đầu ra v :crit, w124, 2026-12-22, 5d
  section 1.3 Phân tích thiết kế
  1.3.1 Mô tả luồng giáo viên tạo kế h :w131, 2026-12-27, 5d
  1.3.2 Thiết kế wireframe responsive  :w132, 2026-12-27, 8d
  1.3.3 Lập sơ đồ chức năng và mô hình :crit, w133, 2026-12-27, 4d
  1.3.4 Đề xuất và xác nhận kiến trúc  :crit, w134, 2026-12-31, 4d
  section 1.4 Prototype AI
  1.4.1 Dựng khung ứng dụng theo stack :crit, w141, 2027-01-04, 9d
  1.4.2 Xây dựng giao diện nhập ngữ cả :crit, w142, 2027-01-13, 7d
  1.4.3 Tạo bản nháp kế hoạch bài dạy  :crit, w143, 2027-01-20, 6d
  1.4.4 Tạo dàn ý hoặc nội dung bản nh :w144, 2027-01-20, 5d
  1.4.5 Tạo gợi ý hoạt động chuyên môn :w145, 2027-01-20, 5d
  1.4.6 Tích hợp thao tác xem, chỉnh s :crit, w146, 2027-01-26, 6d
  1.4.7 Tích hợp dịch vụ AI an toàn và :w147, 2027-01-13, 6d
  section 1.5 Kiểm thử bàn giao
  1.5.1 Lập bộ kiểm thử cho ba luồng v :crit, w151, 2027-02-01, 6d
  1.5.2 Thực thi kiểm thử chức năng và :crit, w152, 2027-02-07, 9d
  1.5.3 Đánh giá chất lượng, giới hạn  :crit, w153, 2027-02-16, 7d
  1.5.4 Hoàn thiện báo cáo, hướng dẫn, :crit, w154, 2027-02-23, 8d
```

Gantt dùng ngày lịch. Capacity bình quân TH03 đã tính tuần thi; lịch làm việc chi tiết theo từng ngày chưa có.

## 2. Giả lập trễ 7 ngày

Giả định gói găng `1.4.2` trễ 7 ngày; PERT ghi `σ_E=3,0h`, lớn nhất trên đường găng. D của gói tăng từ 7 lên 14 ngày, thời lượng mạng tăng từ 100 lên 107 ngày. `Z_mới = (40−107)/3,49 = -19,21`; xác suất đúng hạn vẫn xấp xỉ 0%.

## 3. Nén tiến độ

| Kỹ thuật | Hành động | Rút ngắn | Tải/rủi ro | Kết luận |
|---|---|---:|---|---|
| Fast Tracking | Bắt đầu chuẩn bị test data/test case cho UI/API đã ổn định trong khi tích hợp tiếp tục; chốt API contract/mock trước. | Chưa chốt | Có rework nếu contract hoặc luồng đổi; Tech Lead cần duyệt điểm bắt đầu. | Chưa áp dụng |
| Crashing | Dùng hỗ trợ trong TH03 cho #15–#16, #18–#23 và #28 để pair/review/test. | Chưa lượng hóa | Tổng Capacity và Demand đang sát nhau; chưa chứng minh còn slack theo từng thành viên. Cần đồng bộ RACI/Assignee và tính lại utilization. | Chưa đủ căn cứ chốt |
| Kết hợp | Chỉ chốt sau khi xác định phần hỗ trợ còn lại, số ngày rút và chạy CPM mới. | — | Rà rework, tải và critical path mới. | Chờ xác nhận |

Không giảm E. Mọi thay đổi R/Assignee cần đồng bộ RACI, Issue và Project.

## 4. Schedule Baseline draft

| WBS | Issue | Milestone | R | Start | Target | D | Găng? |
|---|---:|---|---|---|---|---:|---|
| `1.1.1` | [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) | 1.1 | Nguyễn Lê Anh Vũ | 2026-11-23 | 2026-11-26 | 3 | Có |
| `1.1.2` | [#2](https://github.com/ThuHoai10/nhom08-66httt1/issues/2) | 1.1 | Nguyễn Thị Thu Hoài | 2026-11-26 | 2026-12-02 | 6 | Có |
| `1.1.3` | [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6) | 1.1 | Nguyễn Hải Nam | 2026-12-02 | 2026-12-08 | 6 | Có |
| `1.1.4` | [#5](https://github.com/ThuHoai10/nhom08-66httt1/issues/5) | 1.1 | Dương Việt Anh | 2026-12-08 | 2026-12-16 | 8 | Không |
| `1.1.5` | [#3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3) | 1.1 | Nguyễn Cẩm Vân | 2026-12-16 | 2026-12-22 | 6 | Không |
| `1.1.6` | [#7](https://github.com/ThuHoai10/nhom08-66httt1/issues/7) | 1.1 | Nguyễn Lê Anh Vũ | 2026-12-22 | 2026-12-28 | 6 | Không |
| `1.1.7` | [#8](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) | 1.1 | Nguyễn Thị Thu Hoài | 2026-12-22 | 2027-01-13 | 22 | Không |
| `1.2.1` | [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9) | 1.2 | Nguyễn Hải Nam | 2026-12-08 | 2026-12-14 | 6 | Có |
| `1.2.2` | [#10](https://github.com/ThuHoai10/nhom08-66httt1/issues/10) | 1.2 | Nguyễn Hải Nam | 2026-12-02 | 2026-12-11 | 9 | Không |
| `1.2.3` | [#11](https://github.com/ThuHoai10/nhom08-66httt1/issues/11) | 1.2 | Nguyễn Hải Nam | 2026-12-14 | 2026-12-22 | 8 | Có |
| `1.2.4` | [#12](https://github.com/ThuHoai10/nhom08-66httt1/issues/12) | 1.2 | Nguyễn Hải Nam | 2026-12-22 | 2026-12-27 | 5 | Có |
| `1.3.1` | [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | 1.3 | Nguyễn Hải Nam | 2026-12-27 | 2027-01-01 | 5 | Không |
| `1.3.2` | [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | 1.3 | Nguyễn Lê Anh Vũ | 2026-12-27 | 2027-01-04 | 8 | Không |
| `1.3.3` | [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | 1.3 | Dương Việt Anh | 2026-12-27 | 2026-12-31 | 4 | Có |
| `1.3.4` | [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | 1.3 | Dương Việt Anh | 2026-12-31 | 2027-01-04 | 4 | Có |
| `1.4.1` | [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | 1.4 | Dương Việt Anh | 2027-01-04 | 2027-01-13 | 9 | Có |
| `1.4.2` | [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | 1.4 | Nguyễn Lê Anh Vũ | 2027-01-13 | 2027-01-20 | 7 | Có |
| `1.4.3` | [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | 1.4 | Nguyễn Lê Anh Vũ | 2027-01-20 | 2027-01-26 | 6 | Có |
| `1.4.4` | [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | 1.4 | Dương Việt Anh | 2027-01-20 | 2027-01-25 | 5 | Không |
| `1.4.5` | [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | 1.4 | Dương Việt Anh | 2027-01-20 | 2027-01-25 | 5 | Không |
| `1.4.6` | [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | 1.4 | Nguyễn Lê Anh Vũ | 2027-01-26 | 2027-02-01 | 6 | Có |
| `1.4.7` | [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | 1.4 | Dương Việt Anh | 2027-01-13 | 2027-01-19 | 6 | Không |
| `1.5.1` | [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | 1.5 | Nguyễn Cẩm Vân | 2027-02-01 | 2027-02-07 | 6 | Có |
| `1.5.2` | [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | 1.5 | Nguyễn Cẩm Vân | 2027-02-07 | 2027-02-16 | 9 | Có |
| `1.5.3` | [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | 1.5 | Nguyễn Cẩm Vân | 2027-02-16 | 2027-02-23 | 7 | Có |
| `1.5.4` | [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) | 1.5 | Nguyễn Lê Anh Vũ | 2027-02-23 | 2027-03-03 | 8 | Có |

M1–M5 ở đây chỉ là phân nhóm theo 5 hạng mục WBS; ngày due Milestone trên Project chưa được xác minh.

## 5. Đồng bộ GitHub Projects Roadmap

Chưa cập nhật GitHub Projects. Sau khi CPM được nhóm chốt, PM cần cập nhật Start/Target Date cho 26 Issue, due date Milestone theo EF cuối, tạo label đỏ `critical-path` cho WBS TF=0 và chụp Roadmap thật lưu `images/roadmap_baseline.png`.

| Issue | WBS | Start Date Project | Target Date Project | critical-path? | Trạng thái đối chiếu |
|---:|---|---|---|---|---|
| [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) | `1.1.1` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#2](https://github.com/ThuHoai10/nhom08-66httt1/issues/2) | `1.1.2` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6) | `1.1.3` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#5](https://github.com/ThuHoai10/nhom08-66httt1/issues/5) | `1.1.4` | Chưa cập nhật | Chưa cập nhật | Không | Chờ chốt CPM |
| [#3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3) | `1.1.5` | Chưa cập nhật | Chưa cập nhật | Không | Chờ chốt CPM |
| [#7](https://github.com/ThuHoai10/nhom08-66httt1/issues/7) | `1.1.6` | Chưa cập nhật | Chưa cập nhật | Không | Chờ chốt CPM |
| [#8](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) | `1.1.7` | Chưa cập nhật | Chưa cập nhật | Không | Chờ chốt CPM |
| [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9) | `1.2.1` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#10](https://github.com/ThuHoai10/nhom08-66httt1/issues/10) | `1.2.2` | Chưa cập nhật | Chưa cập nhật | Không | Chờ chốt CPM |
| [#11](https://github.com/ThuHoai10/nhom08-66httt1/issues/11) | `1.2.3` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#12](https://github.com/ThuHoai10/nhom08-66httt1/issues/12) | `1.2.4` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | `1.3.1` | Chưa cập nhật | Chưa cập nhật | Không | Chờ chốt CPM |
| [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | `1.3.2` | Chưa cập nhật | Chưa cập nhật | Không | Chờ chốt CPM |
| [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | `1.3.3` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | `1.3.4` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | `1.4.1` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | `1.4.2` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | `1.4.3` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | `1.4.4` | Chưa cập nhật | Chưa cập nhật | Không | Chờ chốt CPM |
| [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | `1.4.5` | Chưa cập nhật | Chưa cập nhật | Không | Chờ chốt CPM |
| [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | `1.4.6` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | `1.4.7` | Chưa cập nhật | Chưa cập nhật | Không | Chờ chốt CPM |
| [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | `1.5.1` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | `1.5.2` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | `1.5.3` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |
| [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) | `1.5.4` | Chưa cập nhật | Chưa cập nhật | Có | Chờ chốt CPM |

## 6. Kịch bản phục hồi một tuần — mục tiêu 09/01/2027

**Ngày chốt số liệu:** 22/12/2026. Đây là kịch bản dự báo giả định; chưa thay đổi GitHub Project.

- 10 WBS Done được tính `0h còn lại`; `1.2.3` và các WBS khác chưa Done giữ nguyên E; `1.3.1` In review giả định còn `2,0h` review/sửa.
- Demand còn lại theo giả định: `217,9 − 7,3 + 2,0 = 212,6h`.
- Từ 22/12 đến 09/01 có 18 ngày. Để đủ tổng giờ, mỗi người cần rảnh bình quân `22,6h/tuần`; với Focus Factor `0,75`, Capacity nhóm là `22,6 × 0,75 × 5 × 18/7 = 217,9h`.
- Buffer toàn nhóm chỉ khoảng `5,3h` (2,4%). Mức này đủ trên tổng số học, nhưng còn phụ thuộc lịch thi, ngày nghỉ, review và việc chạy song song theo PDM. Không xem đây là cam kết chắc chắn nếu nhóm chưa xác nhận giờ.

| Thành viên | Demand còn lại phân bổ trong kịch bản | Capacity đến 09/01 (22,6h rảnh/tuần) | Utilization dự kiến |
|---|---:|---:|---:|
| Nguyễn Thị Thu Hoài | 43,6h | 43,6h | 100% |
| Nguyễn Hải Nam | 38,2h | 43,6h | 87,6% |
| Dương Việt Anh | 43,6h | 43,6h | 100% |
| Nguyễn Cẩm Vân | 43,6h | 43,6h | 100% |
| Nguyễn Lê Anh Vũ | 43,6h | 43,6h | 100% |
| **Tổng** | **212,6h** | **217,9h** | **97,6%** |

Phân bổ hỗ trợ giả định để đưa tải từng người vào giới hạn: Nam nhận tổng `18,4h` phần nghiên cứu/ghi tài liệu kiến trúc ở #15–#16; Vân hỗ trợ `13,3h` kiểm tra API/đầu ra #20–#23 và `11,9h` kiểm tra giao diện #18–#22; Hoài nhận `20h` trong #28, thêm `15,2h` tài liệu/tiêu chí ở #18–#22 và `8,4h` bằng chứng test #24–#27; Nam nhận thêm `5,5h` bằng chứng/đối chiếu test #24–#27. Vũ vẫn giữ phần code và tích hợp chính. Đây là phần chia việc dự kiến, cần cập nhật RACI/Issue nếu nhóm chấp nhận.

**Sửa lỗi số liệu cần làm trước khi chốt:** Task03 hiện ghi Hoài nhận `24,4h` tại #28, nhưng PERT E của WBS `1.5.4` chỉ là `23,0h`. Kịch bản này giới hạn Hoài ở `20h` tại #28, để Vũ còn `3h` phần việc; phần hỗ trợ khác của Hoài được tách sang tài liệu/kiểm thử ở các Issue khác. Cần sửa đồng bộ bảng Resource Leveling Task03 và RACI/Project trước khi gọi đây là phân công đã xác nhận.

> Mục tiêu forecast là 09/01/2027, nhưng CPM resource-loaded theo từng ngày và Target Date cho từng Issue chưa được chốt. Trước khi cập nhật Project Roadmap, cần xác nhận 22,6 giờ rảnh/người/tuần, chốt phần còn lại của #13, rà PDM (đặc biệt #11/#12), rồi tính CPM/Gantt sau Resource Leveling. Không thể chỉ lấy tổng Capacity để suy ra ngày từng Issue.
