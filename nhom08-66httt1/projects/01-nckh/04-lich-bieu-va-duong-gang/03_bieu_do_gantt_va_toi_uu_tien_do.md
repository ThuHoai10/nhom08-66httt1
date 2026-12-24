# 03. Gantt, nén tiến độ và đồng bộ Roadmap — baseline 09/01/2027

- **Người phụ trách:** Nguyễn Cẩm Vân (QA/Risk)

## 1. Baseline phục hồi

Baseline recovery bắt đầu **23/12/2026** và kết thúc **09/01/2027**. #11 và #12 đã Done; #13 còn 2h. Demand còn lại **200,3h**. Để lịch khả thi, phương án cần khoảng **26 giờ rảnh/người/tuần**, Focus Factor 0,75. Capacity = **250,7h**, buffer = **50,4h**, utilization = **79,9%**. Đây là giả định lập lịch cần nhóm duy trì; nếu giờ rảnh thấp hơn hoặc không phân công hỗ trợ đúng thì ngày 09/01 không còn được bảo đảm.

Các ngày #1–#12 là mốc lịch sử lập lịch để trình bày trạng thái Done và đã xếp theo quan hệ phụ thuộc; nếu ngày thực tế trên Project khác thì giữ ngày thực tế. #1–#12 đã xong nên duration lịch sử không dùng để tính mạng phục hồi còn lại. Các ngày #13–#28 là baseline phục hồi. Gantt dùng ngày lịch, tính cả ngày bắt đầu và kết thúc; cột Target Date nhập đúng ngày kết thúc trong bảng.

```mermaid
gantt
  title Schedule Baseline phục hồi — kết thúc 09/01/2027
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
  1.3.1 #13 Mô tả luồng giáo viên : active, t13, 2026-12-23, 1d
  1.3.2 #14 Wireframe responsive : t14, 2026-12-24, 2d
  1.3.3 #15 Sơ đồ chức năng và mô hình dữ liệu : crit, t15, 2026-12-23, 1d
  1.3.4 #16 Kiến trúc Web, AI và công nghệ : crit, t16, 2026-12-24, 2d
  1.4.1 #17 Dựng khung ứng dụng : crit, t17, 2026-12-26, 2d
  section 1.4 Prototype AI
  1.4.2 #18 Giao diện nhập và hiển thị bản nháp : crit, t18, 2026-12-28, 3d
  1.4.3 #19 Tạo bản nháp kế hoạch bài dạy : crit, t19, 2026-12-31, 3d
  1.4.4 #20 Tạo nội dung bản nháp bài giảng : crit, t20, 2026-12-31, 3d
  1.4.5 #21 Gợi ý hoạt động chuyên môn : crit, t21, 2026-12-31, 3d
  1.4.6 #22 CRUD bản nháp : crit, t22, 2027-01-03, 3d
  1.4.7 #23 Tích hợp dịch vụ AI và xử lý lỗi : t23, 2026-12-28, 3d
  1.5.1 #24 Lập bộ kiểm thử : crit, t24, 2027-01-03, 3d
  section 1.5 Kiểm thử và bàn giao
  1.5.2 #26 Thực thi kiểm thử : crit, t26, 2027-01-06, 2d
  1.5.3 #27 Đánh giá chất lượng AI : crit, t27, 2027-01-08, 2d
  1.5.4 #28 Báo cáo, hướng dẫn, demo và bàn giao : crit, t28, 2027-01-06, 4d
```

**Đường găng phần còn lại:** #15 → #16 → #17 → #18 → (#19, #20, #21) → #22 → #24 → #26 → #27/#28. Các Issue cần label `critical-path`: **#15, #16, #17, #18, #19, #20, #21, #22, #24, #26, #27, #28**. #27 và #28 kết thúc cùng ngày; #28 soạn báo cáo song song và chờ #27 chốt kết quả (FF+0).

## 2. Đội hình thực hiện để đáp ứng D

Đây là tải đề xuất trong baseline. Assignee R hiện tại vẫn chịu trách nhiệm; người hỗ trợ cần được nhóm trưởng thêm/cập nhật trên Project nếu nhóm đồng ý. Tải đồng thời phải được chia sao cho không thành viên nào vượt 26 giờ rảnh/tuần.

| Issue | Effort còn lại | Đội hình lập lịch | Ghi chú |
|---:|---:|---|---|
| #13 | 2,0h | Nguyễn Hải Nam | Chốt review/sửa |
| #14 | 12,3h | Vũ, Vân, Hoài | Song song nhánh #15–#17 |
| #15 | 10,2h | Việt Anh, Vân, Hoài, Vũ | Pair work một ngày; không lấy giờ của Nam đang chốt #13 |
| #16 | 10,3h | Việt Anh, Nam | Sau #15 |
| #17 | 12,7h | Việt Anh, Vũ, Nam | Sau #16 |
| #18 | 21,0h | Cả nhóm, chia nhỏ UI/kiểm tra | Sau #14 và #17 |
| #19 | 15,7h | Cả nhóm | Cùng cửa sổ với #20/#21 |
| #20 | 12,7h | Cả nhóm | Cùng cửa sổ với #19/#21 |
| #21 | 12,7h | Cả nhóm | Cùng cửa sổ với #19/#20 |
| #22 | 18,7h | Cả nhóm | CRUD sau các nhánh tạo bản nháp |
| #23 | 16,7h | Cả nhóm, chia API/mock/test | Chạy song song #18 sau #17 |
| #24 | 9,3h | Cả nhóm | Test design song song #22, chốt cùng #22 |
| #26 | 12,7h | Cả nhóm | Sau #24 |
| #27 | 10,3h | Cả nhóm | Sau #26 |
| #28 | 23,0h | Cả nhóm | Soạn trong lúc test; final sau #27 |

