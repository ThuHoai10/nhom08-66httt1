# 03. Gantt, nén tiến độ và đồng bộ Roadmap — forecast theo hạn 3 tháng

- **Người phụ trách:** Nguyễn Cẩm Vân (QA/Risk)

## 1. Baseline phục hồi

Cửa sổ kế hoạch là **23/12/2026–23/03/2027**. #11 và #12 đã Done; #13 còn 2h. Demand còn lại **200,3h**. Capacity kế hoạch kế thừa Task03 là `47,07 giờ rảnh/tuần × 0,75 × 90/7 = 453,89h`; việc chia hỗ trợ 64,55h không làm tăng tổng PERT. Đây là Capacity theo kịch bản Task03.

Khi quy đổi Effort theo đội hình đã cân bằng, CPM dự báo hoàn thành **18/03/2027**, sớm hạn 23/03 **4 ngày**. Đây là forecast deterministic theo capacity Task03, không giảm PERT E.

Ngày #1–#12 là mốc lịch sử/Project; giữ ngày thực tế nếu Project khác. Ngày #13–#28 là forecast CPM theo quan hệ và Capacity Task03. Gantt dùng ngày lịch, tính cả ngày bắt đầu và kết thúc.

```mermaid
gantt
  title Resource-leveled CPM, three-month target 23/03, forecast finish 18/03/2027
  dateFormat YYYY-MM-DD
  axisFormat %d/%m
  section 1.1 Phạm vi và quản trị
  1.1.1 #1 Kiểm tra kho lưu trữ nhóm và quy chuẩn Git : done, t1, 2026-11-23, 3d
  1.1.2 #2 Chốt bối cảnh và mục tiêu SMART : done, t2, 2026-11-26, 6d
  1.1.3 #6 Lập tuyên bố phạm vi ba luồng : done, t6, 2026-12-02, 6d
  1.1.4 #5 Phân rã WBS ba cấp : done, t5, 2026-12-08, 8d
  1.1.5 #3 Lập RACI cho 26 gói : done, t3, 2026-12-16, 6d
  1.1.6 #7 Thiết lập quy trình Change Request : done, t7, 2026-12-22, 2d
  1.1.7 #8 Lập kế hoạch mốc và backlog : done, t8, 2026-12-22, 2d
  section 1.2 Nghiên cứu yêu cầu
  1.2.1 #9 Tổng hợp tài liệu nghiên cứu : done, t9, 2026-12-08, 6d
  1.2.2 #10 Khảo sát nhu cầu giáo viên : done, t10, 2026-12-02, 9d
  1.2.3 #11 Đặc tả yêu cầu chức năng/phi chức năng : done, t11, 2026-12-14, 8d
  1.2.4 #12 Chốt yêu cầu đầu vào/đầu ra và ranh giới dữ liệu : done, t12, 2026-12-22, 2d
  section 1.3 Phân tích thiết kế
  1.3.1 #13 Mô tả luồng giáo viên : active, t13, 2026-12-23, 2d
  1.3.2 #14 Wireframe responsive : t14, 2026-12-25, 8d
  1.3.3 #15 Sơ đồ chức năng và mô hình dữ liệu : crit, t15, 2026-12-23, 7d
  1.3.4 #16 Kiến trúc Web, AI và công nghệ : crit, t16, 2026-12-30, 6d
  1.4.1 #17 Dựng khung ứng dụng : crit, t17, 2027-01-05, 13d
  section 1.4 Prototype AI
  1.4.2 #18 Giao diện nhập và hiển thị bản nháp : crit, t18, 2027-01-18, 15d
  1.4.3 #19 Tạo bản nháp kế hoạch bài dạy : crit, t19, 2027-02-02, 12d
  1.4.4 #20 Tạo nội dung bản nháp bài giảng : t20, 2027-02-02, 7d
  1.4.5 #21 Gợi ý hoạt động chuyên môn : t21, 2027-02-02, 7d
  1.4.6 #22 CRUD bản nháp : crit, t22, 2027-02-14, 13d
  1.4.7 #23 Tích hợp dịch vụ AI và xử lý lỗi : t23, 2027-01-18, 10d
  1.5.1 #24 Lập bộ kiểm thử : crit, t24, 2027-02-16, 11d
  section 1.5 Kiểm thử và bàn giao
  1.5.2 #26 Thực thi kiểm thử : crit, t26, 2027-02-27, 11d
  1.5.3 #27 Đánh giá chất lượng AI : crit, t27, 2027-03-10, 9d
  1.5.4 #28 Báo cáo, hướng dẫn, demo và bàn giao : crit, t28, 2027-03-02, 17d
```

