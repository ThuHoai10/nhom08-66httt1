# 01. Cơ cấu và năng lực nguồn lực

> **Người phụ trách:** Nguyễn Thị Thu Hoài (PM). Đây là khung để nhóm nhận diện nguồn lực và thu thập dữ liệu thực tế. Chưa điền giờ khả dụng, điểm kỹ năng, cấu hình thiết bị hoặc ngân sách; mỗi thành viên cần tự cung cấp và xác nhận thông tin của mình.

## 1. Cơ cấu phân rã nguồn lực (RBS)

| Nhóm RBS | Thành phần cần ghi nhận | Đơn vị | Nguồn dữ liệu / người xác nhận | Nhu cầu / kết quả ước lượng |
|---|---|---|---|---|
| 1. Nhân lực | Vai trò, kỹ năng, giờ khả dụng, Focus Factor, effort theo WBS | Person-hours; kỹ năng 1–5 |  |  |
| 2. Hạ tầng và thiết bị | CPU, RAM, GPU/VRAM, máy cá nhân, Cloud/hosting/DB | Cấu hình; giờ GPU; tháng thuê; GB |  |  |
| 3. Phần mềm, API và dữ liệu | Công cụ, tài khoản, thư viện, API, tokens/calls, nguồn và dung lượng dữ liệu | Tài khoản; tokens/calls; GB |  |  |
| 4. Ngân sách và dự phòng | Chi phí trực tiếp, nhân công quy đổi, contingency reserve | VND (hoặc USD quy đổi) |  |  |

Chi tiết hạ tầng, phần mềm, dữ liệu và dự toán ghi tại `05_du_toan_chi_phi_va_ha_tang.md`; PERT theo từng gói WBS ghi tại `02_bang_uoc_luong_pert_wbs.md`.

## 2. Quỹ giờ khả dụng (Available Hours)

```text
Available Hours = Số tuần thực hiện × Số giờ rảnh thực tế/tuần × Focus Factor
```

Giờ rảnh/tuần cần trừ lịch học, lịch thi và lịch bận cá nhân. Focus Factor theo hướng dẫn Task03 trong khoảng `0.70–0.80`; nhóm ghi giá trị và căn cứ đã thống nhất, không mặc định năng suất 100%.

| Thành viên | Vai trò | Số tuần | Giờ rảnh thực tế/tuần | Focus Factor | Available Hours | Lịch học/thi đã tính? | Người xác nhận / ngày |
|---|---|---:|---:|---:|---:|---|---|
| Nguyễn Thị Thu Hoài | PM |  |  |  |  |  |  |
| Nguyễn Hải Nam | BA |  |  |  |  |  |  |
| Dương Việt Anh | Tech Lead |  |  |  |  |  |  |
| Nguyễn Cẩm Vân | QA/Risk |  |  |  |  |  |  |
| Nguyễn Lê Anh Vũ | Dev/Docs |  |  |  |  |  |  |
| **Tổng** |  |  |  |  |  |  |  |

## 3. Skill Matrix

Từng thành viên tự chấm và ghi căn cứ. Thang điểm: `1` = mới làm quen; `2` = cần hướng dẫn; `3` = làm việc độc lập ở mức cơ bản; `4` = thành thạo; `5` = có thể hướng dẫn người khác. Không suy điểm từ chức danh.

| Thành viên | PM/điều phối | BA/nghiên cứu | Kiến trúc/backend | Frontend | AI/prompt | QA/rủi ro | Tài liệu/demo | Căn cứ tự đánh giá và ngày xác nhận |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài |  |  |  |  |  |  |  |  |
| Nguyễn Hải Nam |  |  |  |  |  |  |  |  |
| Dương Việt Anh |  |  |  |  |  |  |  |  |
| Nguyễn Cẩm Vân |  |  |  |  |  |  |  |  |
| Nguyễn Lê Anh Vũ |  |  |  |  |  |  |  |  |

## 4. Skill Gap và Single Point of Failure

Điền sau khi có Skill Matrix và PERT. Skill Gap là chênh lệch giữa mức cần thiết của gói WBS với năng lực hiện tại; SPOF là gói trọng yếu chỉ có một người đủ khả năng thực hiện.

| Kỹ năng / WBS | Mức cần thiết (1–5) | Mức hiện có (1–5) | Skill Gap | SPOF? / lý do | Pair Work, đào tạo hoặc người backup | Người phụ trách / hạn |
|---|---:|---:|---:|---|---|---|
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

## 5. Công việc ẩn cần kiểm tra khi ước lượng

Xác nhận các hoạt động đã được tính vào E của gói liên quan trong PERT; tránh bỏ sót hoặc cộng giờ hai lần.

| Công việc ẩn | WBS dự kiến đối chiếu | Đã đưa vào PERT? | Cơ sở / ghi chú |
|---|---|---|---|
| Họp nhóm định kỳ và cập nhật tiến độ | `1.1.3` |  |  |
| Thu thập, làm sạch dữ liệu/tài liệu | `1.2.1`–`1.2.2` |  |  |
| Tích hợp hệ thống | `1.4.2`, `1.4.6` |  |  |
| Kiểm thử, sửa lỗi và hồi quy | `1.5.1`–`1.5.4` |  |  |
| Báo cáo, slide và rehearsal | `1.6.3`–`1.6.4` |  |  |

## 6. Xác nhận của nhóm

- [ ] Mỗi thành viên đã cung cấp giờ khả dụng thực tế sau khi trừ lịch học/thi.
- [ ] Mỗi thành viên đã tự chấm Skill Matrix và ghi căn cứ.
- [ ] Tech Lead đã xác nhận cấu hình thiết bị và nhu cầu Cloud/GPU.
- [ ] Nhóm đã xác nhận công cụ/API, nguồn dữ liệu và ràng buộc sử dụng.
- [ ] PM đã đối chiếu Capacity với Demand từ PERT và ghi lại ngày chốt.

**Ngày rà soát:** [Điền ngày]
**Người tổng hợp (PM):** [Điền họ tên]
**Trạng thái:** Khung chờ thành viên điền và xác nhận.
