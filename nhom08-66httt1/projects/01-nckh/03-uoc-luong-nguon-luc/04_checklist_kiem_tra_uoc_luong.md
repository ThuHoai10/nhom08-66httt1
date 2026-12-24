# 04. Checklist kiểm tra ước lượng nguồn lực

> **Người phụ trách:** Nguyễn Cẩm Vân (QA/Risk). Báo cáo này lập theo khung **khoảng 3 tháng (12 tuần)**. Mục `[x]` chỉ được dùng khi hồ sơ có bằng chứng đầy đủ; các mục còn thiếu dữ liệu hoặc xác nhận được giữ ở `[ ]` và không coi là đã hoàn tất.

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
| C09 | Available Hours từng thành viên đã phản ánh lịch học, thi và bận cá nhân. | [ ] | Các mức Hoài 8h, Nam 10h, Việt Anh 9,73h, Vân 8h, Anh Vũ 11,34h/tuần và Capacity 423,63h chỉ là kịch bản 12 tuần, chưa được cả năm thành viên xác nhận. Task04 đã chuyển về thời lượng 3 tháng; khi ngày bắt đầu/kết thúc mới được chốt, PM tính lại Capacity theo số ngày/tuần khả dụng và lịch rảnh từng tuần. |
| C10 | Sau khi cân bằng tải, mức sử dụng nguồn lực không quá tải và chênh lệch giữa thành viên hợp lý. | [ ] | Nhóm đã thống nhất phân công 42,4h hỗ trợ qua 7 WBS; theo Capacity kế hoạch 12 tuần, tải toàn kỳ sau phân công là 77,50–77,60%. Còn thiếu Capacity theo từng Milestone theo ngày/lịch rảnh thực tế và cập nhật Assignee/Issue trên GitHub Project. Giữ mục ở trạng thái chờ đến khi đối chiếu xong tải giai đoạn và bằng chứng Project. |
| C11 | Có Skill Matrix, nêu Skill Gap/SPOF và phương án hỗ trợ/đào tạo/dự phòng cụ thể. | [ ] | Đã có ma trận khởi tạo, Skill Gap/SPOF và hướng hỗ trợ; chỉ Nam và Vũ được ghi nhận tự xác nhận điểm. Hoài, Việt Anh và Vân cần tự rà/xác nhận điểm. Phân công hỗ trợ 42,4h qua 7 WBS đã thống nhất; các hướng backup khác trong ma trận vẫn là đề xuất, chưa phải phân công riêng. |
| C12 | Đánh giá tính khả thi dữ liệu, phần cứng/cloud và chi phí; có phương án dự phòng khả thi. | [ ] | Đã có baseline 5 laptop/local, dữ liệu minh họa/ẩn danh, Free Tier, VPS/API dự phòng và dự toán ở `05`. Còn thiếu cấu hình máy thực tế, nguồn/quyền sử dụng/quy mô dữ liệu và nhà cung cấp/quota/giá API được đối chiếu. Bổ sung kết quả kiểm tra hoặc ghi rõ giả định định lượng, giới hạn và tiêu chí chuyển sang phương án dự phòng trước khi đánh dấu đạt. |
| C13 | Estimate và Start Date/Target Date trên GitHub Projects khớp PERT sau khi nhóm chốt kế hoạch. | [ ] | Baseline PERT đã được nhóm trưởng duyệt; Estimate Issue #8 đã được cập nhật thành 33,0 giờ và ghi chú tại báo cáo Task02. Chưa đối chiếu đủ Estimate, Start Date và Target Date của 26 Issue với baseline và phương án leveling; cần kiểm tra Project trực tiếp rồi lưu bằng chứng. |
| C14 | 100% thành viên tham gia ước lượng phần việc và có ít nhất một commit `[task03]` từ tài khoản cá nhân. | [ ] | Lịch sử Git có commit `[task03]` của Hoài (`7dd5124`), Nam (`2a79240`), Dương (`e15cf58`), Vân (`57a972f`) và Vũ (`4bbc317`). Vì vậy phần bằng chứng commit đã có; phần xác nhận ước lượng chưa đủ: các dòng WBS của Dương vẫn ghi “PM duyệt baseline”. Dương cần xác nhận O/M/P và Basis of Estimates cho `1.1.4`, `1.3.3`, `1.3.4`, `1.4.1`, `1.4.4`, `1.4.5`, `1.4.7`; sau đó QA lưu bằng chứng xác nhận của các R khác trong hồ sơ. |
| C15 | Không commit Task03 vào `main`, không sửa tệp gốc và không đưa tệp rác vào commit. | [x] | Các commit Task03 được ghi nhận trên nhánh `nhom08-66httt1`; không có commit Task03 trên `main`. Các thay đổi tập trung trong thư mục `projects/01-nckh/03-uoc-luong-nguon-luc/` và không có tệp rác trong commit. |

