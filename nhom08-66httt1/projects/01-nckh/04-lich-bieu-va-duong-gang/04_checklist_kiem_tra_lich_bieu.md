# 04. Checklist kiểm tra lịch biểu TH04

**Cửa sổ mục tiêu:** 23/12/2026–23/03/2027 (3 tháng lịch).  
**Forecast CPM hiện tại:** kết thúc 30/03/2027, muộn hạn 7 ngày.  
**Trạng thái:** bộ lịch local đã dùng Capacity và phân công hỗ trợ Task03; chưa thể gọi là baseline khả thi cho đến khi nhóm chốt cách rút tối thiểu 7 ngày trên đường găng.

| Mã | Tiêu chí | Kết quả hiện tại | Minh chứng/vị trí |
|---|---|---|---|
| S01 | Bao phủ 26 WBS cấp 3 In-Scope. | Đạt; 11 WBS đã Done, 15 WBS còn lại trong CPM. | 01 mục 2; 03 mục 1 |
| S02 | Giữ PERT Effort và đổi sang Duration có căn cứ. | Giữ nguyên PERT; D đã quy đổi từ Capacity Task03 và phần hỗ trợ 42,4h. | 01 mục 1–2; 02 mục 1–2 |
| S03 | Nêu Capacity và giả định nguồn lực. | Đạt theo kế hoạch: 47,07h rảnh/tuần × FF 0,75 × 90/7 = 453,89h; giờ thực tế từng tuần chưa được xác nhận. | 02 mục 1; 03 mục 1 |
| S04 | PDM có quan hệ, lý do và không có vòng lặp. | Đạt theo mạng hiện tại; #24/#28 có SS/FF cần kiểm soát rework. | 01 mục 2–3; 02 mục 3 |
| S05 | Tính ES/EF/LS/LF/TF/FF và phân tích PERT–CPM (`D_CP`, `σ_CP`, Z). | CPM tất định đã có. PERT–CPM xấp xỉ theo từng đường găng đã bổ sung; chưa phải xác suất toàn mạng vì có nhánh hội tụ và rủi ro/capacity tương quan. | 02 mục 2 và 2.1 |
| S06 | Xác định và đánh dấu đường găng. | Đạt theo CPM hiện tại; các Issue găng được liệt kê ở 02 và 03. | 02 mục 2–3; 03 mục 1 |
| S07 | Gantt khớp CPM và thời hạn 3 tháng. | Gantt khớp forecast CPM; forecast trễ hạn 3 tháng 7 ngày. Chưa đạt hạn mục tiêu. | 03 mục 1 |
| S08 | Nêu Fast Tracking/Crashing và rủi ro. | Có Fast Tracking; cần nhóm chốt biện pháp rút ít nhất 7 ngày, không giảm PERT E. | 03 mục 4 |
| S09 | Chuẩn bị Start/Target date và label cho Issue. | Đã đối chiếu 26 item trực tiếp trên Project: ngày, Estimate và Phase/Milestone có giá trị; label critical-path đủ sau khi bổ sung #15; đã sửa Target date #28 về 30/03/2027. | Project #4; 03 mục 3 |
| S10 | Cập nhật Milestone due date và ảnh Roadmap. | Due date cả 5 Milestone đã có và khớp forecast; còn thiếu ảnh chụp Roadmap thật trong `images/roadmap_baseline.png`. | Project #4; 03 mục 3 và 5 |
| S11 | Phản ánh đúng trạng thái đã làm. | Theo xác nhận mới nhất của nhóm trưởng, #11/#12 Done; #13 còn 2h; Demand còn lại 200,3h. | 01 mục 1; 02 mục 1 |

## Việc cần chốt trước khi đồng bộ GitHub Project

