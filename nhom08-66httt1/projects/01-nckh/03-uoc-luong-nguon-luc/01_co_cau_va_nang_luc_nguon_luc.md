# 01. Cơ cấu và năng lực nguồn lực

> **Trạng thái:** Báo cáo dùng **12 tuần kế hoạch** làm quy ước xấp xỉ cho yêu cầu hoàn thành trong khoảng 3 tháng; đây chưa phải phép tính theo ngày bắt đầu/kết thúc lịch cụ thể. Với quy ước này, Capacity hiệu dụng kế hoạch của nhóm là **423,63 giờ**, cao hơn Demand PERT **328,5 giờ** 95,13 giờ (khoảng 28,9%). Giờ rảnh/tuần dưới đây là **giả định lập kế hoạch**, chưa phải xác nhận khả dụng thực tế của cả năm thành viên; riêng mức của Việt Anh và Anh Vũ được đặt để Capacity kế hoạch không thấp hơn Demand đang gán. Nhóm đã thống nhất phân công 42,4 giờ hỗ trợ trong 7 WBS; chi tiết ở tệp `03`. Đối chiếu WBS với Task01 và ma trận Task02 tại [`02_bang_anh_xa_wbs_issues.md`](../02-github-projects/02_bang_anh_xa_wbs_issues.md).

## 1. Cơ cấu nguồn lực (RBS)

| RBS | Nguồn lực | Đơn vị cần ghi nhận | Cơ sở hiện tại / việc cần xác nhận |
|---|---|---|---|
| 1 | Nhân lực | Person-hours; kỹ năng 1–5; giờ khả dụng/tuần; Focus Factor | Capacity kế hoạch: 12 tuần cho mọi thành viên, giờ rảnh/tuần khác nhau, Focus Factor 0,75; tổng Capacity hiệu dụng 423,63 giờ. Mức này cao hơn Demand PERT 328,5 giờ 95,13 giờ; cần xác nhận giờ thực tế trước khi chốt. |
| 2 | Hạ tầng và thiết bị | Cấu hình CPU/RAM/GPU; giờ GPU; tháng thuê | Baseline được nhóm trưởng duyệt: dùng 5 laptop cá nhân, ưu tiên chạy demo local; VPS/cloud là phương án dự phòng theo dự toán file `05`. Cấu hình máy cụ thể được kiểm tra trước khi cài đặt/chạy demo. |
| 3 | Phần mềm, API và dữ liệu | Tài khoản; lượt gọi/token; dung lượng; giấy phép | Nhóm trưởng duyệt định hướng dùng Git/GitHub, công cụ mã nguồn mở, ưu tiên Free Tier/local và dữ liệu minh họa/ẩn danh. Khối lượng dữ liệu và nhà cung cấp/quota API là thông số triển khai cần chốt trong các WBS tương ứng; không đưa khóa API hoặc dữ liệu cá nhân học sinh lên repository. |
| 4 | Ngân sách và dự phòng | VNĐ; chi phí trực tiếp; dự phòng 10–20% | Nhóm trưởng duyệt phương án cơ sở 0 VNĐ và khoản dự phòng tối đa theo file `05`; đây là baseline ngân sách kế hoạch, không phải chứng từ chi phí hay báo giá dịch vụ. Chỉ phát sinh khoản chi sau khi đối chiếu giá thực tế và ghi nhận chi phí. |

### 1.1. Liên kết với Task02

Task01 có **26 gói WBS cấp cuối**. Ảnh Issue list do nhóm cung cấp cho Task03 hiện cho thấy **28 Issue: 26 Open và 2 Closed**. Hai Issue đã đóng là `#1 [WBS 1.1.1] Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git` và `#2 [WBS 1.1.2] Chốt bối cảnh, mục tiêu SMART và các bên liên quan`. Đây là trạng thái sau giai đoạn Task02; không ghi ngược trạng thái Done vào báo cáo Task02.

