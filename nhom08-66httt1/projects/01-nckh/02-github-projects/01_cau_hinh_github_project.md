# 01. Cấu Hình GitHub Project

**Nhóm thực hiện:** `nhom08-66httt1`  
**Học phần:** 66HTTT1 – Quản lý dự án công nghệ thông tin  
**Tên đề tài NCKH:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn  
**Giảng viên hướng dẫn:** Đỗ Oanh Cường  
**Người phụ trách thiết lập và điều phối:** Nguyễn Thị Thu Hoài (`ThuHoai10` – Nhóm trưởng/PM)  
**Thành viên cộng tác:**

| Thành viên | Mã sinh viên | Tài khoản GitHub / Assignee | Vai trò |
|---|---:|---|---|
| Nguyễn Thị Thu Hoài | `2351170594` | `ThuHoai10` | Nhóm trưởng / PM |
| Nguyễn Hải Nam | `2151170574` | `NguyenHNam241` | BA |
| Dương Việt Anh | `2451160742` | `VietAnh2301` | Tech Lead |
| Nguyễn Cẩm Vân | `2451160850` | `CamVan3` | QA / Risk |
| Nguyễn Lê Anh Vũ | `2451160853` | `Zenom3224` | Dev / Docs |

## 1. Project và đường dẫn truy cập

### Thông tin truy cập công khai