**Đường găng phần còn lại:** #15 → #16 → #17 → #18 → #19 → #22 → #24 → #26 → #27/#28. Các Issue găng: **#15, #16, #17, #18, #19, #22, #24, #26, #27, #28**. #20/#21 có 5 ngày float; #23 có 19 ngày float. #27 và #28 cùng kết thúc ngày 18/03; #28 làm báo cáo song song và chờ #27 chốt kết quả (FF+0).

## 2. Đội hình thực hiện để đáp ứng D

Đây là phương án cân bằng tải được nhóm trưởng chốt cho Task04 và đồng bộ nội dung Task03. Có **64,55h hỗ trợ qua 12 WBS**; tổng E vẫn 328,5h. R giữ trách nhiệm nghiệm thu; người hỗ trợ làm phần việc tách riêng được.

| Issue | Effort còn lại | Đội hình lập lịch | Ghi chú |
|---:|---:|---|---|
| #13 | 2,0h | Nguyễn Hải Nam | Còn 2h review/sửa; không thay PERT E cả gói. |
| #14 | 12,3h | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (3,3h) | R giữ thiết kế; Vân rà validation/testability. |
| #15 | 10,2h | Dương Việt Anh + Nguyễn Cẩm Vân (6h) | Vân rà checklist truy vết/yêu cầu; Việt Anh chốt thiết kế. |
| #16 | 10,3h | Dương Việt Anh + Nguyễn Lê Anh Vũ (6,6h) | Vũ so sánh stack/API; Việt Anh quyết định kiến trúc. |
| #17 | 12,7h | Dương Việt Anh | R thực hiện khung ứng dụng. |
| #18 | 21,0h | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (3,3h) | Vân rà validation/testability; Vũ thực hiện giao diện. |
| #19 | 15,7h | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (2h) | Vân chuẩn bị checklist đầu ra. |
| #20 | 12,7h | Dương Việt Anh + Nguyễn Cẩm Vân (6h) | Vân rà chất lượng/nội dung; Việt Anh tích hợp và nghiệm thu. |
| #21 | 12,7h | Dương Việt Anh + Nguyễn Thị Thu Hoài (5,85h) | Hoài lập khung/truy vết mục tiêu; Việt Anh chốt logic. |
| #22 | 18,7h | Nguyễn Lê Anh Vũ + Nguyễn Thị Thu Hoài (3h) | Hoài chuẩn bị checklist CRUD; Vũ triển khai/tích hợp. |
| #23 | 16,7h | Dương Việt Anh + Nguyễn Cẩm Vân (7h) | Vân kiểm tra timeout/quota/fallback; Tech Lead giữ tích hợp. |
| #24 | 9,3h | Nguyễn Cẩm Vân | R lập bộ test. |
| #26 | 12,7h | Nguyễn Cẩm Vân + Nguyễn Lê Anh Vũ (4h) | Vũ chuẩn bị minh chứng; Vân thực thi và kết luận test. |
| #27 | 10,3h | Nguyễn Cẩm Vân + Nguyễn Lê Anh Vũ (3h) | Vũ tổng hợp lỗi/giới hạn; Vân đánh giá và chốt cải tiến. |
| #28 | 23,0h | Nguyễn Lê Anh Vũ + Nguyễn Thị Thu Hoài (14,5h) | Hoài soát báo cáo, slide, diễn tập; Vũ giữ demo/hướng dẫn. |

Capacity nhóm là 453,89h trong 90 ngày theo kịch bản Task03. Phân công hỗ trợ giúp rút thời lượng lịch theo phần việc song song, không giảm PERT Effort. Forecast CPM sau cân bằng kết thúc 18/03/2027.

### 2.3 Đánh giá tiến độ theo mục tiêu 3 tháng

Mục tiêu 3 tháng tính từ 23/12/2026 là **23/03/2027**. CPM sau cân bằng dự báo hoàn thành **18/03/2027**, còn 4 ngày dự phòng theo giả định Capacity và Fast Tracking.

