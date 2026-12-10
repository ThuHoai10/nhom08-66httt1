# 01. Cơ cấu và năng lực nguồn lực

> **Trạng thái:** Bản cơ sở để nhóm xác nhận và hoàn thiện Task03. Nội dung được đối chiếu với baseline Task01 và báo cáo ánh xạ Task02 tại [`bao_cao_anh_xa_github_projects.md`](../02-github-projects/bao_cao_anh_xa_github_projects.md). Vai trò và số gói WBS dưới đây lấy từ RACI; chưa được hiểu là phân công/assignee đã xác nhận trên GitHub Projects.

## 1. Cơ cấu nguồn lực (RBS)

| RBS | Nguồn lực | Đơn vị cần ghi nhận | Cơ sở hiện tại / việc cần xác nhận |
|---|---|---|---|
| 1 | Nhân lực | Person-hours; kỹ năng 1–5; giờ khả dụng/tuần; Focus Factor | 5 thành viên theo vai trò trong danh sách nhóm. Effort phải tính từ PERT ở file `02_bang_uoc_luong_pert_wbs.md`; chưa có tổng effort được xác nhận. |
| 2 | Hạ tầng và thiết bị | Cấu hình CPU/RAM/GPU; giờ GPU; tháng thuê | Dự kiến dùng máy cá nhân và chạy thử/demo local. Từng thành viên cần xác nhận cấu hình; chỉ thuê hoặc dùng cloud khi giải pháp được chọn yêu cầu. |
| 3 | Phần mềm, API và dữ liệu | Tài khoản; lượt gọi/token; dung lượng; giấy phép | Git/GitHub, IDE và thư viện mã nguồn mở; nhà cung cấp API AI và nguồn dữ liệu chưa được chốt. Dùng dữ liệu minh họa/ẩn danh, không đưa khóa API lên repository. |
| 4 | Ngân sách và dự phòng | VNĐ; chi phí trực tiếp; dự phòng 10–20% | Ưu tiên công cụ miễn phí. Trần API, chi phí hosting/khảo sát và dự phòng cần được nhóm xác nhận; chi tiết lập tại `05_du_toan_chi_phi_va_ha_tang.md` nếu nhóm sử dụng file này. |

### 1.1. Liên kết với Task02

Task01 có **26 gói WBS cấp cuối**. Ảnh Issue list do nhóm cung cấp cho Task03 hiện cho thấy **28 Issue: 26 Open và 2 Closed**. Hai Issue đã đóng là `#1 [WBS 1.1.1] Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git` và `#2 [WBS 1.1.2] Chốt bối cảnh, mục tiêu SMART và các bên liên quan`. Đây là trạng thái sau giai đoạn Task02; không ghi ngược trạng thái Done vào báo cáo Task02.

Vì Task01 chỉ có 26 mã WBS nhưng Issue list có 28 Issue, hiện còn chênh **2 Issue cần đối chiếu** với 26 mã WBS (có thể là Issue trùng hoặc đầu việc bổ sung; chưa đủ căn cứ để kết luận). Không suy ra phạm vi WBS tăng lên 28. Vì vậy:

- Lập ước lượng cho đủ 26 gói WBS, kể cả `1.1.1` và `1.1.2` đã Done; dùng effort thực tế nếu có log, nếu không thì ghi PERT hồi cứu cùng căn cứ.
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

## 2. Quỹ giờ khả dụng (Capacity)

Công thức: `Available Hours = số tuần × giờ rảnh/tuần × Focus Factor`. Chưa có lịch học/thi, lịch cá nhân và ngày bắt đầu/kết thúc được các thành viên xác nhận. Bảng dưới đây là **kịch bản minh họa**, không phải capacity baseline: giả sử 10 tuần, 6 giờ rảnh/tuần/người và Focus Factor `0.75`.