Vì Task01 chỉ có 26 mã WBS nhưng Issue list có 28 Issue, hiện còn chênh **2 Issue cần đối chiếu** với 26 mã WBS (có thể là Issue trùng hoặc đầu việc bổ sung; chưa đủ căn cứ để kết luận). Không suy ra phạm vi WBS tăng lên 28. Vì vậy:

- Bảng PERT toàn kỳ vẫn bao phủ 26 gói. Khi lập kế hoạch từ ngày rà soát trở đi, tách riêng effort thực tế đã dùng cho gói hoàn thành, effort còn lại của gói đang làm và E đầy đủ của gói chưa bắt đầu. Nếu không có time log, ghi rõ số giờ hoàn thành là ước lượng hồi cứu, không trình bày như số đo thực tế.
- Đối chiếu tiêu đề và mã WBS của toàn bộ 28 Issue trước khi ghi link/ID; xác định rõ 2 Issue chênh lệch và không tính chúng thành gói WBS mới nếu chưa có phê duyệt thay đổi phạm vi.
- Dùng cột `R` trong RACI Task01 làm người chịu trách nhiệm dự kiến khi lập PERT. Chỉ coi đó là assignee trên Project sau khi kiểm tra trực tiếp.
- Sau khi nhóm xác nhận O/M/P và cân bằng nguồn lực, đồng bộ `Estimate` theo E và ngày mục tiêu lên các Issue tương ứng với 26 mã WBS; giữ lịch sử Done của `1.1.1` và `1.1.2`.
- Không suy ra effort hoặc mức hoàn thành từ số lượng Draft item/Issue; một gói có thể tốn nhiều giờ hơn gói khác.

### 1.2. Số gói WBS theo người R trong RACI

| Thành viên | Vai trò | Số gói WBS có tên ở cột R | Diễn giải |
|---|---|---:|---|
| Nguyễn Thị Thu Hoài | PM | 2 | Điều phối phạm vi và kế hoạch. |
| Nguyễn Hải Nam | BA | 6 | Nghiên cứu, khảo sát và đặc tả yêu cầu. |
| Dương Việt Anh | Tech Lead | 7 | Thiết kế kỹ thuật và các gói xây dựng/tích hợp. |
| Nguyễn Cẩm Vân | QA/Risk | 4 | RACI giao các gói kiểm thử và chất lượng. |
| Nguyễn Lê Anh Vũ | Dev/Docs | 7 | Repository, giao diện, một số gói AI và bàn giao. |
| **Tổng** |  | **26** | Đếm theo số gói WBS, không phải tổng giờ hay mức tải. |

Số gói khác nhau chưa chứng minh tải công việc mất cân bằng. Kết luận tải chỉ được đưa ra sau khi có E theo PERT và giờ khả dụng đã xác nhận; nếu một người vượt ngưỡng, nhóm điều chỉnh effort/phân công RACI cùng người phụ trách và cập nhật nhất quán ở Task02. Hai Issue chênh lệch phải được phân loại riêng, không cộng vào tải WBS cho tới khi xác định chúng là đầu việc in-scope được phê duyệt.

## 2. Thời gian và quỹ giờ khả dụng (Capacity)

**Khoảng thực hiện:** Task04 đã được điều chỉnh về thời lượng **3 tháng**. Bảng Capacity này dùng quy ước **12 tuần** để tính baseline; khi Task04 chốt ngày bắt đầu/kết thúc cụ thể, PM thay quy ước 12 tuần bằng số ngày/tuần khả dụng thực tế và tính lại Capacity. Không xem 12 tuần là một khoảng ngày lịch cố định nếu ngày đầu/cuối của baseline khác.

Nhóm trưởng cho biết tuần **21/12–27/12/2026** và các ngày **thứ Tư, thứ Bảy** có thể bận học/thi nhưng không phải ngày nghỉ hoàn toàn. Các mức giờ rảnh trong bảng là **kịch bản kế hoạch theo Demand hiện tại**, không được mô tả là lịch đã được từng thành viên xác nhận. Focus Factor **0,75** là giả định baseline đã được nhóm trưởng duyệt. Trước khi chốt Capacity, mỗi thành viên cần xác nhận khả năng theo từng tuần, đặc biệt tuần thi; PM tổng hợp theo lịch thực tế, không suy từ mức Demand để kết luận người đó rảnh.