Tải gộp theo các cửa sổ song song cao nhất là #19–#21: `41,1/3 = 13,7h tập trung/ngày`; capacity nhóm theo giả định 26h rảnh/người/tuần là `26 × 0,75 × 5 / 7 = 13,93h/ngày`. Các cửa sổ khác thấp hơn: #18+#23 = 12,57h/ngày; #26+#28 = 12,10h/ngày. Cách chia nội bộ phải giữ tải từng người trong giới hạn này.

### 2.3 Phân tích kịch bản trễ 7 ngày — chuỗi kiểm thử và bàn giao

Nếu chuỗi #24 → #26 → #27/#28 bị trễ **7 ngày**, ngày kết thúc sẽ dịch từ **09/01/2027** sang **16/01/2027**. Để giữ ngày 09/01, cần rút đúng **7 ngày** bằng Fast Tracking; Crashing có thể hỗ trợ nhưng không đủ nếu dùng riêng.

| Phương án | Cách lượng hóa | Ngày rút ngắn | Kết quả |
|---|---|---:|---|
| **Fast Tracking** | #24 bắt đầu cùng #22 theo quan hệ SS+0/FF+0, rút 3 ngày; #28 bắt đầu cùng #26 và kết thúc cùng #27 theo SS+0/FF+0, rút 4 ngày. | **7 ngày** | Đưa kết thúc về **09/01**. |
| **Crashing minh họa** | Rút #24 từ 3→2 ngày, #26 từ 2→1 ngày, #27 từ 2→1 ngày và #28 từ 4→3 ngày. | **4 ngày** | Chỉ đưa kết thúc về **12/01**; không đủ để bù trễ 7 ngày nếu dùng riêng. |

Crashing ở bảng trên là kịch bản tính toán, không phải mệnh lệnh giảm duration. Nhóm phải xác nhận đầu ra trung gian, năng lực hỗ trợ và risk rework trước khi áp dụng; không giảm PERT Effort.

#### Tải theo chuỗi kiểm thử

| Cửa sổ | Effort/ngày theo baseline | Capacity/ngày | Đánh giá |
|---|---:|---:|---|
| #24 + #22 | `9,3/3 + 18,7/3 = 9,33h/ngày` | 13,93h/ngày | Còn 4,60h/ngày; phù hợp. |
| #26 + #28 | `12,7/2 + 23/4 = 12,10h/ngày` | 13,93h/ngày | Còn 1,83h/ngày; phù hợp nhưng rất sát. |
| #27 + #28 | `10,3/2 + 23/4 = 10,90h/ngày` | 13,93h/ngày | Còn 3,03h/ngày; phù hợp. |

Nếu crash #26 từ 2→1 ngày và #28 từ 4→3 ngày, tải cùng cửa sổ tăng lên `12,7 + 23/3 = 20,37h/ngày`, vượt Capacity 13,93h/ngày. Tương tự, #27 + #28 sau crash là `10,3 + 23/3 = 17,97h/ngày`, cũng vượt Capacity. Vì vậy không nên crash #26/#27 và #28 đồng thời trong cùng một cửa sổ; cần ưu tiên Fast Tracking hoặc bổ sung người ngoài Capacity đã thống nhất.

#### Rủi ro rework sau nén

- **#24 với #22:** test case có thể phải viết lại nếu contract UI/API của #22 thay đổi. Cần giữ một lượt rà soát test và 1–2 ngày dự phòng để sửa test.
- **#28 với #26/#27:** tài liệu, hướng dẫn và demo có thể phải cập nhật sau kết quả test. Cần khóa nội dung chính trước, nhưng giữ 1–2 ngày để chỉnh lại minh chứng và kịch bản demo.
- **Crashing:** tăng người hỗ trợ có thể làm tăng lỗi giao tiếp nếu không có người QA kiểm soát. Vân vẫn giữ vai trò tổng hợp kết quả QA; BA/Dev chỉ hỗ trợ chạy hồi quy theo checklist.

### 2.4 Đường găng mới sau Fast Tracking

Sau khi áp dụng quan hệ SS/FF có điều kiện, đường găng vẫn đi qua các Issue:

`#15 → #16 → #17 → #18 → (#19, #20, #21) → #22 → #24 → #26 → #27/#28`

Các quan hệ mới cần theo dõi là:

- `#22 → #24` theo **SS+0/FF+0**: #24 cùng bắt đầu với #22 và phải kết thúc không muộn hơn #22.
- `#26 → #28` theo **SS+0**: #28 bắt đầu cùng #26.
- `#27 → #28` theo **FF+0**: #28 không được bàn giao trước khi #27 kết thúc.

Với cấu trúc này, #27 và #28 kết thúc cùng ngày **09/01/2027**. Nếu quan hệ SS/FF không được đảm bảo, phải chuyển về FS và tính lại CPM; lúc đó ngày 09/01 không còn được bảo đảm.

## 3. Số liệu nhập vào GitHub Projects Roadmap

Nhập `Start date` và `Target date` theo bảng. Với #11/#12 đã Done, nếu Project đang lưu ngày thực tế khác thì không ghi đè ngày thực tế bằng mốc lịch giả định. Nếu trường ngày đang trống, dùng ngày bảng làm mốc baseline. Tạo label repository `critical-path` một lần rồi gắn cho các Issue có ghi “Gắn”. Estimate vẫn là PERT Effort; không nhập D thay Estimate.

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
| [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | `1.3.1` | 2026-12-23 | 2026-12-23 | Không gắn | In Review; còn 2h |
| [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | `1.3.2` | 2026-12-24 | 2026-12-25 | Không gắn | Theo trạng thái hiện tại |
| [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | `1.3.3` | 2026-12-23 | 2026-12-23 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | `1.3.4` | 2026-12-24 | 2026-12-25 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | `1.4.1` | 2026-12-26 | 2026-12-27 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | `1.4.2` | 2026-12-28 | 2026-12-30 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | `1.4.3` | 2026-12-31 | 2027-01-02 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | `1.4.4` | 2026-12-31 | 2027-01-02 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | `1.4.5` | 2026-12-31 | 2027-01-02 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | `1.4.6` | 2027-01-03 | 2027-01-05 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | `1.4.7` | 2026-12-28 | 2026-12-30 | Không gắn | Theo trạng thái hiện tại |
| [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | `1.5.1` | 2027-01-03 | 2027-01-05 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | `1.5.2` | 2027-01-06 | 2027-01-07 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | `1.5.3` | 2027-01-08 | 2027-01-09 | Gắn `critical-path` | Theo trạng thái hiện tại |
| [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) | `1.5.4` | 2027-01-06 | 2027-01-09 | Gắn `critical-path` | Theo trạng thái hiện tại |

### Due date Milestone

| Milestone | Due date theo baseline |
|---|---|
| `1.1 Khởi tạo và quản lý phạm vi` | `2026-12-23` |
| `1.2 Nghiên cứu yêu cầu` | `2026-12-23` |
| `1.3 Phân tích thiết kế` | `2026-12-27` |
| `1.4 Prototype AI` | `2027-01-05` |
| `1.5 Kiểm thử và bàn giao` | `2027-01-09` |

### 3.2 Điều kiện cập nhật Roadmap khi xảy ra trễ 7 ngày

| Trạng thái | Due date `1.5 Kiểm thử và bàn giao` | Cách xử lý |
|---|---|---|
| Baseline hiện hành | **09/01/2027** | Giữ lịch, áp dụng Fast Tracking có điều kiện. |
| Nếu lịch thật trễ 7 ngày | **16/01/2027** | Cập nhật milestone tạm thời, ghi rõ nguyên nhân và ngày trễ. |
| Sau Fast Tracking 7 ngày | **09/01/2027** | Giữ target ban đầu; cập nhật quan hệ SS/FF và ghi rework risk. |
| Nếu chỉ dùng Crashing 4 ngày | **12/01/2027** | Chưa đủ để giữ 09/01; cần thêm Fast Tracking hoặc điều chỉnh phạm vi. |

Khi cập nhật Project, không ghi Duration D vào trường Estimate. Estimate vẫn là PERT Effort; chỉ cập nhật Start date, Target date, trạng thái và quan hệ/rework risk trong ghi chú hoặc Issue.

## 4. Cách nén tiến độ và điều kiện

- **Fast Tracking:** #24 test design bắt đầu khi #19–#21 và #23 ổn định, đồng thời với phần CRUD #22; test case CRUD được chốt cùng #22. Có thể phải sửa test nếu contract đổi.
- **Fast Tracking:** #28 soạn báo cáo/hướng dẫn trong lúc #26/#27 chạy; bản cuối chờ kết quả #27. Có thể phải cập nhật tài liệu sau test.
- **Crashing:** tăng người hỗ trợ theo bảng ở mục 2; không giảm PERT E. Mỗi người phải giữ tải trong capacity lập lịch 26 giờ rảnh/tuần và FF 0,75.
- Nếu nhóm không thể duy trì capacity/đội hình hoặc không đồng ý overlap, phải tính lại D, CPM, Gantt và Project dates trước khi chốt baseline.

## 5. Bằng chứng Roadmap

Sau khi nhập thủ công Start/Target date, Milestone due date và label, mở Roadmap ở chế độ hiển thị các trường trên rồi lưu ảnh tại `projects/01-nckh/04-lich-bieu-va-duong-gang/images/roadmap_baseline.png`. Ảnh chưa được tạo vì cần chụp trạng thái thật từ GitHub Project.
