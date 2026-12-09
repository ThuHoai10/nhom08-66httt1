# 04. Checklist kiểm tra ước lượng nguồn lực

> Checklist tự rà soát Task03. `[x]` chỉ dùng khi có minh chứng hiện tại; các nội dung phụ thuộc xác nhận cá nhân, lịch Task02 hoặc thao tác GitHub để `[ ]` cho đến khi thực hiện.

| Mã | Tiêu chí | Trạng thái | Minh chứng / vị trí đối chiếu / việc còn thiếu |
|---|---|:---:|---|
| C01 | 100% gói WBS cấp 3 In-Scope có dòng ước lượng; khớp Issue 1–1. | [ ] | Đủ 26 mã WBS trong `02_bang_uoc_luong_pert_wbs.md`; chưa có thư mục/Issue Task02 để xác minh mapping. |
| C02 | Tính công việc ẩn: họp, dữ liệu, tích hợp, test, sửa lỗi, báo cáo, slide. | [x] | Bảng “Công việc ẩn” trong `02`; giờ nằm trong các gói liên quan, không cộng trùng. |
| C03 | Không ước lượng hạng mục Out-of-Scope Task01. | [x] | Đối chiếu `01-pham-vi-du-an/02_tuyen_bo_pham_vi.md`; không có package cho app mobile, LMS, training AI hoặc triển khai diện rộng. |
| C04 | Bao gồm đủ 4 nhóm RBS, đơn vị thống nhất. | [x] | `01_co_cau_va_nang_luc_nguon_luc.md` (4 nhóm); person-hours trong PERT; hạ tầng/API/dữ liệu/ngân sách tại `05`. |
| C05 | 26 gói có O≤M≤P, E và sigma đúng công thức. | [x] | Bảng PERT tại `02`; rà soát công thức và điều kiện cho từng dòng. |
| C06 | Gói bất định cao được cảnh báo. | [x] | Trong `02`, các dòng có sigma ≥1.5 giờ gắn “Rủi ro cao”; ưu tiên theo dõi. |
| C07 | Có Basis of Estimates. | [x] | Cột cơ sở ước lượng cho từng gói tại `02`; căn cứ dự thảo, cần thay bằng số liệu thực nghiệm khi có. |
| C08 | Focus Factor 0.70–0.80 và contingency tách riêng 10–20%. | [x] | `01`: factor 0.75; `02`: dự phòng 15% E, tách khỏi work packages. |
| C09 | Available Hours đã trừ lịch học/thi/lịch cá nhân thật. | [ ] | Capacity 45 giờ/người là giả định; cần từng thành viên điền lịch thực tế tại `01` rồi tính lại. |
| C10 | Sau leveling không ai >100%; chênh utilization hợp lý (khuyến nghị ≤20 điểm %). | [ ] | `03` có kịch bản sau cân bằng: 71.1%–82.2%, chênh 11.1 điểm %; cần thành viên phê duyệt phân bổ/CR RACI và xác nhận capacity thật. |
| C11 | Skill Matrix, Skill Gap, SPOF và phương án backup hoàn tất. | [ ] | `01` và `03` có điểm khởi tạo theo vai trò, chưa phải tự chấm; từng thành viên phải xác nhận điểm và căn cứ. |
| C12 | Khả thi dữ liệu, phần cứng/Cloud và chi phí đã xác nhận; có phương án thay thế. | [ ] | `03`, `05` có phương án local/mock, mức chi đề xuất; cấu hình, API, giá và trần chi cần nhóm xác nhận. |
| C13 | Estimate và Start/Target Date đã cập nhật lên GitHub Projects Task02. | [ ] | Chưa có Task02/GitHub Project export tại workspace; bảng nhập liệu chờ Issue IDs, ngày khởi động và quyền cập nhật. |
| C14 | Tất cả thành viên tự tham gia ước lượng và có commit `[task03]` từ tài khoản cá nhân. | [ ] | Chưa thu thập xác nhận tự ước lượng và chưa có commit TASK03; phân công dự kiến cần PM điều phối. |
| C15 | Đúng nhánh, đúng thư mục; không sửa file gốc, không đưa tệp rác. | [x] | Tệp nằm dưới `nhom08-66httt1/projects/01-nckh/03-uoc-luong-nguon-luc/`; nhánh cục bộ `nhom08-66httt1`; chưa commit/push. |

## Phân công rà soát đề xuất

| Người/role | Phần cần xác nhận |
|---|---|
| Nguyễn Thị Thu Hoài (PM) | Chốt lịch dự án, giờ khả dụng, dự phòng và cập nhật Project sau khi có Task02. |
| Nguyễn Hải Nam (BA) | Xác nhận basis cho nghiên cứu, khảo sát, nguồn dữ liệu và mapping Issue. |
| Dương Việt Anh (Tech Lead) | Xác nhận effort kiến trúc/backend/AI, cấu hình thiết bị, chọn API và khả năng demo. |
| Nguyễn Cẩm Vân (QA/Risk) | Xác nhận effort kiểm thử, skill matrix, rủi ro chất lượng và test coverage. |
| Nguyễn Lê Anh Vũ (Dev/Docs) | Xác nhận effort frontend/tài liệu, API integration và phương án backup. |

## Trạng thái nghiệm thu

Đây là bản dự thảo đầy đủ về cấu trúc và định lượng. Chưa thể đánh dấu hoàn tất Task03 cho đến khi C09–C14 được xử lý, Issue estimates/dates được cập nhật có minh chứng, và 100% thành viên tự ước lượng/commit `[task03]`.
