# 03. Gantt, nén tiến độ và đồng bộ Roadmap — forecast theo hạn 3 tháng

- **Người phụ trách:** Nguyễn Cẩm Vân (QA/Risk)

## 1. Baseline phục hồi

Cửa sổ kế hoạch phục hồi là **23/12/2026–23/03/2027**. #11 và #12 đã Done; #13 còn 2h. Demand còn lại **200,3h**. Capacity kế hoạch kế thừa Task03 là `47,07 giờ rảnh/tuần × 0,75 × 90/7 = 453,89h`; utilization tổng thể trên Demand còn lại là **44,1%**. Đây là Capacity theo kịch bản Task03, chưa phải giờ rảnh thực tế đã xác nhận.

Khi quy đổi Effort theo Capacity từng người R và phần hỗ trợ 42,4h đã thống nhất, CPM dự báo hoàn thành **30/03/2027**, muộn hạn ba tháng **7 ngày**. Tổng Capacity dư không xóa được nút thắt do các công việc nối tiếp và phân công R. Chưa coi đây là baseline khả thi trước khi chốt cách rút ít nhất 7 ngày mà không giảm PERT E.

Ngày #1–#12 là mốc lịch sử/Project; giữ ngày thực tế nếu Project khác. Ngày #13–#28 là forecast CPM theo quan hệ và Capacity Task03. Gantt dùng ngày lịch, tính cả ngày bắt đầu và kết thúc.

```mermaid
gantt
  title Forecast CPM, three-month target 23/03, forecast finish 30/03/2027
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
  1.3.3 #15 Sơ đồ chức năng và mô hình dữ liệu : crit, t15, 2026-12-23, 6d
  1.3.4 #16 Kiến trúc Web, AI và công nghệ : crit, t16, 2026-12-29, 7d
  1.4.1 #17 Dựng khung ứng dụng : crit, t17, 2027-01-05, 13d
  section 1.4 Prototype AI
  1.4.2 #18 Giao diện nhập và hiển thị bản nháp : crit, t18, 2027-01-18, 18d
  1.4.3 #19 Tạo bản nháp kế hoạch bài dạy : t19, 2027-02-05, 12d
  1.4.4 #20 Tạo nội dung bản nháp bài giảng : crit, t20, 2027-02-05, 13d
  1.4.5 #21 Gợi ý hoạt động chuyên môn : crit, t21, 2027-02-05, 13d
  1.4.6 #22 CRUD bản nháp : crit, t22, 2027-02-18, 13d
  1.4.7 #23 Tích hợp dịch vụ AI và xử lý lỗi : t23, 2027-01-18, 10d
  1.5.1 #24 Lập bộ kiểm thử : crit, t24, 2027-02-20, 11d
  section 1.5 Kiểm thử và bàn giao
  1.5.2 #26 Thực thi kiểm thử : crit, t26, 2027-03-03, 15d
  1.5.3 #27 Đánh giá chất lượng AI : crit, t27, 2027-03-18, 13d
  1.5.4 #28 Báo cáo, hướng dẫn, demo và bàn giao : crit, t28, 2027-03-14, 17d
```

**Đường găng phần còn lại:** #15 → #16 → #17 → #18 → (#20, #21) → #22 → #24 → #26 → #27/#28. Các Issue găng: **#15, #16, #17, #18, #20, #21, #22, #24, #26, #27, #28**. #19 có 1 ngày float; #23 có 23 ngày float. #27 và #28 cùng kết thúc forecast ngày 30/03; #28 soạn báo cáo song song và chờ #27 chốt kết quả (FF+0).

## 2. Đội hình thực hiện để đáp ứng D

Đây là phân công hỗ trợ 42,4h đã được nhóm thống nhất tại Task03. Assignee R giữ trách nhiệm chính; người hỗ trợ cần được đồng bộ lên Project. Capacity theo tuần ở Task03 vẫn là giả định kế hoạch cho tới khi từng thành viên xác nhận lịch cụ thể.

