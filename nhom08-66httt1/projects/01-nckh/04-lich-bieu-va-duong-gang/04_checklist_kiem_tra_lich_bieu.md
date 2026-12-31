# 04. Checklist kiểm tra lịch biểu TH04

**Cửa sổ mục tiêu:** 23/12/2026–23/03/2027 (90 ngày lịch).

**Schedule Baseline sau cân bằng tải (PM đã chốt):** kết thúc hết 18/03/2027, còn 4 ngày dự phòng.
**Capacity:** 453,89 giờ theo quy ước 90 ngày (47,07 giờ rảnh/tuần × FF 0,75 × 90/7); trong đó Hoài đã xác nhận `8h/tuần`, các thành viên còn lại dùng theo baseline Task03.

| Mã | Tiêu chí | Kết quả hiện tại | Minh chứng/vị trí |
|---|---|---|---|
| S01 | Bao phủ 26 WBS cấp 3 In-Scope. | Đạt; 11 WBS đã Done, 15 WBS còn Effort được tính CPM. | 01 mục 1–2; 03 mục 1 |
| S02 | Giữ PERT Effort và đổi sang Duration có căn cứ. | Đạt theo phương án phân công 64,55h hỗ trợ qua 12 WBS; tổng E giữ 328,5h. | 01 mục 1–2; 02 mục 1–2; Task03/03 mục 4.6 |
| S03 | Nêu Capacity và giả định nguồn lực. | Đạt theo Capacity kế hoạch 453,89h; D dùng giờ hiệu dụng cá nhân và giả định phần R/hỗ trợ làm song song. | 01 mục 1; 02 mục 1 và 4.2 |
| S04 | PDM có quan hệ, lý do và không có vòng lặp. | Đạt; #22→#24 dùng SS+0/FF+0; #26/#27→#28 dùng SS+0/FF+0. Rework được nêu làm rủi ro. | 01 mục 2–4; 02 mục 3–4 |
| S05 | Tính ES/EF/LS/LF/TF/FF và phân tích PERT–CPM. | Đạt ở mức xấp xỉ: D_CP=86 ngày; hai nhánh đại diện có σCP≈5,00/5,27 ngày, Z≈0,80/0,76; xác suất gần đúng 78,8%/77,6%. Không diễn giải thành xác suất toàn mạng. | 02 mục 2, 2.1 và 4.2–4.3 |
| S06 | Xác định và đánh dấu đường găng. | Đạt; #15→#16→#17→#18→#19→#22→#24→#26→#27/#28. | 02 mục 2–3; 03 mục 1 |
| S07 | Gantt khớp CPM và hạn 3 tháng. | Gantt forecast kết thúc 18/03, trước hạn 23/03 bốn ngày theo Capacity kế hoạch. | 03 mục 1–2 |
| S08 | Nêu Fast Tracking/Crashing và rủi ro. | Đạt; đã chia phần hỗ trợ, tính lại Duration và ghi điều kiện bàn giao/rework cho các quan hệ song song. | 03 mục 4; 02 mục 4 |
| S09 | Chuẩn bị Start/Target date và label cho Issue. | Đã đối chiếu Project #4 ngày 26/12: Start/Target date có giá trị cho 26 Issue; #13–#28 khớp bảng forecast; Estimate giữ PERT Effort; critical-path gắn đúng 10 Issue găng. #1–#12 giữ ngày lịch sử. | Project #4; 03 mục 3 |
| S10 | Cập nhật Milestone due date và ảnh Roadmap. | Đã cập nhật/kiểm tra due date 5 Milestone: 23/12, 23/12, 04/01, 26/02, 18/03. Bộ ảnh minh chứng Roadmap/Table đã có trong `images/`. | Project #4; 03 mục 3 và 5 |
| S11 | Phản ánh đúng trạng thái đã làm. | #11/#12 Done; #13 còn 2 giờ; Demand còn lại 200,3h. | 01 mục 1; 02 mục 1 |

## Việc PM cần đồng bộ trên GitHub Project

1. Đã cập nhật Start/Target date cho Issue #13–#28 theo bảng; ngày #1–#12 được giữ nguyên.
2. Đã giữ Estimate PERT, không thay bằng Duration D.
3. Đã thêm Assignee hỗ trợ: #14 Vân; #15 Vân; #16 Vũ; #18 Vân; #19 Vân; #20 Vân; #21 Hoài; #22 Hoài; #23 Vân; #26 Vũ; #27 Vũ; #28 Hoài. Người R/A hiện có được giữ nguyên, ngoại trừ bỏ Nam khỏi #15/#16 và Vân khỏi #22 theo phương án.
4. Đã gắn `critical-path` cho #15, #16, #17, #18, #19, #22, #24, #26, #27, #28; đã bỏ nhãn khỏi #20/#21. #13/#14/#23 không gắn nhãn.
5. Đã đặt due date Milestone 1.1 `2026-12-23`, 1.2 `2026-12-23`, 1.3 `2027-01-04`, 1.4 `2027-02-26`, 1.5 `2027-03-18`.
6. Bộ ảnh minh chứng Roadmap/Table đã được lưu trong `images/`.

## Ghi nhận thay đổi

- PERT E và phạm vi 26 WBS giữ nguyên; phương án chia lại 64,55h effort giữa R và người hỗ trợ để giải quyết xung đột tải và rút Duration.
- Đường găng trước cân bằng có forecast vượt hạn; CPM mới là 86 ngày và dự báo hoàn thành 18/03/2027.
- Các ngày, Assignee hỗ trợ, label và due date Milestone đã được đối chiếu trực tiếp trên GitHub Project ngày 26/12/2026; bộ ảnh minh chứng được lưu trong `images/`.
- Giả định song song chỉ hợp lệ nếu các đầu ra trung gian/contract đủ ổn định; nếu không, đổi sang FS và tính lại D/CPM.
