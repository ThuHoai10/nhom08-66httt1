# 01. Cơ cấu và năng lực nguồn lực

> **Trạng thái:** Bản dự thảo cho nhóm trưởng tổng hợp từ hồ sơ Task01. Năng lực cá nhân, lịch học/thi, cấu hình máy và ngân sách thực tế chưa được các thành viên xác nhận; các con số có nhãn “giả định/đề xuất” không phải dữ liệu khảo sát.

## 1. Cơ cấu nguồn lực (RBS)

| RBS | Nguồn lực | Nhu cầu/đơn vị | Phương án hiện tại |
|---|---|---|---|
| 1 | Nhân lực | Person-hours theo PERT; kỹ năng 1–5; giờ rảnh/tuần; Focus Factor | 5 thành viên theo vai trò PM, BA, Tech Lead, QA/Risk, Dev/Docs; nhu cầu cơ sở `176.67` giờ. |
| 2 | Hạ tầng và thiết bị | Số máy, CPU/RAM/GPU; giờ GPU; tháng thuê | Dự kiến dùng laptop cá nhân và demo local. Không cần GPU cục bộ nếu dùng API AI; cấu hình từng máy cần kiểm tra. |
| 3 | Phần mềm, API và dữ liệu | Tài khoản, tokens/calls, dung lượng, giấy phép | Git/GitHub, IDE, Node/Python/PostgreSQL và thư viện mã nguồn mở; 1 API AI chưa chọn; dữ liệu minh họa/ẩn danh. |
| 4 | Ngân sách và dự phòng | VND; chi phí trực tiếp, shadow cost nhân công, contingency | Ưu tiên công cụ miễn phí; đề xuất trần API và dự phòng trình bày ở `05_du_toan_chi_phi_va_ha_tang.md`. |

## 2. Quỹ giờ khả dụng (Capacity)

Công thức: `Available = số tuần × giờ rảnh/tuần × Focus Factor`. Do chưa có lịch học/thi và lịch cá nhân, phép tính dưới đây dùng **giả định kế hoạch**: 10 tuần hoạt động, 6 giờ rảnh/tuần/người sau khi trừ lịch học thường kỳ, `Focus Factor = 0.75`.

| Thành viên | Vai trò | Tuần | Giờ rảnh/tuần (giả định) | Focus Factor | Available (giờ) | Cần xác nhận |
|---|---|---:|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài | PM | 10 | 6 | 0.75 | 45 | Lịch học/thi và thời gian cá nhân |
| Nguyễn Hải Nam | BA | 10 | 6 | 0.75 | 45 | Lịch học/thi và thời gian cá nhân |
| Dương Việt Anh | Tech Lead | 10 | 6 | 0.75 | 45 | Lịch học/thi và thời gian cá nhân |
| Nguyễn Cẩm Vân | QA/Risk | 10 | 6 | 0.75 | 45 | Lịch học/thi và thời gian cá nhân |
| Nguyễn Lê Anh Vũ | Dev/Docs | 10 | 6 | 0.75 | 45 | Lịch học/thi và thời gian cá nhân |
| **Tổng** |  |  |  |  | **225** | Cập nhật khi nhóm thống nhất ngày bắt đầu và lịch khả dụng |

Mỗi thành viên Task01 nêu khoảng 6–8 giờ/tuần trong phần giả định dự án; mức 6 giờ được dùng như kịch bản thận trọng. Nhóm trưởng cần yêu cầu thành viên xác nhận lại sau khi trừ tuần thi, lịch bận và thời điểm bắt đầu thật.

## 3. Ma trận kỹ năng (thang 1–5)

Thang tham chiếu: 1 = mới làm quen; 2 = cần hướng dẫn; 3 = có thể làm việc độc lập ở mức cơ bản; 4 = thành thạo; 5 = có thể hướng dẫn người khác. Các điểm dưới đây là **điểm khởi tạo đề xuất theo vai trò trong Task01, chưa phải tự đánh giá của thành viên**. Trước khi baseline, từng người cần sửa điểm của mình và ghi căn cứ (môn học, bài tập hoặc sản phẩm đã làm).

| Thành viên | PM/điều phối | BA/nghiên cứu | Kiến trúc/backend | Frontend | AI/prompt | QA/rủi ro | Tài liệu/demo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Thu Hoài (PM) | 3* | 2* | 1* | 1* | 1* | 2* | 3* |
| Hải Nam (BA) | 2* | 3* | 1* | 1* | 2* | 2* | 3* |
| Việt Anh (Tech Lead) | 2* | 2* | 3* | 2* | 2* | 2* | 2* |
| Cẩm Vân (QA/Risk) | 2* | 2* | 1* | 1* | 2* | 3* | 2* |
| Anh Vũ (Dev/Docs) | 2* | 2* | 2* | 3* | 2* | 2* | 3* |

`*` Chưa được thành viên xác nhận; không dùng điểm này để kết luận năng lực thực tế.

### Khoảng trống kỹ năng và điểm nghẽn dự kiến

| Rủi ro | WBS liên quan | Biện pháp đề xuất |
|---|---|---|
| Chưa rõ kinh nghiệm tích hợp API AI và đánh giá nội dung sư phạm | `1.4.2`–`1.4.5`, `1.5.3` | Ghép cặp Tech Lead–Dev/Docs; QA lập rubric kiểm tra; giáo viên/người dùng góp ý nếu tiếp cận được. |
| Giao diện và tài liệu demo tập trung ở Dev/Docs | `1.3.3`, `1.4.1`, `1.6.3`–`1.6.4` | Chỉ định Tech Lead backup giao diện/tích hợp; PM/BA rà soát tài liệu theo checklist. |
| Kiểm thử/risk phụ thuộc QA/Risk | `1.5.1`–`1.5.4` | Dev/Docs chạy hồi quy theo test case; Tech Lead hỗ trợ phân tích lỗi kỹ thuật. |
| BA là đầu mối khảo sát và đặc tả | `1.2.1`–`1.2.4` | PM hỗ trợ liên hệ; một thành viên khác ghi biên bản/tổng hợp để tránh điểm nghẽn đơn. |

## 4. Công việc ẩn và cách phân bổ

Họp/điều phối nằm trong `1.1.3`; thu thập và làm sạch dữ liệu trong `1.2.1`–`1.2.2`; chuẩn bị dữ liệu test trong `1.5.1`; tích hợp trong `1.4.6`; sửa lỗi và hồi quy trong `1.5.4`; báo cáo/slide/rehearsal trong `1.6.3`–`1.6.4`. Các giờ này đã nằm trong PERT của các gói tương ứng, không cộng thêm lần nữa.

## 5. Điều kiện xác nhận trước khi chốt

- Mỗi thành viên tự xác nhận giờ khả dụng, lịch thi và điểm kỹ năng.
- Tech Lead xác nhận cấu hình máy và chọn cách chạy local/API; không mặc định cần GPU.
- BA/PM xác nhận nguồn dữ liệu và khả năng tiếp cận người tham gia khảo sát.
- Nhóm xác nhận mức chi API tối đa; không dùng dữ liệu cá nhân học sinh và không đưa API key lên GitHub.