| Hạng mục quản trị | Đường dẫn truy cập | Trạng thái / nội dung |
|---|---|---|
| **GitHub Project (Projects v2)** | [Mở Project #4](https://github.com/users/ThuHoai10/projects/4) | Public; tên hiện tại `TASK02 - Quản lý dự án NCKH nền tảng Web tích hợp AI` |
| **Kho lưu trữ của nhóm** | [ThuHoai10/nhom08-66httt1](https://github.com/ThuHoai10/nhom08-66httt1) | Nhánh làm việc `nhom08-66httt1` |
| **Danh sách GitHub Issues** | [Mở danh sách Issues](https://github.com/ThuHoai10/nhom08-66httt1/issues?q=is%3Aissue) | 28 Issue đã được tạo; 26 Issue khớp WBS hiện hành và 2 Issue có mã WBS cũ |
| **Danh sách Milestones** | [Mở Milestones](https://github.com/ThuHoai10/nhom08-66httt1/milestones) | Gom công việc theo 5 hạng mục WBS cấp 2 |
| **Minh chứng ảnh** | Thư mục [`images/`](images/) | Ảnh Table, Board, Roadmap và chi tiết Issue; từng ảnh dưới 2 MB |

| Hạng mục | Thông tin ghi nhận | Minh chứng/trạng thái |
|---|---|---|
| Chủ sở hữu Project | Tài khoản `ThuHoai10` | Theo URL nhóm trưởng cung cấp |
| Project number | `4` | Theo URL nhóm trưởng cung cấp |
| Tên Project hiện tại | `TASK02 - Quản lý dự án NCKH nền tảng Web tích hợp AI` | Cần đổi theo cú pháp đề bài: `[QLDACNTT] nhom08-66httt1 - Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn` |
| Repository được liên kết | `ThuHoai10/nhom08-66httt1` | Thấy ở Issue detail và các item trên Project |
| Visibility | Public | Thấy trên Issue detail |
| Thành viên/quyền truy cập | Project đặt Public | Nhóm trưởng cần kiểm tra đủ 5 thành viên có quyền Write trong Manage access |

## 2. Các view và board

Ảnh Board và Table/Roadmap xác nhận Project có ba view:

| View | Cách hiển thị | Minh chứng |
|---|---|---|
| View 1 | Board theo Status | `images/board_view.png` |
| View 2 | Table, hiện thấy Title, Assignees, Status, Started date, Target date, Milestone và Sub-issues | `images/table_view.png` |
| View 3 | Roadmap theo ngày | `images/roadmap_view.png` |

Ảnh Board hiện ghi nhận các trạng thái `Backlog`, `Ready`, `In Progress`, `In review` và `Done`. Phiếu yêu cầu workflow tối thiểu `Todo` → `In Progress` → `In Review` → `Done`; cần đổi `Ready` thành `Todo`, chuẩn hóa tên `In review` thành `In Review`, rồi kiểm tra mọi Issue đang ở đúng cột. Có thể giữ thêm `Backlog` nếu nhóm dùng để chứa việc chưa sẵn sàng.

## 3. Milestones theo WBS cấp 2

Nhóm dự kiến dùng 5 **Milestone** để gom Issue theo WBS cấp 2. Theo phiếu Task02, Milestone không thay thế Custom Field `Phase`; Project cần có cả hai.

Tạo Custom Field `Phase` dạng single-select với 5 giá trị trùng tên 5 hạng mục WBS cấp 2 trong bảng dưới. Mỗi Issue được gán một Milestone và một Phase tương ứng.

| Milestone theo WBS cấp 2 | Issue/WBS thuộc milestone | Kết quả cần đạt | Due date |
|---|---|---|---|
| `1.1 Khởi tạo và quản lý phạm vi` | WBS `1.1.1`–`1.1.7`; Issues `#1`, `#2`, `#3`, `#5`–`#8` | Baseline phạm vi, WBS/RACI và kế hoạch được xác định | PM điền due date đang cấu hình trên GitHub |
| `1.2 Nghiên cứu và đặc tả yêu cầu` | WBS `1.2.1`–`1.2.4`; Issues `#9`–`#12` | Nghiên cứu và yêu cầu dự án được tổng hợp | PM điền due date đang cấu hình trên GitHub |
| `1.3 Phân tích và thiết kế giải pháp` | WBS `1.3.1`–`1.3.4`; Issues `#13`–`#16` | Luồng, wireframe, mô hình và kiến trúc được mô tả | PM điền due date đang cấu hình trên GitHub |
| `1.4 Xây dựng prototype Web tích hợp AI` | WBS `1.4.1`–`1.4.7`; Issues `#17`–`#23` | Prototype theo phạm vi được xây dựng | PM điền due date đang cấu hình trên GitHub |
| `1.5 Kiểm thử, đánh giá và bàn giao` | WBS `1.5.1`–`1.5.4`; Issues `#24`, `#26`–`#28` | Kiểm thử, đánh giá và hồ sơ bàn giao hoàn tất | PM điền due date đang cấu hình trên GitHub |

Task02 yêu cầu mỗi Milestone WBS cấp 2 có Due date và thêm Custom Field `Phase`. Hiện nhóm dùng tên Milestone tương ứng Phase nhưng hướng dẫn yêu cầu cấu hình cả hai; cần tạo/cập nhật `Phase` trên Project. Issues `#4` và `#25` mang mã WBS cũ, không thuộc 26 dòng ma trận; xem [bảng ánh xạ](02_bang_anh_xa_wbs_issues.md).

## 4. Trường Status và dữ liệu trên Project

| Thành phần | Cách nhóm sử dụng trong Project |
|---|---|---|
| Board view | Chuẩn hóa workflow tối thiểu `Todo` → `In Progress` → `In Review` → `Done` |
| Table view | Bắt buộc hiện Title, Assignees, Status, Milestone, Labels, Priority, Estimate, Start Date, Target Date; nhóm theo Milestone hoặc Phase |
| `Assignees` | Gắn người thực hiện/chịu trách nhiệm theo phân công WBS và RACI |
| `Milestone` và `Phase` | Tạo 5 Milestone theo WBS cấp 2, đồng thời tạo Custom Field `Phase` và gán giá trị cho từng Issue |
| `Start Date` | Ghi ngày dự kiến bắt đầu cho 100% Issue |
| `Target date` | Ghi ngày mục tiêu hoàn thành để theo dõi hạn công việc |
| `Estimate` | Custom Field kiểu Number, đơn vị person-hours; tham khảo cột E (giờ) trong PERT, người R xác nhận |
| `Priority` | Custom Field chọn một trong `High`, `Medium`, `Low`; đồng bộ với label `priority:high`, `priority:medium`, `priority:low` |
| `Labels` | Gắn nhãn loại công việc, mức ưu tiên và trạng thái/ngoài phạm vi theo bộ chuẩn bên dưới |
| `WBS ID` | Mã WBS đặt trong tiêu đề Issue theo dạng `[WBS-x.x.x]`, giúp truy vết về baseline Task01 |

**Quy tắc tiêu đề theo phiếu:** `[WBS-x.y.z] <Tên gói công việc>`. Tiêu đề Issue hiện trong ảnh dùng dạng `[WBS x.y.z]` (có dấu cách); cần thành viên R sửa tiêu đề các Issue hiện hành theo đúng mẫu.

## 5. Labels và Issue Template

Các nhãn bắt buộc theo phiếu Task02:

| Nhóm | Labels |
|---|---|
| Loại công việc | `type:research`, `type:docs`, `type:design`, `type:dev`, `type:test`, `type:change-request` |
| Độ ưu tiên | `priority:high`, `priority:medium`, `priority:low` |
| Kiểm soát | `blocked`, `out-of-scope` |

Lưu mẫu sau trong tài liệu cấu hình và dùng thống nhất khi tạo/cập nhật Issue:

```markdown
Title: [WBS-x.y.z] <Tên gói công việc>

## Mã WBS
WBS-x.y.z

## Mô tả công việc
<Mô tả đầu việc và phạm vi thực hiện>

## Sản phẩm đầu ra (Deliverable)
<Tệp/kết quả cần bàn giao>

## Phụ thuộc công việc
Depends on #<issue-id> hoặc Không có

## Tiêu chí nghiệm thu
- [ ] <Tiêu chí kiểm tra được 1>
- [ ] <Tiêu chí kiểm tra được 2>
```

**Trạng thái cấu hình:** tên Project, workflow, Phase, Labels, Priority và mẫu Issue cần được nhóm trưởng kiểm tra/cấu hình trực tiếp trên GitHub. Không đánh dấu là đã hoàn tất trước khi các giá trị xuất hiện trên Project/repository.

## 6. Minh chứng trực tiếp

![Table view](images/table_view.png)

![Board view](images/board_view.png)

![Roadmap view](images/roadmap_view.png)

![Issue đã review](images/issue_review_sample.png)

## Kết quả Checklist 2

Nhóm đã có Project công khai và ba view. Checklist cấu hình chỉ hoàn tất sau khi xác nhận đủ Labels, Issue Template, Phase, Priority, Estimate, Start/Target Date, Due date Milestones và workflow đúng quy định; nhóm mở Project trực tiếp khi demo.
