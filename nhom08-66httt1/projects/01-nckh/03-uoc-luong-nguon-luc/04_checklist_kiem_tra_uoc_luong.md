# 04. Checklist kiểm tra ước lượng nguồn lực

> **Người phụ trách:** Nguyễn Cẩm Vân (QA/Risk). Bản rà soát QA được ghi ngày 15/12/2026; số liệu PERT/Capacity trong báo cáo được đồng bộ theo dữ liệu đã chốt ngày 17/12/2026, cần QA xem lại các cập nhật này. Mục `[x]` chỉ được dùng khi hồ sơ có bằng chứng đầy đủ; các mục còn thiếu dữ liệu hoặc xác nhận được giữ ở `[ ]` và không coi là đã hoàn tất.

| Mã | Tiêu chí tự kiểm tra | Trạng thái | Minh chứng / việc còn cần làm |
|---|---|:---:|---|
| C01 | 100% gói WBS cấp 3 In-Scope và GitHub Issues tương ứng đều có dòng ước lượng, không bỏ sót gói nào. | [x] | WBS có 26 gói; `02_bang_uoc_luong_pert_wbs.md` có 26 dòng O/M/P/E/sigma và Issue ID. Hai Issue cũ #4/#25 được nhận diện riêng, chưa tính thành WBS mới. |
| C02 | Đã tính các công việc ẩn thường bị bỏ quên: họp, thu thập/làm sạch dữ liệu, tích hợp, kiểm thử/sửa lỗi, báo cáo và chuẩn bị slide/demo. | [x] | Mục 4 của bảng PERT gắn các việc ẩn với WBS. Riêng `1.1.7`, O=28 giờ gồm 20 person-hours họp (8 buổi × 0,5 giờ × 5 người) và 8 giờ cho mốc, backlog, rủi ro; M=32, P=42, E=33 giờ. |
| C03 | Không đưa hạng mục Out-of-Scope Task01 vào bảng ước lượng. | [x] | Đối chiếu phạm vi Task01 với 26 WBS cấp cuối và bảng PERT; các dòng hiện tại thuộc baseline In-Scope. Hai Issue cũ #4/#25 được tách riêng khỏi danh sách 26 gói. |
| C04 | Tách bạch nguồn lực nhân sự và phi nhân sự; dùng đơn vị phù hợp, nhất quán. | [x] | Tệp `01` phân loại nhân lực, thiết bị, phần mềm/API, dữ liệu và ngân sách; tệp `05` lập bảng effort, hạ tầng, token/API và chi phí dự kiến. Các giả định chưa xác nhận được ghi rõ tại C09/C12. |
| C05 | Các gói WBS cấp 3 có đủ O/M/P, thỏa `O ≤ M ≤ P`, và áp dụng `E = (O + 4M + P) / 6`, `sigma = (P − O) / 6`. | [x] | Bảng PERT có đủ 26 dòng và công thức; `1.1.7` là O=28, M=32, P=42, E=33,0 giờ. Nhóm trưởng đã duyệt baseline tổng E 328,5 giờ ngày 17/12/2026; R cập nhật nếu khối lượng thực tế làm thay đổi giả định. |
| C06 | Gói có bất định cao được gắn cảnh báo và có cách theo dõi/ứng phó. | [x] | Tệp PERT nêu ngưỡng rà soát tạm thời `sigma ≥ 2,0` hoặc `P−O ≥ 12 giờ`, liệt kê các gói bị gắn cờ và biện pháp giảm rủi ro. |
| C07 | Có Basis of Estimates cho từng gói, nêu căn cứ thay vì chỉ ghi số tròn không giải thích. | [x] | Bảng PERT có căn cứ cho 26 gói theo đầu ra, khối lượng và giả định; nhóm trưởng đã duyệt dùng các căn cứ này cho baseline kế hoạch. Cập nhật căn cứ nếu thay đổi phạm vi hoặc phát sinh dữ liệu thực tế. |
| C08 | Áp dụng Focus Factor thực tế, không mặc định năng suất 100%; dự phòng rủi ro 10–20% được tách riêng. | [x] | Nhóm trưởng duyệt Focus Factor 0,75 và dự phòng 15% (49,3 giờ); tổng kế hoạch gồm dự phòng là 377,8 giờ. |
| C09 | Available Hours từng thành viên đã phản ánh lịch học, thi và bận cá nhân. | [x] | Tệp `01` ghi capacity toàn kỳ đã xác nhận của cả 5 người, tổng 135,0 giờ sau Focus Factor 0,75; có nêu các giới hạn lịch học/thi. Mức 26–30 giờ/người/tuần ở chặng còn lại là nhu cầu kế hoạch cấp nhóm, chưa phải giờ rảnh mới được từng cá nhân xác nhận. |
| C10 | Sau khi cân bằng tải, mức sử dụng nguồn lực không quá tải và chênh lệch giữa thành viên hợp lý. | [ ] | Nhóm trưởng đã duyệt phương án hỗ trợ và mục tiêu điều phối 26–30 giờ/người/tuần cho chặng còn lại. Demand/Capacity trước leveling vẫn là 328,5/135,0 giờ; cần cụ thể hóa hỗ trợ theo Issue/RACI và tính bảng tải sau điều chỉnh trước khi đánh giá kết quả cân bằng. |
| C11 | Có Skill Matrix, nêu Skill Gap/SPOF và phương án hỗ trợ/đào tạo/dự phòng cụ thể. | [x] | Tệp `01` có điểm kỹ năng ước lượng theo vai trò theo yêu cầu nhóm trưởng, cùng các khoảng trống, người backup và hành động pair/review. Đây là đánh giá khởi tạo theo vai trò, không phải tự đánh giá đã xác nhận; phương án backup chưa tự thay đổi RACI. |
| C12 | Đánh giá tính khả thi dữ liệu, phần cứng/cloud và chi phí; có phương án dự phòng khả thi. | [x] | Nhóm trưởng duyệt baseline 5 laptop/local, dữ liệu minh họa/ẩn danh, ưu tiên Free Tier và phương án dự phòng VPS/API; dự toán và giới hạn ngân sách được ghi tại `05`. Giá/quota hiện hành, tương thích máy và quy mô dữ liệu được kiểm tra trước khi triển khai hoặc phát sinh chi phí; đây là kiểm soát thực thi, không phải phê duyệt baseline còn thiếu. |
| C13 | Estimate và Start Date/Target Date trên GitHub Projects khớp PERT sau khi nhóm chốt kế hoạch. | [ ] | Baseline PERT đã được nhóm trưởng duyệt; Estimate Issue #8 đã được cập nhật thành 33,0 giờ và ghi chú tại báo cáo Task02. Chưa đối chiếu đủ Estimate, Start Date và Target Date của 26 Issue với baseline và phương án leveling; cần kiểm tra Project trực tiếp rồi lưu bằng chứng. |
| C14 | 100% thành viên tham gia ước lượng phần việc và có ít nhất một commit `[task03]` từ tài khoản cá nhân. | [ ] | Cả 5 thành viên đều đã cập nhật tài liệu Task03 hoặc commit liên quan trên nhánh `nhom08-66httt1`: Nguyễn Thị Thu Hoài (`c4abf07`), Nguyễn Hải Nam (`c2ea292`), Dương Việt Anh (`6135765`), Nguyễn Cẩm Vân (`332f706`, `376a3ef`) và Nguyễn Lê Anh Vũ (`0e72d58`). Tuy nhiên commit `6135765` của Dương Việt Anh không có tiền tố `[task03]` trong thông điệp; vì vậy tiêu chí vẫn cần ghi nhận lại hoặc yêu cầu commit mới phù hợp quy ước. |
| C15 | Không commit Task03 vào `main`, không sửa tệp gốc và không đưa tệp rác vào commit. | [x] | Các commit Task03 được ghi nhận trên nhánh `nhom08-66httt1`; không có commit Task03 trên `main`. Các thay đổi tập trung trong thư mục `projects/01-nckh/03-uoc-luong-nguon-luc/` và không có tệp rác trong commit. |