| Phương án | Tác động cần lượng hóa | Trạng thái |
|---|---|---|
| Fast Tracking | Cho phép làm song song tại các quan hệ SS/FF, khóa contract/đầu ra trung gian và kiểm soát rework. | Được mô hình hóa ở #22–#24 và #26–#28; giữ điều kiện nghiệm thu theo từng phần. |
| Crashing | Chia phần việc độc lập cho người hỗ trợ, giữ nguyên PERT Effort và tính lại Duration theo Capacity. | Đã phân bổ 64,55h hỗ trợ qua 12 WBS; CPM mới kết thúc 18/03. |
| Kết hợp | Dùng hỗ trợ cho tải cá nhân và Fast Tracking cho phụ thuộc có thể gối đầu. | Lịch còn 4 ngày dự phòng; nếu quan hệ song song không giữ được, tính lại CPM. |

Không lấy lại kịch bản cũ hạn 09/01/2027. Cũng không tự giảm Effort hoặc coi hỗ trợ đã thống nhất ở Task03 là bằng chứng rằng duration chắc chắn giảm; cần xác nhận tải song song và chạy lại CPM.

#### Rủi ro rework khi làm song song

- **#22 với #24:** bộ test có thể cần sửa nếu contract thao tác CRUD thay đổi; cần chốt interface dùng cho test và dành lượt rà soát sau tích hợp.
- **#26 với #28:** báo cáo/demo có thể phải cập nhật theo kết quả kiểm thử; khóa cấu trúc trước, hoàn thiện kết luận và minh chứng sau khi có kết quả.
- **Crashing:** người hỗ trợ cần đầu việc tách biệt, người review và đầu ra bàn giao rõ để không tạo thêm tải phối hợp cho R chính.

### 2.4 Đường găng và điều kiện đạt hạn

Theo mạng hiện tại, chuỗi găng là:

`#15 → #16 → #17 → #18 → #19 → #22 → #24 → #26 → #27/#28`

Các quan hệ song song gồm `#22 → #24` theo SS+0/FF+0, `#26 → #28` theo SS+0 và `#27 → #28` theo FF+0. Chúng chỉ hợp lệ khi bàn giao đầu ra từng phần; nếu không, đổi sang FS và chạy lại CPM. Theo phương án hiện tại, forecast là **18/03/2027**; còn 4 ngày so với hạn.

## 3. Số liệu nhập vào GitHub Projects Roadmap

Các ngày dưới đây là forecast CPM sau cân bằng tải, kết thúc 18/03/2027. Sau khi cập nhật Project, Start/Target Date, Assignee hỗ trợ, Estimate PERT, Phase/Milestone và label `critical-path` cần khớp bảng. Giữ ngày thực tế của Issue Done. Estimate là PERT Effort, không nhập D thay Estimate.