| Thành viên | Vai trò | Số tuần (giả định) | Giờ rảnh/tuần (giả định) | Focus Factor | Available (giả định, giờ) | Cần xác nhận |
|---|---|---:|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài | PM | 10 | 6 | 0.75 | 45 | Lịch học/thi, thời gian cá nhân, tuần bắt đầu/kết thúc |
| Nguyễn Hải Nam | BA | 10 | 6 | 0.75 | 45 | Lịch học/thi, thời gian cá nhân, tuần bắt đầu/kết thúc |
| Dương Việt Anh | Tech Lead | 10 | 6 | 0.75 | 45 | Lịch học/thi, thời gian cá nhân, tuần bắt đầu/kết thúc |
| Nguyễn Cẩm Vân | QA/Risk | 10 | 6 | 0.75 | 45 | Lịch học/thi, thời gian cá nhân, tuần bắt đầu/kết thúc |
| Nguyễn Lê Anh Vũ | Dev/Docs | 10 | 6 | 0.75 | 45 | Lịch học/thi, thời gian cá nhân, tuần bắt đầu/kết thúc |
| **Tổng minh họa** |  |  |  |  | **225** | Không dùng làm số liệu thực tế trước khi từng người xác nhận. |

Chưa tính Utilization vì các giá trị E trong bảng PERT còn phải được từng người ước lượng. Sau khi có E và capacity thực tế, tính `Utilization = tổng E được giao / Available Hours × 100%` cho từng người và theo giai đoạn. Không dùng tỷ lệ số issue thay cho tỷ lệ effort.

## 3. Ma trận kỹ năng (thang 1–5)

Thang tham chiếu: 1 = mới làm quen; 2 = cần hướng dẫn; 3 = làm việc độc lập ở mức cơ bản; 4 = thành thạo; 5 = có thể hướng dẫn người khác. Các điểm `*` là **giá trị khởi tạo theo vai trò**, chưa phải tự đánh giá và chưa đủ căn cứ để chốt năng lực.

| Thành viên | PM/điều phối | BA/nghiên cứu | Kiến trúc/backend | Frontend | AI/prompt | QA/rủi ro | Tài liệu/demo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nguyễn Thị Thu Hoài (PM) | 3* | 2* | 1* | 1* | 1* | 2* | 3* |
| Nguyễn Hải Nam (BA) | 2* | 3* | 1* | 1* | 2* | 2* | 3* |
| Dương Việt Anh (Tech Lead) | 2* | 2* | 3* | 2* | 2* | 2* | 2* |
| Nguyễn Cẩm Vân (QA/Risk) | 2* | 2* | 1* | 1* | 2* | 3* | 2* |
| Nguyễn Lê Anh Vũ (Dev/Docs) | 2* | 2* | 2* | 3* | 2* | 2* | 3* |

Mỗi thành viên cần tự rà soát điểm của mình và bổ sung căn cứ như môn học, bài tập hoặc sản phẩm đã làm. Không dùng điểm tạm để kết luận một cá nhân có/không có năng lực thực tế.

### Khoảng trống kỹ năng và điểm nghẽn cần theo dõi

| Rủi ro / điểm nghẽn dự kiến | WBS liên quan | Biện pháp đề xuất |
|---|---|---|
| Chưa xác nhận kinh nghiệm tích hợp API AI và đánh giá nội dung | `1.4.3`–`1.4.5`, `1.4.7`, `1.5.3` | Ghép cặp Tech Lead với người thực hiện; QA xây tiêu chí kiểm tra; ghi rõ giới hạn và nguồn tham khảo. |
| Gói kiến trúc/tích hợp tập trung ở Tech Lead theo RACI | `1.3.3`–`1.3.4`, `1.4.1`, `1.4.4`–`1.4.5`, `1.4.7` | Bố trí người dự phòng cùng rà sơ đồ, hướng dẫn chạy và quy trình xử lý lỗi; xác nhận lại tải sau PERT. |
| Giao diện, một số luồng AI và tài liệu bàn giao có nhiều đầu việc ở Dev/Docs | `1.3.2`, `1.4.2`–`1.4.3`, `1.4.6`, `1.5.4` | Tech Lead backup kỹ thuật; PM/BA rà tài liệu và nghiệm thu theo checklist; điều chuyển nếu Utilization vượt ngưỡng. |
| Nghiên cứu/khảo sát/đặc tả tập trung ở BA theo RACI | `1.2.1`–`1.2.4`, `1.3.1` | PM hỗ trợ tiếp cận người tham gia; thành viên dự phòng ghi biên bản và kiểm tra truy vết yêu cầu. |
| Kiểm thử và đánh giá tập trung ở QA/Risk | `1.5.1`–`1.5.3` | Dev chạy hồi quy theo test case; Tech Lead hỗ trợ phân tích lỗi; thành viên khác rà kết quả trước bàn giao. |