## Kết quả rà soát

- **Tiêu chí đã xác nhận đáp ứng:** 12/15 (C01–C09, C11, C12, C15).
- **Tiêu chí còn chờ thực hiện/đối chiếu:** 3/15 (C10, C13, C14).
- **Rủi ro chính:** Capacity toàn kỳ 135,0 giờ thấp hơn Demand PERT 328,5 giờ; phương án hỗ trợ đã được duyệt nhưng cần đưa thành phân công cụ thể và tính lại tải; Estimate/Date của toàn bộ Issue cần đối chiếu trên GitHub Project. Các khoản chi, cấu hình thiết bị, quota dịch vụ và quy mô dữ liệu phải được xác minh trước khi triển khai/mua dịch vụ.
- **Việc tiếp theo:** Mỗi R xác nhận O/M/P và Basis of Estimates; từng thành viên cung cấp giờ rảnh thực tế; nhóm duyệt phương án leveling; Tech Lead/BA xác minh hạ tầng, API và dữ liệu; PM đồng bộ Project; QA rà lại bằng chứng trước khi đóng checklist.
- **Người rà soát QA/Risk:** Nguyễn Cẩm Vân.
- **Ngày rà soát:** 15/12/2026.

## Điểm kiểm tra trước khi chốt baseline

1. Đối chiếu 26 mã WBS cấp 3 với PERT/Issue; giữ riêng hai Issue cũ #4/#25 cho tới khi PM phân loại, không tự tính thành WBS mới.
2. Người R xác nhận O/M/P và Basis of Estimates; tính lại E/sigma và tổng Bottom-Up nếu có thay đổi.
3. Xác nhận công việc ẩn đã tính đủ, không trùng effort; kiểm tra 20 person-hours họp đã nằm trong O của `1.1.7`.
4. Dùng Capacity toàn kỳ đã xác nhận 135,0 giờ làm baseline đối chiếu; chỉ cập nhật capacity chặng còn lại và phương án leveling sau khi từng thành viên xác nhận lịch và nhóm duyệt.
5. Kiểm tra trực tiếp GitHub Project, Estimate/ngày, dự toán và log commit cá nhân trước khi đóng các mục C12–C14.