| Issue | WBS | Start date | Target date | Label `critical-path` | Trạng thái tham chiếu |
|---:|---|---|---|---|---|
| [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) | `1.1.1` | 2026-11-23 | 2026-11-25 | Không gắn | Done |
| [#2](https://github.com/ThuHoai10/nhom08-66httt1/issues/2) | `1.1.2` | 2026-11-26 | 2026-12-01 | Không gắn | Done |
| [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6) | `1.1.3` | 2026-12-02 | 2026-12-07 | Không gắn | Done |
| [#5](https://github.com/ThuHoai10/nhom08-66httt1/issues/5) | `1.1.4` | 2026-12-08 | 2026-12-15 | Không gắn | Done |
| [#3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3) | `1.1.5` | 2026-12-16 | 2026-12-21 | Không gắn | Done |
| [#7](https://github.com/ThuHoai10/nhom08-66httt1/issues/7) | `1.1.6` | 2026-12-22 | 2026-12-23 | Không gắn | Done |
| [#8](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) | `1.1.7` | 2026-12-22 | 2026-12-23 | Không gắn | Done |
| [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9) | `1.2.1` | 2026-12-08 | 2026-12-13 | Không gắn | Done |
| [#10](https://github.com/ThuHoai10/nhom08-66httt1/issues/10) | `1.2.2` | 2026-12-02 | 2026-12-10 | Không gắn | Done |
| [#11](https://github.com/ThuHoai10/nhom08-66httt1/issues/11) | `1.2.3` | 2026-12-14 | 2026-12-21 | Không gắn | Done |
| [#12](https://github.com/ThuHoai10/nhom08-66httt1/issues/12) | `1.2.4` | 2026-12-22 | 2026-12-23 | Không gắn | Done |
| [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | `1.3.1` | 2026-12-23 | 2026-12-24 | none | In Review; còn 2h |
| [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | `1.3.2` | 2026-12-25 | 2027-01-01 | none | Theo trạng thái hiện tại |
| [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | `1.3.3` | 2026-12-23 | 2026-12-29 | critical-path | Theo trạng thái hiện tại |
| [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | `1.3.4` | 2026-12-30 | 2027-01-04 | critical-path | Theo trạng thái hiện tại |
| [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | `1.4.1` | 2027-01-05 | 2027-01-17 | critical-path | Theo trạng thái hiện tại |
| [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | `1.4.2` | 2027-01-18 | 2027-02-01 | critical-path | Theo trạng thái hiện tại |
| [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | `1.4.3` | 2027-02-02 | 2027-02-13 | critical-path | Theo trạng thái hiện tại |
| [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | `1.4.4` | 2027-02-02 | 2027-02-08 | none | Theo trạng thái hiện tại |
| [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | `1.4.5` | 2027-02-02 | 2027-02-08 | none | Theo trạng thái hiện tại |
| [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | `1.4.6` | 2027-02-14 | 2027-02-26 | critical-path | Theo trạng thái hiện tại |
| [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | `1.4.7` | 2027-01-18 | 2027-01-27 | none | Theo trạng thái hiện tại |
| [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | `1.5.1` | 2027-02-16 | 2027-02-26 | critical-path | Theo trạng thái hiện tại |
| [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | `1.5.2` | 2027-02-27 | 2027-03-09 | critical-path | Theo trạng thái hiện tại |
| [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | `1.5.3` | 2027-03-10 | 2027-03-18 | critical-path | Theo trạng thái hiện tại |
| [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) | `1.5.4` | 2027-03-02 | 2027-03-18 | critical-path | Theo trạng thái hiện tại |

### Due date Milestone

| Milestone | Due date theo baseline |
|---|---|
| `1.1 Khởi tạo và quản lý phạm vi` | `2026-12-23` |
| `1.2 Nghiên cứu yêu cầu` | `2026-12-23` |
| `1.3 Phân tích thiết kế` | `2027-01-04` forecast |
| `1.4 Prototype AI` | `2027-02-26` forecast |
| `1.5 Kiểm thử và bàn giao` | `2027-03-18` forecast; hạn mục tiêu `2027-03-23` |

### 3.2 Điều kiện cập nhật Roadmap theo hạn 3 tháng

| Trạng thái | Due date `1.5 Kiểm thử và bàn giao` | Cách xử lý |
|---|---|---|
| Forecast CPM sau cân bằng | **18/03/2027** | Còn 4 ngày dự phòng so với hạn 23/03 theo Capacity kế hoạch. |
| Nếu Fast Tracking không giữ được | Tính lại | Chuyển các cạnh SS/FF sang FS khi thiếu đầu ra trung gian; cập nhật CPM, Issue dates và Milestone. |
| Khi năng lực thực tế khác giả định | Tính lại | Ghi nhận giờ thực tế và cân bằng tải; không giảm PERT E để ép ngày. |

Khi cập nhật Project, không ghi Duration D vào trường Estimate. Estimate vẫn là PERT Effort; chỉ cập nhật Start date, Target date, trạng thái và quan hệ/rework risk trong ghi chú hoặc Issue.

## 4. Cách nén tiến độ và điều kiện

- CPM sau cân bằng tải forecast hoàn thành **18/03/2027**, còn 4 ngày dự phòng tới hạn 23/03 theo Capacity kế hoạch.

- **Fast Tracking:** #24 test design bắt đầu khi #19–#21 và #23 ổn định, đồng thời với phần CRUD #22; test case CRUD được chốt cùng #22. Có thể phải sửa test nếu contract đổi.
- **Fast Tracking:** #28 soạn báo cáo/hướng dẫn trong lúc #26/#27 chạy; bản cuối chờ kết quả #27. Có thể phải cập nhật tài liệu sau test.
- **Crashing:** phân công 64,55h hỗ trợ qua 12 WBS được chia từ PERT Effort hiện có; D được tính lại theo năng lực từng người, không giảm PERT E và không đổi R.
- Nếu nhóm không thể duy trì capacity/đội hình hoặc không đồng ý overlap, phải tính lại D, CPM, Gantt và Project dates trước khi chốt baseline.

### 4.1. Phương án cân bằng tải và nén lịch

Theo chỉ đạo của nhóm trưởng, phương án dưới đây được dùng làm kế hoạch lập lịch. R chính vẫn giữ trách nhiệm nghiệm thu; các phần hỗ trợ là phần tách ra từ Effort PERT hiện có, không làm tăng tổng Effort.

| Nút thắt | Tình trạng theo CPM hiện tại | Đề xuất xử lý | Điều kiện nghiệm thu và cách tính lại |
|---|---|---|---|
| #15 + #16 — giới hạn 6h còn lại của Nam | Nam dùng 2h hoàn tất #13; không đủ capacity để nhận phần hỗ trợ hai WBS. | #15: 6h checklist/truy vết sang Vân. #16: 6,6h so sánh stack/API sang Vũ. | R Việt Anh duyệt/ra quyết định; Duration mới #15=7d, #16=6d.
| #20 + #21 — Việt Anh | Hai issue dùng chung VA làm R; phần R còn 13,55h trong cửa sổ 13 ngày. | Chuyển 6h rà chất lượng #20 sang Vân và 5,85h lập khung/truy vết #21 sang Hoài. | VA giữ tích hợp/nghiệm thu; hai phần độc lập chạy song song. Mỗi issue D=7 ngày.
| #22 + #24 — Vân | Ba giờ hỗ trợ #22 cùng lúc với vai trò R của Vân ở #24 tạo xung đột. | Chuyển 3h checklist CRUD #22 sang Hoài; Vân tập trung #24. | Hoài bàn giao checklist trước khi #24 đóng; #22 D=13, #24 D=11.
| #18, #26, #27 — hỗ trợ xây dựng/kiểm thử | Các gói nối tiếp trên đường găng đang do một R gánh toàn bộ. | Vân hỗ trợ 3,3h validation UI #18; Vũ hỗ trợ 4h lưu minh chứng khi Vân chạy #26 và 3h tổng hợp lỗi/giới hạn khi Vân làm #27. | R Vũ/Vân vẫn nghiệm thu. Duration lần lượt #18=15d, #26=11d, #27=9d; phần hỗ trợ làm song song với phần R.

**Fast Tracking đã có trong mạng:** #24 bắt đầu khi các contract/luồng đầu vào ổn định và hoàn tất cùng #22; #28 soạn khung báo cáo trong khi #26/#27 chạy, chỉ chốt kết quả sau #27. Đây là làm song song theo phần bàn giao, không phải bỏ phụ thuộc. Với #1→#2 và các WBS đầu dự án, lịch lịch sử đã có nhiều gói chạy gối đầu; chỉ giữ quan hệ song song khi đầu ra trung gian đủ dùng, như danh mục mã yêu cầu trước khi MoSCoW được chốt.

Với các phần tách trên, CPM tính lại kết thúc hết ngày thứ **86** kể từ 23/12/2026, tức **18/03/2027** (EF nửa mở là 19/03), sớm hơn hạn 23/03 bốn ngày. Đây là baseline kế hoạch theo phân công nhóm trưởng đã chốt. Tổng E từng WBS giữ nguyên; chỉ chia effort giữa R và hỗ trợ.

## 5. Bằng chứng Roadmap

Minh chứng trạng thái thật của GitHub Project đã được lưu trong `images/`: `road_map01.png` và `road_map02.png` chụp Roadmap ở hai khoảng thời gian; `table.png` và `table1.png` chụp Table với Issue, Assignee, Status, Start date, Target date, Estimate, Phase và Labels. Hai ảnh Table bao phủ danh sách Issue đến #28; Roadmap được chia đoạn nên không ảnh nào đơn lẻ thể hiện toàn bộ thời hạn. Đây là ảnh chụp Project, không phải ảnh dựng. Khi CPM được cân bằng nguồn lực và ngày Project được cập nhật lại, cần thay/ghi thêm ảnh theo baseline mới.
