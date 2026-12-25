# 04. Checklist kiểm tra lịch biểu TH04

**Cửa sổ mục tiêu:** 23/12/2026–23/03/2027 (90 ngày lịch).

**Forecast CPM sau cân bằng tải:** kết thúc hết 18/03/2027, còn 4 ngày dự phòng.
**Capacity:** 453,89 giờ theo giả định Task03 (47,07 giờ rảnh/tuần × FF 0,75 × 90/7); đây là kịch bản kế hoạch, không phải timesheet thực tế.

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
| S09 | Chuẩn bị Start/Target date và label cho Issue. | Bảng ngày/label đã lập cho 26 Issue; cần xác nhận sau khi ghi lên Project. Estimate vẫn là PERT Effort; ngày #1–#12 phải giữ ngày thực tế. | 03 mục 3 |
| S10 | Cập nhật Milestone due date và ảnh Roadmap. | Due date đề nghị cho 1.1–1.5 lần lượt 23/12, 23/12, 04/01, 26/02 và 18/03. Sau khi cập nhật Project cần chụp lại Roadmap/Table để minh chứng baseline mới. | 03 mục 3 và 5 |
| S11 | Phản ánh đúng trạng thái đã làm. | #11/#12 Done; #13 còn 2 giờ; Demand còn lại 200,3h. | 01 mục 1; 02 mục 1 |

## Việc PM cần đồng bộ trên GitHub Project

1. Với Issue #13–#28, cập nhật Start date/Target date theo bảng tại `03_bieu_do_gantt_va_toi_uu_tien_do.md`; giữ nguyên ngày thực tế của Issue #1–#12.
2. Giữ Estimate là PERT Effort của từng WBS, không thay bằng Duration D.
3. Thêm các người hỗ trợ vào Assignees mà không thay R chính: #14 Vân; #15 Vân; #16 Vũ; #18 Vân; #19 Vân; #20 Vân; #21 Hoài; #22 Hoài; #23 Vân; #26 Vũ; #27 Vũ; #28 Hoài. #13–#28 giữ R hiện có.
4. Gắn label `critical-path` cho #15, #16, #17, #18, #19, #22, #24, #26, #27, #28; bỏ label khỏi #20/#21 nếu đang gắn. Không thêm label này cho #13/#14/#23.
5. Đặt due date Milestone 1.1 `2026-12-23`, 1.2 `2026-12-23`, 1.3 `2027-01-04`, 1.4 `2027-02-26`, 1.5 `2027-03-18`.
6. Chụp lại Table/Roadmap sau khi các trường đã đồng bộ; thay minh chứng cũ trong `images/` bằng ảnh của lịch mới.

## Ghi nhận thay đổi

- PERT E và phạm vi 26 WBS giữ nguyên; phương án chia lại 64,55h effort giữa R và người hỗ trợ để giải quyết xung đột tải và rút Duration.
- Đường găng trước cân bằng có forecast vượt hạn; CPM mới là 86 ngày và dự báo hoàn thành 18/03/2027.
- Các ngày GitHub Project, Assignee hỗ trợ, label và Milestone ở checklist này là các trường cần đồng bộ theo bảng baseline; chưa ghi là đã cập nhật cho đến khi đối chiếu trực tiếp Project.
- Giả định song song chỉ hợp lệ nếu các đầu ra trung gian/contract đủ ổn định; nếu không, đổi sang FS và tính lại D/CPM.
