# 01. Quan hệ phụ thuộc và quy đổi thời lượng — phương án hạn 3 tháng

**Nhóm/lớp:** `nhom08-66httt1`
**Ngày bắt đầu baseline phục hồi:** 23/12/2026
**Hạn hoàn thành 3 tháng:** 23/03/2027
**PERT đầu vào:** Task03; tổng 328,6 giờ theo các dòng (tổng hợp Task03 ghi 328,5 giờ, chênh 0,1 giờ được giữ nguyên).

## 1. Quy ước lịch và nguồn lực

Đây là phương án phục hồi nhắm hạn **23/03/2027**, tính từ **23/12/2026**; chưa phải baseline khả thi vì CPM hiện vượt hạn 7 ngày. Không thay đổi PERT/Estimate. #11 và #12 đã Done; #13 còn 2 giờ review/sửa theo thông tin hiện có. Vì vậy Demand còn lại là **200,3 giờ**. Các WBS #1–#12 được xem là hoàn tất; ngày của chúng trong Gantt là mốc lịch sử/Project để trình bày, cần giữ ngày thực tế nếu Project đã ghi khác.

Capacity được đồng bộ với giả định Task03: **47,07 giờ rảnh/tuần của cả nhóm × Focus Factor 0,75 × 90/7 ngày = 453,89 giờ**. Đây là Capacity kế hoạch, chưa phải lịch rảnh thực tế đã được cả nhóm xác nhận. So với Demand PERT còn lại 200,3 giờ, mức sử dụng tổng thể là **44,1%**; không suy ra rằng mọi WBS đều hoàn thành đúng hạn, vì quan hệ phụ thuộc và người R tạo giới hạn cho đường găng. Phân công hỗ trợ 42,4 giờ giữ nguyên theo Task03. Không chia Effort cho 8 giờ/ngày.

`D` trong bảng dưới là thời lượng lịch ước tính từ Effort còn lại của từng người trong WBS sau khi áp dụng đúng phần hỗ trợ Task03. Quy đổi dùng `giờ hiệu dụng/ngày = giờ rảnh/tuần × 0,75 / 7`; với WBS có người hỗ trợ, thời lượng là số ngày nguyên nhỏ nhất đủ cho cả phần của R và phần hỗ trợ, với giả định hai phần có thể làm song song. Nếu đầu ra hỗ trợ phải chờ tuần tự R, cần tăng D và chạy lại CPM. `E` vẫn là PERT Effort toàn WBS, không bị giảm. CPM hiện cho thời lượng đường găng 98 ngày lịch, vượt hạn 3 tháng 7 ngày; cần nhóm chốt thêm biện pháp nén trước khi gọi đây là baseline khả thi. Các quan hệ dùng FS lag 0 trừ chỗ ghi SS/FF ở #24 và #28.