| Issue | Effort còn lại | Đội hình lập lịch | Ghi chú |
|---:|---:|---|---|
| #13 | 2,0h | Nguyễn Hải Nam | Còn 2h review/sửa; không thay PERT E cả gói. |
| #14 | 12,3h | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (3,3h) | R giữ thiết kế; Vân rà validation/testability. |
| #15 | 10,2h | Dương Việt Anh + Nguyễn Hải Nam (6h) | Nam làm truy vết yêu cầu/mô hình; Việt Anh chốt thiết kế. |
| #16 | 10,3h | Dương Việt Anh + Nguyễn Hải Nam (6,6h) | Nam so sánh stack/API; Việt Anh quyết định kiến trúc. |
| #17 | 12,7h | Dương Việt Anh | R thực hiện khung ứng dụng. |
| #18 | 21,0h | Nguyễn Lê Anh Vũ | R thực hiện giao diện. |
| #19 | 15,7h | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (2h) | Vân chuẩn bị checklist đầu ra. |
| #20 | 12,7h | Dương Việt Anh | R thực hiện luồng bài giảng. |
| #21 | 12,7h | Dương Việt Anh | R thực hiện gợi ý hoạt động. |
| #22 | 18,7h | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (3h) | Vân chuẩn bị ca kiểm thử thao tác CRUD. |
| #23 | 16,7h | Dương Việt Anh + Nguyễn Cẩm Vân (7h) | Vân kiểm tra timeout/quota/fallback; Tech Lead giữ tích hợp. |
| #24 | 9,3h | Nguyễn Cẩm Vân | R lập bộ test. |
| #26 | 12,7h | Nguyễn Cẩm Vân | R thực thi test. |
| #27 | 10,3h | Nguyễn Cẩm Vân | R đánh giá chất lượng. |
| #28 | 23,0h | Nguyễn Lê Anh Vũ + Nguyễn Thị Thu Hoài (14,5h) | Hoài soát báo cáo, slide, diễn tập; Vũ giữ demo/hướng dẫn. |

Capacity nhóm là 453,89h trong 90 ngày theo kịch bản Task03. Forecast CPM vượt hạn 3 tháng 7 ngày do chuỗi phụ thuộc và Capacity của các R trên các gói nối tiếp. Chưa có cơ sở ghi nhận crashing đã được nhóm thống nhất.

### 2.3 Đánh giá tiến độ theo mục tiêu 3 tháng

Mục tiêu 3 tháng tính từ 23/12/2026 là **23/03/2027**. CPM hiện tại dự báo hoàn thành **30/03/2027**, chậm 7 ngày. Vì vậy đây là forecast cần xử lý, chưa phải baseline khả thi đã được chốt.

| Phương án | Tác động cần lượng hóa | Trạng thái |
|---|---|---|
| Fast Tracking | Cho phép làm song song tại các quan hệ SS/FF đã nêu trong PDM, với đầu ra trung gian và kiểm tra rework cụ thể. | Đã được mô hình hóa ở #22–#24 và #26–#28; lịch hiện tại vẫn kết thúc 30/03. |
| Crashing | Bổ sung người/giờ cho các công việc găng, giữ nguyên PERT Effort và tính lại duration theo capacity của từng người. | Chưa có phương án giờ/người được xác nhận để ghi nhận số ngày rút. |
| Kết hợp | Chỉ chốt sau khi nhóm xác nhận năng lực thành viên, điểm bàn giao và số ngày tiết kiệm qua CPM. | Cần xử lý ít nhất 7 ngày trên đường găng để đạt 23/03. |

Không lấy lại kịch bản cũ hạn 09/01/2027. Cũng không tự giảm Effort hoặc coi hỗ trợ đã thống nhất ở Task03 là bằng chứng rằng duration chắc chắn giảm; cần xác nhận tải song song và chạy lại CPM.

#### Rủi ro rework khi làm song song

- **#22 với #24:** bộ test có thể cần sửa nếu contract thao tác CRUD thay đổi; cần chốt interface dùng cho test và dành lượt rà soát sau tích hợp.
- **#26 với #28:** báo cáo/demo có thể phải cập nhật theo kết quả kiểm thử; khóa cấu trúc trước, hoàn thiện kết luận và minh chứng sau khi có kết quả.
- **Crashing:** người hỗ trợ cần đầu việc tách biệt, người review và đầu ra bàn giao rõ để không tạo thêm tải phối hợp cho R chính.

### 2.4 Đường găng và điều kiện đạt hạn

Theo mạng hiện tại, chuỗi găng là:

`#15 → #16 → #17 → #18 → (#20, #21) → #22 → #24 → #26 → #27/#28`

Các quan hệ song song được mô hình hóa gồm `#22 → #24` theo SS+0/FF+0, `#26 → #28` theo SS+0 và `#27 → #28` theo FF+0. Những quan hệ này chỉ hợp lệ nếu có thể bàn giao đầu ra từng phần; nếu không, đổi sang FS và chạy lại CPM. Dù đã đưa các quan hệ đó vào mạng, forecast hiện tại vẫn là **30/03/2027**, nên phải xác định và tính được ít nhất 7 ngày nén bổ sung trước khi đặt ngày kết thúc 23/03 làm baseline.

## 3. Số liệu nhập vào GitHub Projects Roadmap

