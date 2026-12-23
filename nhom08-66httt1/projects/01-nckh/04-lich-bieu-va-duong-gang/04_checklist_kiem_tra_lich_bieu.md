# 04. Checklist kiểm tra lịch biểu TH04

**Baseline local:** 23/12/2026–09/01/2027. Đây là phương án phục hồi; GitHub Project chưa được cập nhật từ tài liệu này.

| Mã | Tiêu chí | Kết quả | Minh chứng/vị trí |
|---|---|---|---|
| S01 | Bao phủ 26 WBS cấp 3 In-Scope. | Đạt | 01 mục 2; 03 Gantt |
| S02 | Giữ PERT Effort, chuyển thành thời lượng lịch. | Đạt theo phương án hỗ trợ; E không bị giảm | 01 mục 1–2; 03 mục 1–2 |
| S03 | Capacity/giờ khả dụng được nêu rõ. | Có giả định 26h rảnh/người/tuần, FF 0,75; cần nhóm thực hiện đúng lịch | 02 mục 1; 03 mục 1 |
| S04 | PDM có quan hệ, lý do và không có vòng lặp. | Đạt trong baseline; #24/#28 dùng fast-track SS/FF có điều kiện | 01 mục 2–3; 02 mục 3 |
| S05 | ES/EF/LS/LF/TF/FF tính cho mạng còn lại. | Đạt | 02 mục 2 |
| S06 | Đường găng được đánh dấu. | Đạt | 02 mục 2–3; 03 mục 1 |
| S07 | Mermaid Gantt khớp ngày và duration CPM. | Đạt cho phần phục hồi đến 09/01 | 03 mục 1 |
| S08 | Có fast tracking/crashing và rủi ro. | Đạt ở mức phương án | 03 mục 2 và 4 |
| S09 | Có Start/Target date và label cho 26 Issue. | Đã chuẩn bị local; cần nhập thủ công | 03 mục 3 |
| S10 | Due date Milestone và ảnh Roadmap đã đồng bộ. | Chưa: cần nhập Project và chụp `images/roadmap_baseline.png` | 03 mục 5 |
| S11 | #11/#12 Done, #13 còn 2h. | Đạt theo thông tin PM; Demand còn lại 200,3h | 01 mục 1; 02 mục 1 |

## Việc còn lại trên GitHub Project

1. Nhập Start date/Target date theo bảng 03; giữ ngày thực tế của Issue đã Done nếu Project đã ghi ngày thực tế khác.
2. Gắn label `critical-path` cho #15, #16, #17, #18, #19, #20, #21, #22, #24, #26, #27, #28.
3. Cập nhật due date Milestone theo bảng 03.
4. Chụp Roadmap đã cập nhật vào `images/roadmap_baseline.png`.
5. Nếu không đảm bảo 26 giờ rảnh/người/tuần hoặc đội hình hỗ trợ, tính lại lịch trước khi coi đây là baseline khả thi.
