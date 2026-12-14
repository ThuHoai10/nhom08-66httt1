# 04. Checklist kiểm tra ước lượng nguồn lực

> **Người phụ trách:** Nguyễn Cẩm Vân (QA/Risk). Đây là lần rà soát hồ sơ Task03 ngày 14/12/2026. Đánh dấu `[x]` khi nội dung trong hồ sơ đáp ứng tiêu chí; các xác nhận hoặc thao tác còn cần nhóm thực hiện được ghi riêng, không xem là đã hoàn tất.

| Mã | Tiêu chí tự kiểm tra | Trạng thái | Minh chứng / việc còn cần làm |
|---|---|:---:|---|
| C01 | 100% gói WBS cấp 3 In-Scope và GitHub Issues tương ứng đều có dòng ước lượng, không bỏ sót gói nào. | [x] | WBS có 26 gói; `02_bang_uoc_luong_pert_wbs.md` có 26 dòng O/M/P/E/sigma và Issue ID. Hai Issue cũ #4/#25 được nhận diện riêng, chưa tính thành WBS mới. |
| C02 | Đã tính các công việc ẩn thường bị bỏ quên: họp, thu thập/làm sạch dữ liệu, tích hợp, kiểm thử/sửa lỗi, báo cáo và chuẩn bị slide/demo. | [x] | Mục 4 của bảng PERT gắn các việc ẩn với WBS. Riêng `1.1.7`, 20 person-hours họp (8 buổi × 0,5 giờ × 5 người) đã được đưa vào O=20 giờ; M/P vẫn chờ R rà soát. |
| C03 | Không đưa hạng mục Out-of-Scope Task01 vào bảng ước lượng. | [x] | Đối chiếu phạm vi Task01 với 26 WBS cấp cuối và bảng PERT; các dòng hiện tại thuộc baseline In-Scope. Hai Issue cũ #4/#25 được tách riêng khỏi danh sách 26 gói. |
| C04 | Tách bạch nguồn lực nhân sự và phi nhân sự; dùng đơn vị phù hợp, nhất quán. | [x] | Tệp `01` phân loại nhân lực, thiết bị, phần mềm/API, dữ liệu và ngân sách; tệp `05` lập bảng effort, hạ tầng, token/API và chi phí dự kiến. Các giả định chưa xác nhận được ghi rõ tại C09/C12. |
| C05 | Các gói WBS cấp 3 có đủ O/M/P, thỏa `O ≤ M ≤ P`, và áp dụng `E = (O + 4M + P) / 6`, `sigma = (P − O) / 6`. | [x] | Bảng PERT có đủ 26 dòng và công thức; đã điều chỉnh `1.1.7` thành O=20, M=24, P=34, E=25,0 giờ. Các R vẫn cần xác nhận hoặc sửa estimate của gói mình trước khi chốt baseline. |
| C06 | Gói có bất định cao được gắn cảnh báo và có cách theo dõi/ứng phó. | [x] | Tệp PERT nêu ngưỡng rà soát tạm thời `sigma ≥ 2,0` hoặc `P−O ≥ 12 giờ`, liệt kê các gói bị gắn cờ và biện pháp giảm rủi ro. |
| C07 | Có Basis of Estimates cho từng gói, nêu căn cứ thay vì chỉ ghi số tròn không giải thích. | [x] | Bảng PERT có cột Basis of Estimates cho 26 gói, mô tả đầu ra/khối lượng và giả định. Các căn cứ là đề xuất ở những dòng chưa được R xác nhận; cần R rà lại trước khi khóa baseline. |
| C08 | Áp dụng Focus Factor thực tế, không mặc định năng suất 100%; dự phòng rủi ro 10–20% được tách riêng. | [x] | Tệp `01` dùng Focus Factor 0,75. Tệp PERT tách khoản dự phòng 15% (48,1 giờ) và tổng gồm dự phòng 368,6 giờ; tỷ lệ 15% hiện là đề xuất chờ nhóm thống nhất. |
| C09 | Available Hours từng thành viên đã phản ánh lịch học, thi và bận cá nhân. | [ ] | Kịch bản trong tệp `01` là 6 tuần × 6 giờ/tuần/người × 0,75 = 27 giờ/người. Tuần 21–27/12 và thứ Tư/thứ Bảy được ghi là thời gian có thể giảm giờ, không phải nghỉ hoàn toàn; 6 giờ/tuần vẫn là giả định, chưa được từng thành viên xác nhận. |
| C10 | Sau khi cân bằng tải, mức sử dụng nguồn lực không quá tải và chênh lệch giữa thành viên hợp lý. | [ ] | Tệp `03` đã tính Demand/Capacity/Utilization và đề xuất leveling, nhưng kịch bản hiện tại cho thấy tổng Demand 320,5 giờ so với Capacity 135 giờ; cả 5 thành viên đều vượt 100%. Chưa có giờ khả dụng được xác nhận, thay đổi RACI được nhóm duyệt, hoặc bảng tính sau leveling; không thể kết luận đã cân bằng. |
| C11 | Có Skill Matrix, nêu Skill Gap/SPOF và phương án hỗ trợ/đào tạo/dự phòng cụ thể. | [x] | Tệp `01` có điểm kỹ năng ước lượng theo vai trò theo yêu cầu nhóm trưởng, cùng các khoảng trống, người backup và hành động pair/review. Đây là đánh giá khởi tạo theo vai trò, không phải tự đánh giá đã xác nhận; phương án backup chưa tự thay đổi RACI. |
| C12 | Đánh giá tính khả thi dữ liệu, phần cứng/cloud và chi phí; có phương án dự phòng khả thi. | [ ] | Tệp `05` có kịch bản local/free và dự phòng VPS/API, cùng ranh giới dữ liệu và kiểm soát khóa API. Cần Tech Lead xác nhận cấu hình máy, lựa chọn dịch vụ/quota/giá hiện hành; BA xác nhận nguồn, quyền và khối lượng dữ liệu; nhóm xác nhận ngân sách trước khi coi số tiền là baseline. |
| C13 | Estimate và Start Date/Target Date trên GitHub Projects khớp PERT sau khi nhóm chốt kế hoạch. | [ ] | Đã có Project URL nhưng chưa kiểm tra trực tiếp các trường trên Project theo PERT/leveling cuối cùng. Chỉ cập nhật Estimate và ngày sau khi R xác nhận số liệu, nhóm chốt lịch và phương án cân bằng; lưu liên kết hoặc ảnh minh chứng. |
| C14 | 100% thành viên tham gia ước lượng phần việc và có ít nhất một commit `[task03]` từ tài khoản cá nhân. | [ ] | Lịch sử nhánh có commit `[task03]` của Nguyễn Thị Thu Hoài, Nguyễn Hải Nam và Nguyễn Lê Anh Vũ. Chưa xác nhận đủ commit đúng quy ước và phần tham gia ước lượng của Nguyễn Cẩm Vân, Dương Việt Anh; cần đối chiếu log và xác nhận đóng góp của từng người. |
| C15 | Không commit Task03 vào `main`, không sửa tệp gốc và không đưa tệp rác vào commit. | [x] | Nhánh làm việc là `nhom08-66httt1`, `main` vẫn ở commit khởi tạo; rà log từ `main` cho thấy các commit Task03 trước đây chỉ chạm tài liệu trong thư mục Task03. Commit cập nhật này cũng chỉ gồm 5 tệp Markdown của Task03. |