| WBS | Issue | Gói công việc | R | Người trực tiếp | E (h) | Capacity lập lịch | D (ngày) | Tiền nhiệm | Lý do phụ thuộc |
|---|---:|---|---|---|---:|---:|---:|---|---|
| `1.1.1` | [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) | Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git | Nguyễn Lê Anh Vũ (R theo RACI Task01) | Nguyễn Thị Thu Hoài (Assignee/thực hiện theo xác nhận PM) | 3,2 | Đã Done | 3 | — (khởi đầu) | Điểm bắt đầu: kiểm tra kho và chuẩn Git mở các việc quản trị; giữ RACI, ghi đúng người thực hiện thực tế. |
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
| `1.3.1` | [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động | Nguyễn Hải Nam | Nguyễn Hải Nam | 7,3 | Còn 2h; D=2 ngày theo CPM, cần kiểm tra lịch Nam | 2 | `1.2.4` FS+0d | Luồng bám yêu cầu và ranh giới dữ liệu. |
| `1.3.2` | [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | Thiết kế wireframe responsive cho màn hình nhập và kết quả AI | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (3,3h) | 12,3 | Vũ 11,34h/tuần; Vân 8h/tuần; FF 0,75 | 8 | `1.2.3`, `1.2.4`, `1.3.1` FS+0d | Thiết kế giao diện cần yêu cầu, đầu ra dữ liệu và luồng giáo viên đã xác định; wireframe có thể bắt đầu khi #11/#12 ổn định. |
| `1.3.3` | [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | Lập sơ đồ chức năng và mô hình dữ liệu/luồng xử lý | Dương Việt Anh | Dương Việt Anh + Nguyễn Hải Nam (6h) | 10,2 | Việt Anh 9,73h/tuần; Nam 10h/tuần; FF 0,75 | 6 | `1.2.4` FS+0d | Sơ đồ chức năng/dữ liệu dựa trên yêu cầu truy vết. |
| `1.3.4` | [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | Đề xuất và xác nhận kiến trúc Web, tích hợp AI và công nghệ | Dương Việt Anh | Dương Việt Anh + Nguyễn Hải Nam (6,6h) | 10,3 | Việt Anh 9,73h/tuần; Nam 10h/tuần; FF 0,75 | 7 | `1.3.3` FS+0d | Kiến trúc cần mô hình chức năng, dữ liệu và giao tiếp. |
| `1.4.1` | [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | Dựng khung ứng dụng theo stack đã được nhóm xác nhận | Dương Việt Anh | Dương Việt Anh | 12,7 | Việt Anh 9,73h/tuần x FF 0,75 | 13 | `1.3.4` FS+0d | Khởi tạo code theo kiến trúc/stack đã xác nhận. |
| `1.4.2` | [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | Xây dựng giao diện nhập ngữ cảnh và hiển thị bản nháp | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ | 21 | Vũ 11,34h/tuần x FF 0,75 | 18 | `1.3.2` FS+0d, `1.4.1` FS+0d | Hai đầu vào chính là wireframe và khung ứng dụng; hai đầu ra này phải sẵn sàng. |
| `1.4.3` | [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | Tạo bản nháp kế hoạch bài dạy từ ngữ cảnh giáo viên | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (2h) | 15,7 | Vũ 11,34h/tuần; Vân 8h/tuần; FF 0,75 | 12 | `1.3.1` FS+0d, `1.4.2` FS+0d | Tạo bản nháp cần luồng nghiệp vụ/UI; Vân hỗ trợ kiểm tra đầu ra. |
| `1.4.4` | [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | Tạo dàn ý hoặc nội dung bản nháp bài giảng | Dương Việt Anh | Dương Việt Anh | 12,7 | Việt Anh 9,73h/tuần x FF 0,75 | 13 | `1.3.1` FS+0d, `1.4.2` FS+0d | Tạo bài giảng cần luồng nghiệp vụ/UI; Vân chuẩn bị kiểm thử. |
| `1.4.5` | [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | Tạo gợi ý hoạt động chuyên môn theo chủ đề và mục tiêu | Dương Việt Anh | Dương Việt Anh | 12,7 | Việt Anh 9,73h/tuần x FF 0,75 | 13 | `1.3.1` FS+0d, `1.4.2` FS+0d | Gợi ý hoạt động cần luồng nghiệp vụ/UI; Vân chuẩn bị kiểm thử. |
| `1.4.6` | [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | Tích hợp thao tác xem, chỉnh sửa, lưu hoặc loại bỏ bản nháp | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (3h) | 18,7 | Vũ 11,34h/tuần; Vân 8h/tuần; FF 0,75 | 13 | `1.4.3`, `1.4.4`, `1.4.5` FS+0d | Tích hợp CRUD cần các nhánh tạo bản nháp #19/#20/#21. |
| `1.4.7` | [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | Tích hợp dịch vụ AI an toàn và xử lý lỗi/giới hạn API | Dương Việt Anh | Dương Việt Anh + Nguyễn Cẩm Vân (7h) | 16,7 | Việt Anh 9,73h/tuần; Vân 8h/tuần; FF 0,75 | 10 | `1.4.1`, `1.3.4` FS+0d | Tích hợp AI cần kiến trúc/khung ứng dụng; Vân hỗ trợ kiểm tra lỗi API. |
| `1.5.1` | [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | Lập bộ kiểm thử cho ba luồng và các ca lỗi chính | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 9,3 | Vân 8h/tuần x FF 0,75 | 11 | `1.4.3`, `1.4.4`, `1.4.5`, `1.4.7` FS+0d; `1.4.6` SS+0/FF+0 | Test design bắt đầu song song với #22 sau khi #19–#21 và #23 có đầu ra ổn định; chốt cùng #22 theo SS+0/FF+0. |
| `1.5.2` | [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | Thực thi kiểm thử chức năng và lưu kết quả có minh chứng | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 12,7 | Vân 8h/tuần x FF 0,75 | 15 | `1.5.1` FS+0d | Thực thi test theo test plan. |
| `1.5.3` | [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | Đánh giá chất lượng, giới hạn AI và tổng hợp cải tiến | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 10,3 | Vân 8h/tuần x FF 0,75 | 13 | `1.5.2` FS+0d | Đánh giá dựa trên kết quả test. |
| `1.5.4` | [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) | Hoàn thiện báo cáo, hướng dẫn, demo và bàn giao | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + Nguyễn Thị Thu Hoài (14,5h) | 23 | Vũ 11,34h/tuần; Hoài 8h/tuần; FF 0,75 | 17 | `1.1.7` FS+0d; `1.5.2` SS+0; `1.5.3` FF+0 | Bản báo cáo/demo được soạn song song với kiểm thử; bản cuối nhận kết quả đánh giá #27 theo FF+0. |

## 3. Ghi chú về trạng thái và quan hệ

- #11 (1.2.3) và #12 (1.2.4) đã Done theo xác nhận của nhóm trưởng. Vì vậy chúng là điều kiện đầu vào đã thỏa cho lịch phục hồi; không còn tính Effort vào Demand còn lại.
- #13 (1.3.1) đang In Review, còn 2 giờ. #14 (1.3.2) chờ #11, #12 và đầu ra luồng giáo viên #13; #15–#17 tạo nhánh mô hình/kiến trúc chạy song song.
- #24 bắt đầu test design song song với #22 sau khi #19–#21 và #23 có đầu ra ổn định; kết thúc không sớm hơn #22 (SS+0/FF+0). Nếu chưa đủ hợp đồng giao diện/API thì chuyển về FS và tính lại.
- #28 bắt đầu soạn báo cáo khi #26 đang kiểm thử; bản bàn giao cuối chờ kết quả #27 (SS+0 với #26, FF+0 với #27). Đây là fast-track có rủi ro chỉnh sửa tài liệu.
- Issue cũ #4 và #25 không thuộc 26 WBS hiện hành, không đưa vào lịch.

## 4. Kết quả rà PDM nhánh nghiên cứu, yêu cầu (`1.1.2–1.3.1`)

**Người rà:** Nguyễn Hải Nam (BA). **Ngày rà:** 24/12/2026. **Phạm vi:** #2, #6, #9–#13.

### 4.1. Quan hệ phụ thuộc

| Quan hệ | Đầu ra được bàn giao | Kết luận |
|---|---|---|
| `1.1.1` → `1.1.2` | Kho và danh sách thành viên đã kiểm tra | Giữ FS+0 |
| `1.1.2` → `1.1.3` | Bối cảnh, mục tiêu SMART, bên liên quan | Giữ FS+0 |
| `1.1.3` → `1.2.1` | Phạm vi ba luồng AI để giới hạn nội dung nghiên cứu | Giữ FS+0 |
| `1.1.2` → `1.2.2` | Đối tượng và mục tiêu để soạn câu hỏi khảo sát | Giữ FS+0; chạy song song với `1.1.3`, `1.2.1` |
| `1.2.1`, `1.2.2` → `1.2.3` | Kết quả nghiên cứu và khảo sát | Giữ FS+0 cho bản chốt; thực tế có làm gối đầu, xem 4.2 |
| `1.2.3` → `1.2.4` | Danh mục yêu cầu có mã FR/NFR | Giữ FS+0, không đảo chiều |
| `1.2.4` → `1.3.1` | Trường đầu vào/đầu ra, ranh giới dữ liệu | Giữ FS+0 |

Nhánh này không có vòng lặp, không có nút mồ côi và không phải thêm hay bỏ cạnh nào.

### 4.2. Giải trình #11 và #12

- **Vì sao #12 đóng trước #11:** bản đặc tả đầu tiên của #11 (commit `d7f6e7a`) và tài liệu #12 (commit `575262f`) cùng được đưa lên ngày 10/12/2026. #12 chỉ cần danh mục mã yêu cầu của #11, không cần chờ nhóm xác nhận mức ưu tiên MoSCoW. Vì vậy trạng thái trên Project không mâu thuẫn với cạnh `1.2.3 → 1.2.4`.
- **Khảo sát về sau bản nháp đặc tả:** #11 được soạn nháp ngày 10/12, còn kết quả khảo sát #10 được tổng hợp và đối chiếu vào đặc tả ngày 15/12 (commit `ff91779`). Khảo sát không phát sinh yêu cầu mới, chỉ đề xuất nâng `FR-ED-05` lên Must. Đây là làm gối đầu khi thực hiện; mạng kế hoạch vẫn giữ FS.
- **Trạng thái #11:** lịch dùng Done theo xác nhận của nhóm trưởng. Tại ngày rà, Issue #11 trên GitHub **vẫn mở**; cần đóng Issue để khớp với baseline.

### 4.3. Phần còn lại của #13

- Theo cập nhật của nhóm trưởng, #13 đang In Review và còn **2 giờ** rà soát/sửa; phần việc chính đã được thực hiện. Giữ nguyên PERT toàn gói, chỉ đưa 2 giờ còn lại vào Demand còn lại.
- Lịch CPM hiện đặt #13 vào **23–24/12/2026**. Đây là forecast theo năng lực kế hoạch Task03, không phải xác nhận rằng Nam đã dành được đúng số giờ trong hai ngày đó.
- Rà soát của Nam ghi nhận tại 17/12 còn 6 giờ rảnh toàn kỳ, tương đương 4,5 giờ tập trung; sau 2 giờ cho #13 còn 2,5 giờ. Vì vậy cần kiểm tra lịch khả dụng thực tế của Nam trước khi dùng forecast làm cam kết. Nếu #13 không hoàn tất đúng lịch, dời các việc phụ thuộc và chạy lại CPM.

### 4.4. Kiểm tra thời lượng và ngày

Bảng dưới đây đối chiếu cách tính của bản lịch 22/12 với dữ liệu lịch sử; công thức dùng giả định 10,95 giờ tập trung/tuần và không thay cho duration CPM mới. Riêng #13, CPM hiện tại dùng 2 ngày lịch cho 2 giờ còn lại:

| WBS | Issue | E (h) | D tính lại | D trong bảng | Gantt lịch sử kết thúc | Issue đóng thực tế |
|---|---:|---:|---:|---:|---|---|
| `1.1.2` | #2 | 8,3 | 6 | 6 | 02/12/2026 | 10/12/2026 |
| `1.1.3` | #6 | 9,2 | 6 | 6 | 08/12/2026 | 10/12/2026 |
| `1.2.1` | #9 | 9,3 | 6 | 6 | 14/12/2026 | 12/12/2026 |
| `1.2.2` | #10 | 12,7 | 9 | 9 | 11/12/2026 | 16/12/2026 |
| `1.2.3` | #11 | 12,3 | 8 | 8 | 22/12/2026 | Đang mở |
| `1.2.4` | #12 | 6,3 | 5 | 2 | 24/12/2026 | 15/12/2026 |
| `1.3.1` | #13 | 7,3 | 5 (cả gói) | 2 (phần còn 2h) | 24/12/2026 | Đang mở |

Ngày Gantt ở bảng là đối chiếu lịch sử, không dùng làm ngày đóng Issue. #12 đã Done; D=2 ở lịch cũ chỉ là mốc trình bày. Với #13, lịch CPM mới dùng D=2 cho 2 giờ còn lại. Ngày đóng Issue lấy theo giờ Việt Nam; khi nhập Roadmap nên giữ ngày thực tế.

### 4.5. Đối chiếu sức chứa và phân công hỗ trợ

1. **Sức chứa của Nam:** dữ liệu Task03 được rà soát ngày 17/12 ghi 6 giờ rảnh còn lại cho toàn kỳ (4,5 giờ sau Focus Factor). Con số này không tương thích với giả định 10 giờ rảnh/tuần đang được dùng trong một số dòng lập lịch Task04. Do đó, Capacity nhóm 453,89 giờ là kịch bản tính toán từ dữ liệu Task03, chưa thể dùng thay cho xác nhận lịch cá nhân của Nam.
2. **Phân công hỗ trợ:** Task03 đã phân Nam hỗ trợ #15 (6 giờ) và #16 (6,6 giờ). Task04 giữ đúng phân công đó. Không chuyển Nam sang #17; nếu nhóm muốn đổi người hoặc giờ hỗ trợ, cần cập nhật đồng bộ Task03, RACI và GitHub Project trước khi chốt lại duration.
3. **Việc cần làm trước khi gọi lịch là baseline khả thi:** Nam xác nhận lại phần hỗ trợ #15/#16 còn hiệu lực và số giờ có thể dành trong từng khoảng lịch; sau đó tính lại duration cá nhân và CPM nếu số liệu khác. Các thành viên khác cũng xác nhận lịch theo kế hoạch của mình.
