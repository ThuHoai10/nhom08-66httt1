# 03. Đánh giá và cân bằng nguồn lực

> **Người phụ trách:** Dương Việt Anh (Tech Lead). Đây là khung phân tích; chưa có lịch học/thi và số giờ tự xác nhận của từng thành viên nên không điền sẵn Utilization hoặc kết luận cân bằng.

## 1. Demand và Capacity

Dùng E từ `02_bang_uoc_luong_pert_wbs.md`; đối chiếu capacity từng người từ `01_co_cau_va_nang_luc_nguon_luc.md`.

```text
Available Hours = số tuần × giờ rảnh thực tế/tuần × Focus Factor
Utilization (%) = E được phân công / Available Hours × 100%
```

| Thành viên | Milestone/WBS được giao | Demand E (giờ) | Available (giờ) | Utilization (%) | Phân loại | Minh chứng lịch rảnh |
|---|---|---:|---:|---:|---|---|
| Nguyễn Thị Thu Hoài |  |  |  |  |  |  |
| Nguyễn Hải Nam |  |  |  |  |  |  |
| Dương Việt Anh |  |  |  |  |  |  |
| Nguyễn Cẩm Vân |  |  |  |  |  |  |
| Nguyễn Lê Anh Vũ |  |  |  |  |  |  |

Ngưỡng theo hướng dẫn: `<60%` dư tải; `60–85%` tối ưu; `86–100%` cận biên; `>100%` quá tải và phải leveling/smoothing.

## 2. So sánh trước và sau cân bằng tải

| Thành viên | Trước: E (giờ) | Trước: Utilization | Điều chỉnh cụ thể (WBS/Issue/người nhận) | Sau: E (giờ) | Sau: Utilization |
|---|---:|---:|---|---:|---:|
| Nguyễn Thị Thu Hoài |  |  |  |  |  |
| Nguyễn Hải Nam |  |  |  |  |  |
| Dương Việt Anh |  |  |  |  |  |
| Nguyễn Cẩm Vân |  |  |  |  |  |
| Nguyễn Lê Anh Vũ |  |  |  |  |  |
| **Chênh lệch cao nhất–thấp nhất** |  |  | Mục tiêu khuyến nghị sau cân bằng ≤20 điểm phần trăm |  |  |

### Nhật ký điều chỉnh tải

| WBS/Issue | Vấn đề tải | Giải pháp (Leveling/Smoothing/Pair Work) | Người chuyển/nhận | Ảnh hưởng Target Date | RACI/CR cần cập nhật? |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Nếu thay đổi người trực tiếp thực hiện so với RACI Task01, đề xuất CR và cập nhật RACI sau phê duyệt; không tự xem phương án trong bảng là quyết định đã duyệt.

## 3. Skill Gap và Single Point of Failure

Dựa trên Skill Matrix do từng thành viên tự chấm tại tệp `01`; không suy điểm kỹ năng từ chức danh.

| Kỹ năng / WBS | Mức cần thiết (1–5) | Mức hiện tại theo tự đánh giá | Gap | SPOF? Vì sao? | Pair/đào tạo/backup cụ thể | Người phụ trách và hạn |
|---|---:|---:|---:|---|---|---|
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

## 4. Tính khả thi nguồn lực phi nhân lực

| Nhóm | Nhu cầu từ PERT | Nguồn cung hiện có | Khoảng thiếu/rủi ro | Phương án dự phòng | Người xác nhận |
|---|---|---|---|---|---|
| Dữ liệu nghiên cứu/demo |  |  |  |  |  |
| Laptop/phần cứng/Cloud |  |  |  |  |  |
| Phần mềm/API/tokens |  |  |  |  |  |
| Ngân sách |  |  |  |  |  |

## 5. Milestone và đồng bộ kế hoạch

| WBS cấp 2 | E tổng hợp | Start Date sau xác nhận | Target Date sau leveling | Điều kiện/phụ thuộc | Issue/Milestone ID |
|---|---:|---|---|---|---|
| 1.1 Khởi tạo và quản lý |  |  |  |  |  |
| 1.2 Nghiên cứu và yêu cầu |  |  |  |  |  |
| 1.3 Phân tích và thiết kế |  |  |  |  |  |
| 1.4 Xây dựng Web tích hợp AI |  |  |  |  |  |
| 1.5 Kiểm thử và đánh giá |  |  |  |  |  |
| 1.6 Hoàn thiện và bàn giao |  |  |  |  |  |

> Chỉ nhập ngày lịch và Estimate lên GitHub Projects sau khi có Issue/Milestone Task02, lịch thực tế và xác nhận nhóm trưởng. Ghi lại minh chứng cập nhật để QA đánh dấu C13.