## Kết quả rà soát

- **Tiêu chí nội dung đã đáp ứng trong bản hồ sơ hiện tại:** 10/15 (C01–C08, C11, C15).
- **Tiêu chí còn chờ xác nhận/thực hiện:** 5/15 (C09, C10, C12–C14).
- **Rủi ro chính:** Capacity giả định 135 giờ thấp hơn Demand PERT 320,5 giờ; estimate phần lớn chưa được người R xác nhận; dự toán nhà cung cấp/hạ tầng và dữ liệu còn cần kiểm tra; Project chưa đối chiếu trường ngày/Estimate sau khi chốt; chưa có đủ bằng chứng đóng góp/commit từ cả 5 thành viên.
- **Việc tiếp theo:** Mỗi R rà O/M/P và căn cứ; từng thành viên xác nhận giờ rảnh; nhóm duyệt phương án leveling và dự phòng; Tech Lead/BA xác minh hạ tầng, API và dữ liệu; PM cập nhật Project; QA rà lại minh chứng và trạng thái checklist.
- **Người rà soát QA/Risk:** Nguyễn Cẩm Vân.
- **Ngày rà soát:** 14/12/2026.

## Điểm kiểm tra trước khi chốt baseline

1. Đối chiếu 26 mã WBS cấp 3 với PERT/Issue; giữ riêng hai Issue cũ #4/#25 cho tới khi PM phân loại, không tự tính thành WBS mới.
2. Người R xác nhận O/M/P và Basis of Estimates; tính lại E/sigma và tổng Bottom-Up nếu có thay đổi.
3. Xác nhận công việc ẩn đã tính đủ, không trùng effort; kiểm tra 20 person-hours họp đã nằm trong O của `1.1.7`.
4. Thay Capacity giả định bằng giờ thực tế; chỉ ghi leveling sau khi nhóm duyệt và tính lại tải.
5. Kiểm tra trực tiếp GitHub Project, Estimate/ngày, dự toán và log commit cá nhân trước khi đóng các mục C12–C14.