Các ngày trong bảng là forecast CPM, kết thúc sau hạn 3 tháng 7 ngày. Theo xác nhận của nhóm trưởng, Roadmap đã đồng bộ trên GitHub Project; ngày/Estimate/Phase/Milestone được giữ theo Project, label `critical-path` đã gắn cho các Issue găng. Ngày #28 và label #15 đã được sửa ngày 24/12/2026 để khớp bảng. Đây vẫn là forecast trễ hạn, chưa phải baseline đạt mục tiêu 23/03. Estimate là PERT Effort, không nhập D thay Estimate; giữ ngày thực tế của Issue Done.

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
| [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | `1.3.1` | 2026-12-23 | 2026-12-24 | Không gắn | In Review; còn 2h |
| [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | `1.3.2` | 2026-12-25 | 2027-01-01 | Không gắn | Theo trạng thái hiện tại |
| [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | `1.3.3` | 2026-12-23 | 2026-12-28 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | `1.3.4` | 2026-12-29 | 2027-01-04 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | `1.4.1` | 2027-01-05 | 2027-01-17 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | `1.4.2` | 2027-01-18 | 2027-02-04 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | `1.4.3` | 2027-02-05 | 2027-02-16 | Không gắn | Theo trạng thái hiện tại |
| [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | `1.4.4` | 2027-02-05 | 2027-02-17 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | `1.4.5` | 2027-02-05 | 2027-02-17 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | `1.4.6` | 2027-02-18 | 2027-03-02 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | `1.4.7` | 2027-01-18 | 2027-01-27 | Không gắn | Theo trạng thái hiện tại |
| [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | `1.5.1` | 2027-02-20 | 2027-03-02 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | `1.5.2` | 2027-03-03 | 2027-03-17 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | `1.5.3` | 2027-03-18 | 2027-03-30 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) | `1.5.4` | 2027-03-14 | 2027-03-30 | Gắn `critical-path` | Theo trạng thái hiện tại |

### Due date Milestone

| Milestone | Due date theo baseline |
|---|---|
| `1.1 Khởi tạo và quản lý phạm vi` | `2026-12-23` |
| `1.2 Nghiên cứu yêu cầu` | `2026-12-23` |
| `1.3 Phân tích thiết kế` | `2027-01-04` forecast |
| `1.4 Prototype AI` | `2027-03-02` forecast |
| `1.5 Kiểm thử và bàn giao` | `2027-03-30` forecast; hạn mục tiêu `2027-03-23` |

### 3.2 Điều kiện cập nhật Roadmap theo hạn 3 tháng

| Trạng thái | Due date `1.5 Kiểm thử và bàn giao` | Cách xử lý |
|---|---|---|
| Forecast CPM hiện tại | **30/03/2027** | Chậm 7 ngày so với mục tiêu 23/03; Project đang phản ánh forecast này. |
| Sau khi nhóm chốt nén tối thiểu 7 ngày | Tối đa **23/03/2027** | Chạy lại CPM trước, rồi đồng bộ ngày Issue và milestone. |
| Nếu chưa có phương án nén khả thi | Chưa chốt | Ghi rõ rủi ro trễ và xin quyết định về nguồn lực/phạm vi/hạn; không tự sửa ngày để khớp mục tiêu. |

Khi cập nhật Project, không ghi Duration D vào trường Estimate. Estimate vẫn là PERT Effort; chỉ cập nhật Start date, Target date, trạng thái và quan hệ/rework risk trong ghi chú hoặc Issue.

## 4. Cách nén tiến độ và điều kiện

- CPM hiện forecast hoàn thành **30/03/2027**, vượt hạn 3 tháng **7 ngày**. Nhóm cần xác nhận biện pháp rút tối thiểu 7 ngày trên đường găng trước khi có thể chốt lịch 23/03.

- **Fast Tracking:** #24 test design bắt đầu khi #19–#21 và #23 ổn định, đồng thời với phần CRUD #22; test case CRUD được chốt cùng #22. Có thể phải sửa test nếu contract đổi.
- **Fast Tracking:** #28 soạn báo cáo/hướng dẫn trong lúc #26/#27 chạy; bản cuối chờ kết quả #27. Có thể phải cập nhật tài liệu sau test.
- **Crashing:** phần hỗ trợ 42,4h đã có phân công cụ thể trong Task03. Muốn rút thêm thời lượng cần chỉ rõ WBS, người hỗ trợ, số giờ và ảnh hưởng đến các Issue song song; không giảm PERT E và không tự đổi R.
- Nếu nhóm không thể duy trì capacity/đội hình hoặc không đồng ý overlap, phải tính lại D, CPM, Gantt và Project dates trước khi chốt baseline.

## 5. Bằng chứng Roadmap

Sau khi nhập thủ công Start/Target date, Milestone due date và label, mở Roadmap ở chế độ hiển thị các trường trên rồi lưu ảnh tại `projects/01-nckh/04-lich-bieu-va-duong-gang/images/roadmap_baseline.png`. Ảnh chưa được tạo vì cần chụp trạng thái thật từ GitHub Project.