## Xác nhận phạm vi của Nguyễn Cẩm Vân

- Nguyễn Cẩm Vân chịu trách nhiệm rà soát chất lượng hồ sơ Task03 và ghi nhận trạng thái các tiêu chí C01–C15.
- Các mục chưa xác nhận không được tự động chuyển sang `[x]` khi tài liệu liên quan được tạo; cần có dữ liệu thực tế hoặc bằng chứng trên GitHub/commit.
- Phần ước lượng của các gói WBS do Cẩm Vân phụ trách (`1.1.5`, `1.5.1`, `1.5.2`, `1.5.3`) đã được Cẩm Vân xác nhận giữ nguyên O/M/P, Estimate và Basis of Estimates trên GitHub/commit Task03 ngày 16/12/2026.
- Nguyễn Cẩm Vân đã có các commit Task03 bằng tài khoản cá nhân (`332f706`, `376a3ef`) trên nhánh `nhom08-66httt1`; Dương Việt Anh cần thêm một commit có tiền tố `[task03]` hoặc được nhóm ghi nhận rõ ràng để C14 đạt theo quy ước thông điệp commit.

## Xác nhận duyệt của người dùng

- **Ngày duyệt:** 17/12/2026.
- **Phạm vi được duyệt:** PERT và giờ rảnh của Nguyễn Cẩm Vân; vai trò rà soát QA/Risk của Cẩm Vân.
- **Kết quả:** Chấp thuận dữ liệu hiện có: 4 gói PERT, tổng E 40,5 giờ; giờ rảnh của Cẩm Vân được ghi theo capacity toàn kỳ đã chốt là 27 giờ.
- **Điều kiện:** Không chuyển các tiêu chí checklist còn thiếu bằng chứng sang `[x]`; tiếp tục giữ C10, C13 và C14 ở trạng thái `[ ]` cho tới khi có bằng chứng xác nhận.