Đây là rủi ro dự kiến dựa trên phân vai, chưa phải kết luận về kỹ năng cá nhân. Xác định Skill Gap/SPOF cuối cùng sau khi thành viên xác nhận ma trận kỹ năng và các gói có rủi ro cao trong PERT.

## 4. Công việc phối hợp và nguồn lực phi nhân lực

Các việc phối hợp cần được tính vào effort của gói tương ứng, tránh bỏ sót hoặc đếm hai lần: họp/điều phối trong `1.1.7`; thu thập tài liệu và khảo sát trong `1.2.1`–`1.2.2`; tích hợp trong `1.4.6`–`1.4.7`; chuẩn bị dữ liệu test, chạy kiểm thử và sửa lỗi trong `1.5.1`–`1.5.3`; báo cáo, hướng dẫn, slide/demo trong `1.5.4`. Người ước lượng ghi rõ phần phối hợp đã tính trong Basis of Estimates ở file PERT.

| Nhóm nguồn lực | Cách xác minh trước khi chốt |
|---|---|
| Thiết bị / compute | Ghi CPU, RAM, GPU và khả năng chạy prototype trên máy từng người; chỉ tính giờ GPU/cloud nếu phương án kỹ thuật thực sự cần. |
| Phần mềm / API | Liệt kê công cụ, giấy phép, tài khoản và hạn mức; xác nhận API AI trước khi ước lượng lượt gọi/token và chi phí. |
| Dữ liệu | Ghi nguồn, quyền sử dụng, dung lượng và công sức làm sạch/ẩn danh; không mặc định đã có khảo sát hoặc bộ dữ liệu. |
| Ngân sách | Tách chi phí trực tiếp và dự phòng rủi ro 10–20%; ghi đơn giá/giả định ở tệp dự toán, không tự ghi chi phí đã phát sinh khi chưa có chứng từ. |

## 5. Việc cần xác nhận để hoàn thiện baseline

- Mỗi thành viên xác nhận giờ khả dụng theo tuần sau khi trừ lịch học, lịch thi và bận cá nhân; chốt số tuần và Focus Factor trong khoảng `0.70–0.80`.
- Mỗi thành viên xác nhận ma trận kỹ năng bằng căn cứ phù hợp; thống nhất người dự phòng cho các gói có điểm nghẽn.
- Người có tên ở cột R lập O/M/P và Basis of Estimates cho các WBS được giao trong file PERT; nhóm kiểm tra công việc ẩn và tránh đếm trùng effort.
- Đối chiếu 26 mã với mục công việc Task02; điền link/ID và assignee thực tế sau khi xác minh Project. Báo cáo Task02 hiện chưa xác nhận những trường này.
- Sau cân bằng tải, cập nhật E và ngày đã thống nhất lên Project; kiểm tra lại Capacity, Utilization và chênh lệch giữa các thành viên trước khi nộp.
- Xác nhận cấu hình máy, phương án API/dữ liệu và mức chi tối đa; không đưa secret hoặc dữ liệu cá nhân nhạy cảm lên GitHub.