1. **Nguyễn Hải Nam:** xác nhận phần còn lại 2h của #13 và lịch có thể dành cho hỗ trợ #15 (6h), #16 (6,6h). Số liệu Task03 ghi 6h rảnh toàn kỳ tại 17/12 đang mâu thuẫn với giả định 10h rảnh/tuần dùng để quy đổi một số Duration.
2. **Dương Việt Anh:** hoàn tất đối chiếu PDM kỹ thuật #14–#23; kiểm tra phép tính ES/EF/LS/LF/TF/FF, đường găng và phần `D_CP`, `σ_CP`, Z theo phân công. Báo mọi quan hệ hoặc năng lực không khả thi trước khi PM nhận CPM.
3. **Nguyễn Cẩm Vân:** lượng hóa kịch bản trễ/nén trên chuỗi #24, #26–#28: số ngày Fast Tracking/Crashing thực sự tiết kiệm, tải đồng thời và rủi ro rework. Chỉ đưa phương án vào baseline sau khi đối chiếu với capacity và CPM.
4. **Nguyễn Lê Anh Vũ:** rà từng ngày bắt đầu/kết thúc và duration trên Gantt cho #14, #17–#23, #28; xác nhận chúng khớp CPM và tiền nhiệm đã được thống nhất.
5. **Nguyễn Thị Thu Hoài (PM):** sau khi nhận đủ bốn xác nhận trên, chốt phương án lịch; chạy kiểm tra cuối 26 WBS/Issue, Demand–Capacity, critical path và hạn 23/03/2027. Nếu forecast vẫn sau 23/03 thì báo rủi ro và trình phương án; không tự dịch ngày hoặc giảm PERT để làm lịch trông vừa hạn.
6. **Đồng bộ Roadmap:** chỉ sau khi CPM khả thi và được nhóm chốt, cập nhật Start date/Target date theo lịch cho 26 Issue, gắn `critical-path` cho đúng các Issue găng, cập nhật due date Milestone; giữ ngày thực tế của Issue Done. Chụp Roadmap thật vào `projects/01-nckh/04-lich-bieu-va-duong-gang/images/roadmap_baseline.png`.

## Ghi nhận nghiệm thu của nhóm trưởng — 24/12/2026

- Đã rà phạm vi 26 WBS cấp 3, tách 11 gói đã hoàn tất khỏi 15 gói còn effort, giữ PERT và phần hỗ trợ 42,4h như dữ liệu Task03. Đây là kiểm tra tính đầy đủ của tài liệu local, chưa phải xác nhận giờ làm thực tế.
- Mốc ba tháng được hiểu là 23/12/2026–23/03/2027. CPM hiện kết thúc 30/03/2027, trễ 7 ngày; vì vậy PM **chưa nghiệm thu lịch này là Schedule Baseline đạt hạn**.
- Đường găng hiện tại: `#15 → #16 → #17 → #18 → (#20, #21) → #22 → #24 → #26 → #27/#28`. Các quan hệ SS/FF tại #22–#24 và #26–#28 chỉ được chấp nhận nếu thành viên xác nhận đầu ra trung gian và có kế hoạch xử lý rework.
- Đã rà Project trực tiếp ngày 24/12/2026: cả 26 item có Start/Target date, Estimate và Phase/Milestone; 5 Milestone có due date. Đã sửa hai lệch cụ thể: gắn `critical-path` cho #15 và đổi Target date #28 từ 30/01/2027 sang 30/03/2027 để khớp CPM/Gantt.
- Còn thiếu minh chứng hình: chụp Roadmap thật có timeline, item, Start date, Target date, Status/Assignees và Milestone hiển thị; lưu thành `projects/01-nckh/04-lich-bieu-va-duong-gang/images/roadmap_baseline.png`. Không dùng ảnh dựng thay cho trạng thái GitHub.
- Trạng thái #11/#12 trong checklist được cập nhật theo xác nhận mới nhất của nhóm trưởng: cả hai Done. Ghi nhận rà soát cũ rằng #11 In Review đã lỗi thời.