## Kết quả rà soát

- **Tiêu chí đã xác nhận đáp ứng:** 9/15 (C01–C08, C15).
- **Tiêu chí còn chờ hoàn thiện/đối chiếu:** 6/15 (C09–C14).
- **Rủi ro chính:** Capacity 423,63 giờ là giả định 12 tuần, chưa được cả nhóm xác nhận; phân công 42,4h đã thống nhất nhưng chưa đồng bộ đủ trên GitHub Project; chưa có Capacity theo Milestone; Estimate/Date của 26 Issue chưa được đối chiếu đầy đủ; cấu hình thiết bị, nguồn/quy mô dữ liệu và quota API còn cần bằng chứng; xác nhận PERT cá nhân của Dương và self-assessment kỹ năng chưa đủ.
- **Việc tiếp theo:** Chốt ngày và lịch rảnh từng tuần; các R xác nhận O/M/P/Basis of Estimates; nhóm tự xác nhận Skill Matrix; PM lập phương án hỗ trợ có WBS, giờ, người và mốc cụ thể rồi tính lại tải trước/sau theo từng Milestone và toàn kỳ; Tech Lead/BA bổ sung kiểm tra nguồn lực phi nhân sự; PM đồng bộ Project; QA đối chiếu bằng chứng trước khi đóng checklist.
- **Người rà soát QA/Risk:** Nguyễn Cẩm Vân.
- **Ngày rà soát:** 24/12/2026.

## Điểm kiểm tra trước khi chốt baseline

1. Đối chiếu 26 mã WBS cấp 3 với PERT/Issue; giữ riêng hai Issue cũ #4/#25 cho tới khi PM phân loại, không tự tính thành WBS mới.
2. Người R xác nhận O/M/P và Basis of Estimates; tính lại E/sigma và tổng Bottom-Up nếu có thay đổi.
3. Xác nhận công việc ẩn đã tính đủ, không trùng effort; kiểm tra 20 person-hours họp đã nằm trong O của `1.1.7`.
4. Dùng Capacity 423,63 giờ chỉ như kịch bản 12 tuần; chốt ngày bắt đầu/kết thúc và xác nhận Available Hours từng tuần trước khi gọi là Capacity khả dụng.
5. Kiểm tra trực tiếp GitHub Project, Estimate/ngày, dự toán và log commit cá nhân trước khi đóng các mục C09–C10, C13–C14.

## Xác nhận phạm vi của Nguyễn Cẩm Vân

- Nguyễn Cẩm Vân chịu trách nhiệm rà soát chất lượng hồ sơ Task03 và ghi nhận trạng thái các tiêu chí C01–C15.
- Các mục chưa xác nhận không được tự động chuyển sang `[x]` khi tài liệu liên quan được tạo; cần có dữ liệu thực tế hoặc bằng chứng trên GitHub/commit.
- Phần ước lượng của các gói WBS do Cẩm Vân phụ trách (`1.1.5`, `1.5.1`, `1.5.2`, `1.5.3`) đã được Cẩm Vân xác nhận giữ nguyên O/M/P, Estimate và Basis of Estimates trên GitHub/commit Task03 ngày 16/12/2026.
- Nguyễn Cẩm Vân đã có các commit Task03 bằng tài khoản cá nhân (`332f706`, `376a3ef`). Dương Việt Anh đã có commit `[task03]` mới hơn (`e15cf58`); cần cập nhật bằng chứng commit này thay cho lý do cũ dựa trên `6135765`. Việc có commit chưa tự chứng minh R đã xác nhận các ước lượng WBS của mình.

## Xác nhận duyệt của người dùng

- **Ngày duyệt:** 17/12/2026.
- **Phạm vi được duyệt:** PERT và giờ rảnh của Nguyễn Cẩm Vân; vai trò rà soát QA/Risk của Cẩm Vân.
- **Kết quả tại ngày 17/12:** Cẩm Vân xác nhận 4 gói PERT, tổng E 40,5 giờ và Capacity 27 giờ theo khoảng tính khi đó. Con số 27 giờ thuộc baseline thời gian cũ; không được dùng làm xác nhận cho kịch bản 12 tuần mới. Mức 8 giờ rảnh/tuần và Capacity 72 giờ trong kịch bản hiện tại cần Cẩm Vân xác nhận lại.
- **Điều kiện:** Không chuyển tiêu chí checklist còn thiếu bằng chứng sang `[x]`. C09–C14 tiếp tục ở `[ ]` cho đến khi có dữ liệu/xác nhận tương ứng.