Công thức: `Capacity hiệu dụng = giờ có thể dành cho dự án × Focus Factor`. Focus Factor `0,75` nghĩa là dự kiến khoảng 75% quỹ giờ dành cho dự án trở thành thời gian tập trung hữu ích; phần còn lại dành cho gián đoạn, trao đổi và chuyển đổi giữa các việc.

Bảng dưới đây mô tả **Capacity kế hoạch cho quy ước 12 tuần**, chưa phải Capacity thực tế đã xác nhận. Tổng Capacity theo giả định là **423,63 giờ**, cao hơn Demand PERT **328,5 giờ** 95,13 giờ; khoảng chênh này không tự chứng minh tải từng người đã cân bằng.

| Thành viên | Vai trò | Số tuần kế hoạch | Giờ rảnh/tuần (giả định kế hoạch) | Focus Factor | Capacity kế hoạch (giờ) |
|---|---|---:|---:|---:|---:|
| Nguyễn Thị Thu Hoài | PM | 12 | 8 | 0,75 | 72 |
| Nguyễn Hải Nam | BA | 12 | 10 | 0,75 | 90 |
| Dương Việt Anh | Tech Lead | 12 | 9,73 | 0,75 | 87,57 |
| Nguyễn Cẩm Vân | QA/Risk | 12 | 8 | 0,75 | 72 |
| Nguyễn Lê Anh Vũ | Dev/Docs | 12 | 11,34 | 0,75 | 102,06 |
| **Tổng** |  |  | **47,07 giờ/tuần** |  | **423,63** |

Kế hoạch nên ưu tiên phiên làm việc dài vào các ngày ít vướng lịch học; không mặc định thứ Tư, thứ Bảy hoặc tuần thi là không làm được. Lịch từng tuần có thể dao động, nhưng cần được từng thành viên xác nhận trước khi các giá trị trên được gọi là Capacity khả dụng. Các mức hiện tại được đặt khác nhau theo Demand PERT nên phải được xem là giả định cho tới khi có xác nhận cá nhân.


Khi rà tải, ưu tiên xem xét chuyển phần hỗ trợ có thể tách riêng—chuẩn bị tài liệu, dữ liệu kiểm thử, chạy hồi quy, tổng hợp báo cáo/slide—cho thành viên còn capacity và phù hợp kỹ năng. Nhóm trưởng đồng ý hỗ trợ dự phòng; phạm vi hỗ trợ cần được nhóm chốt theo đầu việc và kỹ năng, không tự đổi RACI/Assignee. Nếu chuyển trách nhiệm chính, nhóm phải thống nhất và cập nhật đồng bộ RACI, PERT, Issue/Assignee. Các gói kiến trúc và tích hợp kỹ thuật cần giữ người có chuyên môn làm R; có thể bố trí người dự phòng pair work cho phần phù hợp để giảm phụ thuộc.

## 3. Ma trận kỹ năng (thang 1–5)

Thang tham chiếu: 1 = mới làm quen; 2 = cần hướng dẫn; 3 = làm việc độc lập ở mức cơ bản; 4 = thành thạo; 5 = có thể hướng dẫn người khác. Điểm ban đầu được ước lượng theo vai trò, không phải tự đánh giá của cả nhóm. Nguyễn Hải Nam và Nguyễn Lê Anh Vũ đã xác nhận điểm của mình; ba thành viên còn lại cần tự rà và xác nhận hoặc đề nghị chỉnh trước khi Skill Matrix được coi là đã được cả nhóm xác nhận. Không gán minh chứng kinh nghiệm cá nhân chưa được cung cấp.

