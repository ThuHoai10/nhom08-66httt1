# 01. Quan hệ phụ thuộc và quy đổi thời lượng — phương án hạn 3 tháng

**Nhóm/lớp:** `nhom08-66httt1`
**Ngày bắt đầu baseline phục hồi:** 23/12/2026
**Hạn hoàn thành 3 tháng:** 23/03/2027
**PERT đầu vào:** Task03; tổng baseline công bố **328,5 giờ**. Bảng chi tiết có sai số làm tròn 0,1 giờ; CPM dùng các giá trị từng WBS, còn tổng nguồn lực giữ số tổng hợp 328,5 giờ.

## 1. Quy ước lịch và nguồn lực

Đây là phương án phục hồi nhắm hạn **23/03/2027**, tính từ **23/12/2026**. #11 và #12 đã Done; #13 còn 2 giờ review/sửa theo thông tin hiện có. Demand còn lại theo tổng PERT trừ phần đã thực hiện là **200,3 giờ**. Các WBS #1–#12 được xem là hoàn tất; ngày của chúng trong Gantt là mốc lịch sử/Project để trình bày, cần giữ ngày thực tế nếu Project đã ghi khác.

Capacity kế hoạch dùng Task03: **47,07 giờ rảnh/tuần × Focus Factor 0,75 × 90/7 = 453,89 giờ**. Đây là giả định kế hoạch. Phương án cân bằng chuyển 64,55 giờ giữa R và người hỗ trợ, không làm tăng tổng PERT. Không chia Effort cho 8 giờ/ngày.

`D` là thời lượng lịch sau khi chia phần effort giữa R và người hỗ trợ, quy đổi theo `giờ hiệu dụng/ngày = giờ rảnh/tuần × 0,75 / 7`; giả định các phần độc lập làm song song. Nếu bàn giao phải tuần tự, cần tăng D và chạy lại CPM. `E` vẫn là PERT Effort toàn WBS. CPM theo phương án cân bằng kết thúc hết ngày **18/03/2027**, còn 4 ngày trước hạn. Các quan hệ dùng FS+0 trừ #22→#24 và #26/#27→#28 có SS/FF.

## 2. Bảng quan hệ phụ thuộc và thời lượng (26 WBS cấp 3)

| WBS | Issue | Gói công việc | R | Người trực tiếp | E (h) | Capacity lập lịch | D (ngày) | Tiền nhiệm | Lý do phụ thuộc |
|---|---:|---|---|---|---:|---:|---:|---|---|
| `1.1.1` | [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) | Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git | Nguyễn Lê Anh Vũ (R theo RACI Task01) | Nguyễn Thị Thu Hoài (Assignee/thực hiện theo xác nhận PM) | 3,2 | Đã Done | 3 | — (khởi đầu) | Điểm bắt đầu: kiểm tra kho và chuẩn Git mở các việc quản trị; giữ RACI, ghi đúng người thực hiện thực tế. |
| `1.1.2` | [#2](https://github.com/ThuHoai10/nhom08-66httt1/issues/2) | Chốt bối cảnh, mục tiêu SMART và các bên liên quan | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | 8,3 | Đã Done | 6 | `1.1.1` FS+0d | Cần kho và thông tin nhóm đã kiểm tra để chốt bối cảnh. |
| `1.1.3` | [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6) | Lập tuyên bố phạm vi ba luồng AI và tiêu chí nghiệm thu | Nguyễn Hải Nam | Nguyễn Hải Nam | 9,2 | Đã Done | 6 | `1.1.2` FS+0d | Phạm vi dựa trên bối cảnh, mục tiêu và stakeholder. |
| `1.1.4` | [#5](https://github.com/ThuHoai10/nhom08-66httt1/issues/5) | Phân rã WBS ba cấp và lập từ điển cho 26 gói công việc | Dương Việt Anh | Dương Việt Anh | 12,3 | Đã Done | 8 | `1.1.3` FS+0d | WBS phân rã phạm vi và tiêu chí nghiệm thu đã chốt. |
| `1.1.5` | [#3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3) | Lập RACI cho 26 gói và quy tắc kiểm soát phạm vi | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 8,2 | Đã Done | 6 | `1.1.4` FS+0d | RACI cần danh sách WBS cấp cuối ổn định. |
| `1.1.6` | [#7](https://github.com/ThuHoai10/nhom08-66httt1/issues/7) | Thiết lập quy trình Change Request và sổ theo dõi thay đổi | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ | 8,2 | Đã Done | 2 | `1.1.5` FS+0d | Quy trình CR cần phạm vi, mã WBS và vai trò RACI. |
| `1.1.7` | [#8](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) | Lập kế hoạch mốc, phân công, rủi ro và backlog dự án | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | 33,0 | Đã Done | 2 | `1.1.5` FS+0d | Backlog/mốc/phân công cần WBS và RACI; 5 người dự các buổi lập kế hoạch. |
| `1.2.1` | [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9) | Tổng hợp tài liệu nghiên cứu và giải pháp AI hỗ trợ giáo viên | Nguyễn Hải Nam | Nguyễn Hải Nam | 9,3 | Đã Done | 6 | `1.1.3` FS+0d | Nghiên cứu theo vấn đề và phạm vi đã xác định. |
| `1.2.2` | [#10](https://github.com/ThuHoai10/nhom08-66httt1/issues/10) | Khảo sát nhu cầu và khó khăn của giáo viên phổ thông | Nguyễn Hải Nam | Nguyễn Hải Nam | 12,7 | Đã Done | 9 | `1.1.2` FS+0d | Câu hỏi khảo sát cần bối cảnh, mục tiêu và đối tượng. |
| `1.2.3` | [#11](https://github.com/ThuHoai10/nhom08-66httt1/issues/11) | Đặc tả yêu cầu chức năng và phi chức năng có truy vết | Nguyễn Hải Nam | Nguyễn Hải Nam | 12,3 | Đã Done | 8 | `1.2.1` FS+0d, `1.2.2` FS+0d | Đặc tả cần kết quả nghiên cứu và khảo sát. |
| `1.2.4` | [#12](https://github.com/ThuHoai10/nhom08-66httt1/issues/12) | Chốt yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên | Nguyễn Hải Nam | Nguyễn Hải Nam | 6,3 | Đã Done | 2 | `1.2.3` FS+0d | Chốt dữ liệu theo yêu cầu truy vết. |
| `1.3.1` | [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động | Nguyễn Hải Nam | Nguyễn Hải Nam | 7,3 | Còn 2h; D=2 ngày theo CPM, cần kiểm tra lịch Nam | 2 | `1.2.4` FS+0d | Luồng bám yêu cầu và ranh giới dữ liệu. |
| `1.3.2` | [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | Thiết kế wireframe responsive cho màn hình nhập và kết quả AI | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (3,3h) | 12,3 | Vũ 11,34h/tuần; Vân 8h/tuần; FF 0,75 | 8 | `1.2.3`, `1.2.4`, `1.3.1` FS+0d | Thiết kế giao diện cần yêu cầu, đầu ra dữ liệu và luồng giáo viên đã xác định; wireframe có thể bắt đầu khi #11/#12 ổn định. |
| `1.3.3` | [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | Lập sơ đồ chức năng và mô hình dữ liệu/luồng xử lý | Dương Việt Anh | Dương Việt Anh + Nguyễn Cẩm Vân (6h) | 10,2 | Việt Anh 9,73h/tuần; Vân 8h/tuần; FF 0,75 | 7 | `1.2.4` FS+0d | Vân rà checklist truy vết và tính nhất quán; Việt Anh chốt thiết kế. |
| `1.3.4` | [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | Đề xuất và xác nhận kiến trúc Web, tích hợp AI và công nghệ | Dương Việt Anh | Dương Việt Anh + Nguyễn Lê Anh Vũ (6,6h) | 10,3 | Việt Anh 9,73h/tuần; Vũ 11,34h/tuần; FF 0,75 | 6 | `1.3.3` FS+0d | Vũ so sánh stack/API; Việt Anh spike và quyết định kiến trúc. |
| `1.4.1` | [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | Dựng khung ứng dụng theo stack đã được nhóm xác nhận | Dương Việt Anh | Dương Việt Anh | 12,7 | Việt Anh 9,73h/tuần x FF 0,75 | 13 | `1.3.4` FS+0d | Khởi tạo code theo kiến trúc/stack đã xác nhận. |
| `1.4.2` | [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | Xây dựng giao diện nhập ngữ cảnh và hiển thị bản nháp | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (3,3h) | 21 | Vũ 11,34h/tuần; Vân 8h/tuần; FF 0,75 | 15 | `1.3.2` FS+0d, `1.4.1` FS+0d | Vân rà validation/testability song song; Vũ giữ triển khai UI. |
| `1.4.3` | [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | Tạo bản nháp kế hoạch bài dạy từ ngữ cảnh giáo viên | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + Nguyễn Cẩm Vân (2h) | 15,7 | Vũ 11,34h/tuần; Vân 8h/tuần; FF 0,75 | 12 | `1.3.1` FS+0d, `1.4.2` FS+0d | Tạo bản nháp cần luồng nghiệp vụ/UI; Vân hỗ trợ kiểm tra đầu ra. |
| `1.4.4` | [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | Tạo dàn ý hoặc nội dung bản nháp bài giảng | Dương Việt Anh | Dương Việt Anh + Nguyễn Cẩm Vân (6h) | 12,7 | Việt Anh 9,73h/tuần; Vân 8h/tuần; FF 0,75 | 7 | `1.3.1` FS+0d, `1.4.2` FS+0d | Vân rà chất lượng/nội dung; Việt Anh tích hợp và nghiệm thu. |
| `1.4.5` | [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | Tạo gợi ý hoạt động chuyên môn theo chủ đề và mục tiêu | Dương Việt Anh | Dương Việt Anh + Nguyễn Thị Thu Hoài (5,85h) | 12,7 | Việt Anh 9,73h/tuần; Hoài 8h/tuần; FF 0,75 | 7 | `1.3.1` FS+0d, `1.4.2` FS+0d | Hoài lập khung/truy vết mục tiêu; Việt Anh chốt logic gợi ý. |
| `1.4.6` | [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | Tích hợp thao tác xem, chỉnh sửa, lưu hoặc loại bỏ bản nháp | Nguyễn Lê Anh Vũ | Nguyễn Lê Anh Vũ + Nguyễn Thị Thu Hoài (3h) | 18,7 | Vũ 11,34h/tuần; Hoài 8h/tuần; FF 0,75 | 13 | `1.4.3`, `1.4.4`, `1.4.5` FS+0d | Hoài chuẩn bị checklist CRUD; Vũ giữ triển khai/tích hợp. |
| `1.4.7` | [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | Tích hợp dịch vụ AI an toàn và xử lý lỗi/giới hạn API | Dương Việt Anh | Dương Việt Anh + Nguyễn Cẩm Vân (7h) | 16,7 | Việt Anh 9,73h/tuần; Vân 8h/tuần; FF 0,75 | 10 | `1.4.1`, `1.3.4` FS+0d | Tích hợp AI cần kiến trúc/khung ứng dụng; Vân hỗ trợ kiểm tra lỗi API. |
| `1.5.1` | [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | Lập bộ kiểm thử cho ba luồng và các ca lỗi chính | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 9,3 | Vân 8h/tuần x FF 0,75 | 11 | `1.4.3`, `1.4.4`, `1.4.5`, `1.4.7` FS+0d; `1.4.6` SS+0/FF+0 | Test design bắt đầu song song với #22 sau khi #19–#21 và #23 có đầu ra ổn định; chốt cùng #22 theo SS+0/FF+0. |
| `1.5.2` | [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | Thực thi kiểm thử chức năng và lưu kết quả có minh chứng | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân + Nguyễn Lê Anh Vũ (4h) | 12,7 | Vân 8h/tuần; Vũ 11,34h/tuần; FF 0,75 | 11 | `1.5.1` FS+0d | Vũ chuẩn bị/lưu minh chứng; Vân giữ thực thi và kết luận test. |
| `1.5.3` | [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | Đánh giá chất lượng, giới hạn AI và tổng hợp cải tiến | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân + Nguyễn Lê Anh Vũ (3h) | 10,3 | Vân 8h/tuần; Vũ 11,34h/tuần; FF 0,75 | 9 | `1.5.2` FS+0d | Vũ tổng hợp lỗi/giới hạn; Vân đánh giá và chốt cải tiến. |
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
- **Trạng thái #11:** Issue #11 được nhóm trưởng đóng ngày 24/12/2026 và đang Done trên GitHub Project. Cả hai được xem là đầu vào đã hoàn tất; giữ ngày thực tế trên Project.

### 4.3. Phần còn lại của #13

- Theo cập nhật của nhóm trưởng, #13 đang In Review và còn **2 giờ** rà soát/sửa; phần việc chính đã được thực hiện. Giữ nguyên PERT toàn gói, chỉ đưa 2 giờ còn lại vào Demand còn lại.
- Lịch CPM hiện đặt #13 vào **23–24/12/2026**. Đây là forecast theo năng lực kế hoạch Task03, không phải xác nhận rằng Nam đã dành được đúng số giờ trong hai ngày đó.
- Rà soát của Nam ghi nhận tại 17/12 còn 6 giờ rảnh toàn kỳ, tương đương 4,5 giờ tập trung; sau 2 giờ cho #13 còn 2,5 giờ. Vì vậy cần kiểm tra lịch khả dụng thực tế của Nam trước khi dùng forecast làm cam kết. Nếu #13 không hoàn tất đúng lịch, dời các việc phụ thuộc và chạy lại CPM.
- **Cập nhật 30/12/2026:** #13 đã quá ngày dự báo 24/12 vì còn chờ Tech Lead duyệt; Issue vẫn mở. #13 không nằm trên đường găng: TF = 16, LF = 18, tức phải xong muộn nhất hết ngày **09/01/2027**. Trong khoảng này ngày kết thúc 18/03/2027 không đổi, nhưng #14 bị lùi theo và dùng chung phần dự trữ 16 ngày với #13.

### 4.4. Kiểm tra thời lượng và ngày

Bảng dưới đây đối chiếu cách tính của bản lịch 22/12 với dữ liệu lịch sử; công thức dùng giả định 10,95 giờ tập trung/tuần và không thay cho duration CPM mới. Riêng #13, CPM hiện tại dùng 2 ngày lịch cho 2 giờ còn lại:

| WBS | Issue | E (h) | D tính lại | D trong bảng | Gantt lịch sử kết thúc | Issue đóng thực tế |
|---|---:|---:|---:|---:|---|---|
| `1.1.2` | #2 | 8,3 | 6 | 6 | 02/12/2026 | 10/12/2026 |
| `1.1.3` | #6 | 9,2 | 6 | 6 | 08/12/2026 | 10/12/2026 |
| `1.2.1` | #9 | 9,3 | 6 | 6 | 14/12/2026 | 12/12/2026 |
| `1.2.2` | #10 | 12,7 | 9 | 9 | 11/12/2026 | 16/12/2026 |
| `1.2.3` | #11 | 12,3 | 8 | 8 | 22/12/2026 | 24/12/2026 |
| `1.2.4` | #12 | 6,3 | 5 | 2 | 24/12/2026 | 15/12/2026 |
| `1.3.1` | #13 | 7,3 | 5 (cả gói) | 2 (phần còn 2h) | 24/12/2026 | Đang mở |

Ngày Gantt ở bảng là đối chiếu lịch sử, tính bằng ngày bắt đầu + D (mốc nửa mở) nên muộn hơn Target Date trên Roadmap 1 ngày; không dùng làm ngày đóng Issue. #12 đã Done; D=2 ở lịch cũ chỉ là mốc trình bày. Với #13, lịch CPM mới dùng D=2 cho 2 giờ còn lại. Ngày đóng Issue lấy theo giờ Việt Nam; khi nhập Roadmap nên giữ ngày thực tế.

### 4.5. Đối chiếu sức chứa và phân công hỗ trợ

1. **Sức chứa của Nam:** Task03 ghi Nam còn 6 giờ khả dụng. Phương án dùng 2 giờ để hoàn tất #13; Nam không được phân thêm giờ hỗ trợ #15/#16, tránh vượt capacity cá nhân.
2. **Phân công hỗ trợ đã cân bằng:** #15 chuyển 6h checklist/truy vết sang Vân; #16 chuyển 6,6h so sánh stack/API sang Vũ. Các hỗ trợ còn lại được phân ở bảng trên; tổng hỗ trợ là 64,55h và tổng E vẫn 328,5h.
3. **Điều kiện lịch:** các D mới dựa trên Capacity kế hoạch Task03 và giả định phần R/hỗ trợ làm song song. PM theo dõi tải theo tuần; nếu đầu ra hỗ trợ phải làm tuần tự hoặc giờ khả dụng đổi, cập nhật D/CPM/Gantt/Project.