| Thành viên | PM/điều phối | BA/nghiên cứu | Kiến trúc/backend | Frontend | AI/prompt | QA/rủi ro | Tài liệu/demo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nguyễn Thị Thu Hoài (PM) | 3 | 2 | 1 | 1 | 1 | 2 | 3 |
| Nguyễn Hải Nam (BA) ✔ | 2 | 3 | 1 | 1 | 2 | 2 | 3 |
| Dương Việt Anh (Tech Lead) | 2 | 2 | 3 | 2 | 2 | 2 | 2 |
| Nguyễn Cẩm Vân (QA/Risk) | 2 | 2 | 1 | 1 | 2 | 3 | 2 |
| Nguyễn Lê Anh Vũ (Dev/Docs) ✔ | 2 | 2 | 2 | 3 | 2 | 2 | 3 |

Điểm chưa có dấu ✔ là điểm khởi tạo theo vai trò, cần người đó tự xác nhận. ✔ = thành viên đã tự xác nhận giữ nguyên điểm: Nguyễn Hải Nam (15/12/2026) và Nguyễn Lê Anh Vũ (17/12/2026). Ma trận vì vậy **chưa phải self-assessment đủ 5/5 thành viên**.

### Khoảng trống kỹ năng và điểm nghẽn cần theo dõi

| Skill Gap / SPOF dự kiến | WBS liên quan | Người dự phòng đề xuất | Hành động hỗ trợ/đào tạo |
|---|---|---|---|
| Kiến trúc và tích hợp AI tập trung ở Tech Lead; kỹ năng AI/prompt chưa có người được chấm trên mức cơ bản | `1.3.3`–`1.3.4`, `1.4.1`, `1.4.4`–`1.4.5`, `1.4.7` | Nguyễn Lê Anh Vũ phối hợp Dương Việt Anh | Pair review kiến trúc/API; ghi hướng dẫn chạy, xử lý timeout/quota; Vũ thực hành theo checklist trước khi nhận phần tích hợp độc lập. |
| Frontend, thao tác bản nháp và một số luồng AI tập trung ở Dev/Docs | `1.3.2`, `1.4.2`–`1.4.3`, `1.4.6`, `1.5.4` | Dương Việt Anh | Chia sẻ cấu trúc giao diện và quy trình build; Tech Lead review PR/tài liệu chạy để có thể hỗ trợ khi Vũ bận. |
| Khảo sát, truy vết và đặc tả yêu cầu tập trung ở BA | `1.2.1`–`1.2.4`, `1.3.1` | Nguyễn Thị Thu Hoài; Nguyễn Cẩm Vân hỗ trợ rà câu hỏi/dữ liệu | Dùng biểu mẫu chung để ghi nguồn, kết quả và giới hạn; PM hỗ trợ điều phối lịch, QA rà ẩn danh và tiêu chí thu thập. |
| Kiểm thử và đánh giá chất lượng tập trung ở QA/Risk | `1.5.1`–`1.5.3` | Nguyễn Hải Nam (**đã đồng ý**, 15/12/2026) và Nguyễn Lê Anh Vũ (**đã đồng ý**, 17/12/2026) | QA hướng dẫn cách chạy test case; BA/Dev chạy hồi quy theo checklist, Vân giữ quyền tổng hợp và kết luận QA. |
| Điều phối và quyết định quản lý tập trung ở PM | `1.1.2`, `1.1.7` và các quyết định phạm vi | Nguyễn Hải Nam hỗ trợ ghi biên bản/trạng thái (**đã đồng ý**, 15/12/2026) | Duy trì log quyết định, mốc và người thay thế khi PM bận; vấn đề phạm vi vẫn theo thẩm quyền RACI/Task01. |

Các hướng dự phòng trong ma trận kỹ năng vẫn là đề xuất theo vai trò. Riêng phần hỗ trợ 42,4 giờ qua 7 WBS đã được nhóm thống nhất và trình bày tại tệp `03`; R của mỗi WBS vẫn giữ trách nhiệm chính. PM cần đồng bộ người hỗ trợ vào Project và ghi nhận lịch thực hiện.

## 4. Công việc phối hợp và nguồn lực phi nhân lực

Các việc phối hợp cần được tính vào effort của gói tương ứng, tránh bỏ sót hoặc đếm hai lần: họp/điều phối trong `1.1.7`; thu thập tài liệu và khảo sát trong `1.2.1`–`1.2.2`; tích hợp trong `1.4.6`–`1.4.7`; chuẩn bị dữ liệu test, chạy kiểm thử và sửa lỗi trong `1.5.1`–`1.5.3`; báo cáo, hướng dẫn, slide/demo trong `1.5.4`. Người ước lượng ghi rõ phần phối hợp đã tính trong Basis of Estimates ở file PERT.

| Nhóm nguồn lực | Baseline/đề xuất hiện có | Việc cần xác nhận |
|---|---|---|
| Thiết bị / compute | Baseline nhóm trưởng duyệt: 5 laptop cá nhân, ưu tiên local; không mặc định cần GPU rời hoặc cloud. | Kiểm tra tương thích stack trên máy dùng để demo; dùng phương án VPS nếu local/Free Tier không đáp ứng. Đây là kiểm tra triển khai, không còn là mục chờ phê duyệt kế hoạch. |
| Phần mềm / API | Baseline nhóm trưởng duyệt: công cụ mã nguồn mở/Free Tier, API AI trong giới hạn dự toán file `05`; phương án trả phí là dự phòng. | Tech Lead chốt nhà cung cấp, quota và phiên bản ở WBS `1.3.4`, rồi kiểm tra hạn mức/điều khoản trước khi sử dụng; không commit khóa API. |
| Dữ liệu | Baseline nhóm trưởng duyệt: dữ liệu minh họa hoặc ẩn danh; không dùng dữ liệu cá nhân học sinh. | BA ghi nguồn, quyền sử dụng, quy mô thực tế và các bước làm sạch khi khảo sát/chuẩn bị dữ liệu; không ghi dữ liệu chưa thu thập thành kết quả. |
| Ngân sách | Nhóm trưởng duyệt phương án cơ sở 0 VNĐ cùng khoản dự phòng trong file `05`. | Trước khi phát sinh chi phí, đối chiếu giá/quota tại thời điểm mua và ghi lại khoản chi thực tế; sự phê duyệt baseline không đồng nghĩa đã mua dịch vụ. |

## 5. Việc cần xác nhận để hoàn thiện baseline

- Từng thành viên xác nhận số giờ có thể dành cho dự án theo từng tuần; nếu dùng đúng ngày lịch của Task04, PM tính lại tổng số tuần/ngày khả dụng thay vì mặc định 12 tuần.
- Focus Factor `0.75` là giá trị nhóm trưởng đã chọn cho kịch bản; chỉ đổi nếu dữ liệu thực tế của nhóm cho thấy cần điều chỉnh trong khoảng `0.70–0.80`.
- Ma trận kỹ năng hiện mới có xác nhận của Nam và Vũ; Hoài, Việt Anh và Vân tự rà điểm, rồi nhóm thống nhất các backup đề xuất trước khi dùng làm phân công.
- Người có tên ở cột R lập O/M/P và Basis of Estimates cho các WBS được giao trong file PERT; nhóm kiểm tra công việc ẩn và tránh đếm trùng effort.
- Đối chiếu 26 mã với mục công việc Task02; điền link/ID và assignee thực tế sau khi xác minh Project. Báo cáo Task02 hiện chưa xác nhận những trường này.
- Sau cân bằng tải, cập nhật E và ngày đã thống nhất lên Project; kiểm tra lại Capacity, Utilization và chênh lệch giữa các thành viên trước khi nộp.
- Xác nhận khả năng chạy trên laptop, phương án API/dữ liệu và mức chi tối đa; không đưa secret hoặc dữ liệu cá nhân nhạy cảm lên GitHub.
