# BÁO CÁO DỰ THẢO – ÁNH XẠ WBS DỰ ÁN NCKH VÀO GITHUB PROJECTS

> **Học phần:** Quản lý dự án công nghệ thông tin (QLDACNTT)
> **Nhóm:** `nhom08-66httt1` | **Giảng viên hướng dẫn:** Đỗ Oanh Cường
> **Đề tài:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn
> **Nhóm trưởng:** Nguyễn Thị Thu Hoài
> **Repository:** [ThuHoai10/nhom08-66httt1](https://github.com/ThuHoai10/nhom08-66httt1) | **Nhánh:** `nhom08-66httt1`
> **GitHub Project:** Chưa tạo/chưa xác nhận
> **Trạng thái báo cáo:** Báo cáo Task02 ghi nhận baseline 26 gói WBS và quá trình tạo/lập kế hoạch Issue trước bước đánh dấu Done. Tổng số Issue khi tạo là 28; bảng WBS bên dưới không phải danh sách kiểm kê toàn bộ 28 Issue. Link Project, trường assignee/status/estimate/ngày chưa được xác minh đầy đủ trong báo cáo này.

---

## 1. Thông tin dự án và baseline Task01

### 1.1. Mục tiêu ánh xạ

Tổ chức **26 gói công việc WBS cấp cuối** của Task01 thành các đầu việc để theo dõi trong GitHub Projects, gắn giai đoạn, người chịu trách nhiệm theo RACI, sản phẩm bàn giao và tiêu chí hoàn thành. Nhóm đã tạo **28 Issue** ở bước thực hành Task02; trong đó 26 là số mã WBS cấp cuối theo baseline, còn 2 Issue chưa được phân loại trong bảng ánh xạ này. Báo cáo Task02 giữ mốc trước bước cập nhật Done; trạng thái hiện tại của Issue không ghi ngược vào mốc này.

### 1.2. Tài liệu baseline nguồn

- [01 – Tổng quan và mục tiêu](../01-pham-vi-du-an/01_tong_quan_va_muc_tieu.md): mục tiêu `OBJ-01`–`OBJ-04`, đối tượng giáo viên và ba luồng AI.
- [02 – Tuyên bố phạm vi](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md): deliverables `D1`–`D7`, In-Scope/Out-of-Scope và tiêu chí nghiệm thu.
- [03 – WBS](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md): 26 gói cấp cuối, chia 5 hạng mục `1.1`–`1.5`, có mô tả và điều kiện hoàn thành cụ thể.
- [04 – RACI và kiểm soát phạm vi](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md): người `R/A/C/I` cho từng gói.
- [05 – Kiểm soát thay đổi](../01-pham-vi-du-an/05_kiem_soat_thay_doi_pham_vi.md): thay đổi phạm vi chỉ kích hoạt sau CR theo quy trình nhóm.

**Quy tắc:** chỉ tạo mục công việc trong Project cho các gói WBS cấp cuối hiện có; Draft item là đủ nếu checklist không yêu cầu Issue chính thức; không tự tạo mã WBS hoặc cam kết chức năng nằm ngoài Task01. Các phương án công nghệ còn đề xuất phải được giữ trạng thái dự kiến. Task01 không định nghĩa MoSCoW nên không tự gán Must/Should/Could.

## 2. Danh sách gói WBS dự kiến ánh xạ thành mục công việc trong Project

Tiêu đề mục công việc đề xuất theo cú pháp `[WBS x.x.x] <Tên gói công việc>`. `R/A` lấy từ RACI Task01; người được gán cần dùng tài khoản GitHub thật sau khi xác nhận quyền truy cập. Mã/link Project item, trạng thái, estimate và ngày hiện chưa có dữ liệu thực tế.

| WBS | Tiêu đề mục công việc đề xuất | Giai đoạn | R | A | Deliverable | Đầu ra/tiêu chí hoàn thành | ID/status Project cần đối chiếu |
|---|---|---|---|---|---|---|---|
| `1.1.1` | `[WBS 1.1.1] Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git` | 1.1 Khởi tạo và quản lý phạm vi | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài | D1 | Thông tin repository, danh sách nhóm và quy ước Git được ghi/kiểm tra; không đưa bí mật vào kho. | Chưa ghi ID/status Project trong báo cáo |
| `1.1.2` | `[WBS 1.1.2] Chốt bối cảnh, mục tiêu SMART và các bên liên quan` | 1.1 Khởi tạo và quản lý phạm vi | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | D1 | Tài liệu tổng quan có bối cảnh, mục tiêu, đối tượng và stakeholder; giả định chưa được xác minh được ghi rõ. | Chưa ghi ID/status Project trong báo cáo |
| `1.1.3` | `[WBS 1.1.3] Lập tuyên bố phạm vi ba luồng AI và tiêu chí nghiệm thu` | 1.1 Khởi tạo và quản lý phạm vi | Nguyễn Hải Nam | Nguyễn Thị Thu Hoài | D1 | Tuyên bố phạm vi liên kết được mỗi đầu ra với tiêu chí kiểm tra; nội dung ngoài phạm vi không bị ngầm cam kết. | Chưa ghi ID/status Project trong báo cáo |
| `1.1.4` | `[WBS 1.1.4] Phân rã WBS ba cấp và lập từ điển cho 26 gói công việc` | 1.1 Khởi tạo và quản lý phạm vi | Dương Việt Anh | Dương Việt Anh | D1 | Có 26 gói WBS cấp cuối, mỗi gói có đầu ra kiểm tra được; mã khớp RACI và Task02/Task03. | Chưa ghi ID/status Project trong báo cáo |
| `1.1.5` | `[WBS 1.1.5] Lập RACI cho 26 gói và quy tắc kiểm soát phạm vi` | 1.1 Khởi tạo và quản lý phạm vi | Nguyễn Cẩm Vân | Nguyễn Thị Thu Hoài | D1 | Ma trận có đủ 26 mã WBS, mỗi dòng có ít nhất một R và đúng một A; phân công được nhóm rà soát. | Chưa ghi ID/status Project trong báo cáo |
| `1.1.6` | `[WBS 1.1.6] Thiết lập quy trình Change Request và sổ theo dõi thay đổi` | 1.1 Khởi tạo và quản lý phạm vi | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài | D1 | Có quy trình, biểu mẫu và sổ theo dõi; thay đổi phạm vi chỉ được triển khai sau khi duyệt đúng thẩm quyền. | Chưa ghi ID/status Project trong báo cáo |
| `1.1.7` | `[WBS 1.1.7] Lập kế hoạch mốc, phân công, rủi ro và backlog dự án` | 1.1 Khởi tạo và quản lý phạm vi | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | D3 | Kế hoạch khớp WBS; ngày/ước lượng chưa xác nhận để trống; rủi ro có mô tả, người theo dõi và cách ứng phó. | Chưa ghi ID/status Project trong báo cáo |
| `1.2.1` | `[WBS 1.2.1] Tổng hợp tài liệu nghiên cứu và giải pháp AI hỗ trợ giáo viên` | 1.2 Nghiên cứu và đặc tả yêu cầu | Nguyễn Hải Nam | Nguyễn Hải Nam | D2 | Có tối thiểu 5 nguồn có thể kiểm tra, mỗi nguồn nêu nội dung liên quan và giới hạn áp dụng. | Chưa ghi ID/status Project trong báo cáo |
| `1.2.2` | `[WBS 1.2.2] Khảo sát nhu cầu và khó khăn của giáo viên phổ thông` | 1.2 Nghiên cứu và đặc tả yêu cầu | Nguyễn Hải Nam | Nguyễn Hải Nam | D2 | Có công cụ và kết quả khảo sát tối thiểu 3 giáo viên; nếu không khả thi, ghi rõ giới hạn và phương án được GVHD chấp thuận. | Chưa ghi ID/status Project trong báo cáo |
| `1.2.3` | `[WBS 1.2.3] Đặc tả yêu cầu chức năng và phi chức năng có truy vết` | 1.2 Nghiên cứu và đặc tả yêu cầu | Nguyễn Hải Nam | Nguyễn Hải Nam | D2 | Mỗi yêu cầu có mã và nguồn/truy vết; bao phủ ba luồng, khả năng chỉnh sửa, bảo mật và giới hạn AI. | Chưa ghi ID/status Project trong báo cáo |
| `1.2.4` | `[WBS 1.2.4] Chốt yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên` | 1.2 Nghiên cứu và đặc tả yêu cầu | Nguyễn Hải Nam | Nguyễn Hải Nam | D2 | Bảng đầu vào/đầu ra cho ba luồng nhất quán với phạm vi; không yêu cầu dữ liệu cá nhân học sinh. | Chưa ghi ID/status Project trong báo cáo |
| `1.3.1` | `[WBS 1.3.1] Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động` | 1.3 Phân tích và thiết kế giải pháp | Nguyễn Hải Nam | Dương Việt Anh | D4 | Mỗi luồng có bước nhập ngữ cảnh, tạo gợi ý, xem và chỉnh sửa; có nhánh lỗi/thiếu dữ liệu chính. | Chưa ghi ID/status Project trong báo cáo |
| `1.3.2` | `[WBS 1.3.2] Thiết kế wireframe responsive cho màn hình nhập và kết quả AI` | 1.3 Phân tích và thiết kế giải pháp | Nguyễn Lê Anh Vũ | Dương Việt Anh | D4 | Wireframe bao phủ luồng chính trên kích thước màn hình mục tiêu; nhãn AI tham khảo và thao tác người dùng rõ ràng. | Chưa ghi ID/status Project trong báo cáo |
| `1.3.3` | `[WBS 1.3.3] Lập sơ đồ chức năng và mô hình dữ liệu/luồng xử lý` | 1.3 Phân tích và thiết kế giải pháp | Dương Việt Anh | Dương Việt Anh | D4 | Sơ đồ thống nhất với yêu cầu; xác định dữ liệu nào được lưu, dữ liệu nào không lưu và điểm kiểm soát lỗi. | Chưa ghi ID/status Project trong báo cáo |
| `1.3.4` | `[WBS 1.3.4] Đề xuất và xác nhận kiến trúc Web, tích hợp AI và công nghệ` | 1.3 Phân tích và thiết kế giải pháp | Dương Việt Anh | Dương Việt Anh | D4 | Tài liệu kiến trúc có sơ đồ thành phần, giao tiếp và lý do chọn; công nghệ chưa được nhóm chốt vẫn ghi là đề xuất. | Chưa ghi ID/status Project trong báo cáo |
| `1.4.1` | `[WBS 1.4.1] Dựng khung ứng dụng theo stack đã được nhóm xác nhận` | 1.4 Xây dựng prototype Web tích hợp AI | Dương Việt Anh | Dương Việt Anh | D5 | Ứng dụng khởi chạy theo hướng dẫn; khóa API/mật khẩu không nằm trong mã nguồn hoặc commit. | Chưa ghi ID/status Project trong báo cáo |
| `1.4.2` | `[WBS 1.4.2] Xây dựng giao diện nhập ngữ cảnh và hiển thị bản nháp` | 1.4 Xây dựng prototype Web tích hợp AI | Nguyễn Lê Anh Vũ | Dương Việt Anh | D5 | Người dùng nhập được ngữ cảnh hợp lệ, nhận được trạng thái rõ ràng và xem được kết quả; giao diện khớp wireframe đã duyệt. | Chưa ghi ID/status Project trong báo cáo |
| `1.4.3` | `[WBS 1.4.3] Tạo bản nháp kế hoạch bài dạy từ ngữ cảnh giáo viên` | 1.4 Xây dựng prototype Web tích hợp AI | Nguyễn Lê Anh Vũ | Dương Việt Anh | D5 | Tạo được bản nháp từ ngữ cảnh mẫu; đầu ra hiển thị cảnh báo tham khảo và cho phép giáo viên rà soát. | Chưa ghi ID/status Project trong báo cáo |
| `1.4.4` | `[WBS 1.4.4] Tạo dàn ý hoặc nội dung bản nháp bài giảng` | 1.4 Xây dựng prototype Web tích hợp AI | Dương Việt Anh | Dương Việt Anh | D5 | Tạo được dàn ý/nội dung từ ngữ cảnh mẫu; giáo viên xem và chỉnh sửa được; không tuyên bố nội dung đã được thẩm định. | Chưa ghi ID/status Project trong báo cáo |
| `1.4.5` | `[WBS 1.4.5] Tạo gợi ý hoạt động chuyên môn theo chủ đề và mục tiêu` | 1.4 Xây dựng prototype Web tích hợp AI | Dương Việt Anh | Dương Việt Anh | D5 | Tạo được danh sách gợi ý từ ngữ cảnh mẫu; giáo viên có thể xem, chỉnh sửa hoặc bỏ gợi ý. | Chưa ghi ID/status Project trong báo cáo |
| `1.4.6` | `[WBS 1.4.6] Tích hợp thao tác xem, chỉnh sửa, lưu hoặc loại bỏ bản nháp` | 1.4 Xây dựng prototype Web tích hợp AI | Nguyễn Lê Anh Vũ | Dương Việt Anh | D5 | Cả ba luồng cho phép xem và chỉnh sửa; thao tác lưu/bỏ hoạt động theo phạm vi đã duyệt và không làm mất dữ liệu ngoài dự kiến. | Chưa ghi ID/status Project trong báo cáo |
| `1.4.7` | `[WBS 1.4.7] Tích hợp dịch vụ AI an toàn và xử lý lỗi/giới hạn API` | 1.4 Xây dựng prototype Web tích hợp AI | Dương Việt Anh | Dương Việt Anh | D5 | Lỗi dịch vụ không làm sập giao diện; thông báo an toàn; khóa API được bảo vệ; dữ liệu gửi đi phù hợp quy tắc đã duyệt. | Chưa ghi ID/status Project trong báo cáo |
| `1.5.1` | `[WBS 1.5.1] Lập bộ kiểm thử cho ba luồng và các ca lỗi chính` | 1.5 Kiểm thử, đánh giá và bàn giao | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | D6 | Có tối thiểu 10 tình huống bao phủ ba luồng, chỉnh sửa kết quả và ít nhất một số ca lỗi/biên. | Chưa ghi ID/status Project trong báo cáo |
| `1.5.2` | `[WBS 1.5.2] Thực thi kiểm thử chức năng và lưu kết quả có minh chứng` | 1.5 Kiểm thử, đánh giá và bàn giao | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | D6 | Mỗi tình huống có kết quả thực tế và kết luận; lỗi nghiêm trọng được xử lý hoặc ghi rõ lý do tồn tại. | Chưa ghi ID/status Project trong báo cáo |
| `1.5.3` | `[WBS 1.5.3] Đánh giá chất lượng, giới hạn AI và tổng hợp cải tiến` | 1.5 Kiểm thử, đánh giá và bàn giao | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | D6 | Có tiêu chí đánh giá và kết quả; không trình bày ý kiến nhóm như khảo sát người dùng; có danh sách giới hạn/cải tiến. | Chưa ghi ID/status Project trong báo cáo |
| `1.5.4` | `[WBS 1.5.4] Hoàn thiện báo cáo, hướng dẫn, demo và bàn giao` | 1.5 Kiểm thử, đánh giá và bàn giao | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài | D7 | Tài liệu khớp phiên bản prototype; hướng dẫn có thể làm theo; demo trình bày đúng chức năng có thật; có danh sách bàn giao. | Chưa ghi ID/status Project trong báo cáo |

**Tổng baseline Task01:** 26 gói công việc WBS cấp cuối: `1.1` (7), `1.2` (4), `1.3` (4), `1.4` (7), `1.5` (4). Đây là số gói công việc cần ánh xạ, không phải xác nhận tổng số Issue đã tạo trong repository.

**Phân biệt phạm vi và số Issue:** Bảng trên liệt kê đủ 26 mã WBS theo Task01, còn tổng số Issue được tạo ở Task02 là 28. Hai Issue chênh lệch chưa được gán mã WBS trong báo cáo này; cần rà lại tiêu đề và mục đích của chúng để hoàn thiện mapping. Báo cáo chỉ phản ánh giai đoạn Task02 trước khi nhóm đánh dấu Done.

## 3. Checklist 02 – Cấu hình GitHub Projects đề xuất

### 3.1. Repository, Project và quyền truy cập

- Repository làm việc: `ThuHoai10/nhom08-66httt1`; nhánh nhóm `nhom08-66httt1`.
- Project URL/number: **chưa tạo hoặc chưa cung cấp**; nhóm trưởng điền sau buổi thực hành.
- Liên kết Project với repository nhóm nếu giao diện yêu cầu; xác nhận quyền truy cập Project của các thành viên.
- Mỗi mã WBS chỉ có một mục trong Project; ưu tiên Draft item theo checklist. Chỉ tạo Issue thật nếu giảng viên yêu cầu hoặc nhóm cần liên kết repository/PR.
- Không đưa trạng thái, người được gán hoặc đường dẫn Project vào báo cáo như dữ liệu thật trước khi kiểm tra trực tiếp.

### 3.2. Fields, Status và Views đề xuất

Các trường cần đối chiếu với yêu cầu Task02/GitHub Projects trong buổi thực hành:

| Field | Kiểu đề xuất | Cách điền | Trạng thái hiện tại |
|---|---|---|---|
| `WBS ID` | Text | Mã cấp cuối `1.x.x`; không trùng | Chưa tạo/chưa xác nhận |
| `Phase` | Single select | Năm giai đoạn `1.1`–`1.5` theo WBS | Chưa tạo/chưa xác nhận |
| `Assignees` | GitHub user | Gán theo `R` sau khi xác minh username và quyền truy cập | Chưa gán |
| `Status` | Status | Workflow dự kiến: `Backlog` → `Ready` → `In progress` → `In review` → `Done`; nhóm xác nhận theo cấu hình thực tế | Chưa cấu hình |
| `Estimate` | Number | Person-hours; lấy từ PERT Task03 sau khi nhóm rà soát | Chờ Task03 và trường Project |
| `Start Date` / `Target Date` | Date | Lấy từ lịch/milestone được nhóm xác nhận | Chưa xác định |
| `Deliverable` | Text hoặc label | Mã `D1`–`D7` theo Task01 | Đề xuất |
| `Priority` | Select (nếu yêu cầu) | Nhóm xác nhận quy ước; không suy diễn MoSCoW | Chưa xác nhận |

**Views đề xuất:** Board theo `Status`; Table theo `WBS ID`; Board hoặc Table theo `Assignees`; Milestone view theo `Phase`/ngày khi dates đã thống nhất. Đây là thiết kế đề xuất, không khẳng định đã cấu hình.

### 3.3. Nội dung Description cho từng mục công việc

```markdown
## Mục tiêu
[Mục tiêu của gói WBS theo Task01]

## Đầu việc
- [ ] [Các bước thực hiện cụ thể]

## Đầu ra / tiêu chí hoàn thành
[Chép đầu ra và tiêu chí tương ứng ở bảng ánh xạ]

## Trách nhiệm
R: [người R theo RACI]
A: [người A theo RACI]

## Phụ thuộc / điều kiện
[WBS phụ thuộc, CR hoặc điều kiện scope nếu có]

## Estimate và lịch
Estimate: [giờ sau khi rà PERT]
Start Date: [ngày nhóm xác nhận]
Target Date: [ngày nhóm xác nhận]

## Minh chứng
[Link commit/tài liệu/ảnh khi có]
```

## 4. Checklist 03 – Phân công thao tác và ghi nhận trạng thái thực tế

Phân công dưới đây xác định người rà soát nội dung mục công việc theo vai trò RACI; đây là đề xuất, chưa xác nhận ai đã thao tác trên Project. PM điều phối tạo Project/fields/views và tổng hợp, QA kiểm tra đối chiếu sau khi các thành viên cập nhật.

| Thành viên | Vai trò | Phần việc đề xuất cho Task02 | Xác nhận tham gia / GitHub username | Minh chứng / ghi chú |
|---|---|---|---|---|
| Nguyễn Thị Thu Hoài | PM | Tạo/điều phối Project, xác nhận milestone và field; kiểm tra mapping toàn bảng | Chờ xác nhận |  |
| Nguyễn Hải Nam | BA | Rà soát mục WBS nghiên cứu, khảo sát, yêu cầu và phạm vi; đối chiếu `1.2.x` | Đã xác nhận – `NguyenHNam241` (10/12/2026) | Đã đối chiếu 6 mục `1.1.3`, `1.2.1`–`1.2.4`, `1.3.1` với Issue [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6), [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9)–[#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13): tiêu đề khớp Issue, R/A khớp RACI, tiêu chí khớp từ điển WBS. Các Issue đã gán `NguyenHNam241` và có link tài liệu ở mục Minh chứng. Còn mở: kết quả khảo sát `1.2.2` (#10), xác nhận ưu tiên yêu cầu `1.2.3` (#11). Chưa ghi ID/status Project vì chưa đối chiếu trên Project. |
| Dương Việt Anh | Tech Lead | Rà soát mục WBS thiết kế kiến trúc, tích hợp và kỹ thuật; đối chiếu `1.3.x`, `1.4.x` | Chờ xác nhận |  |
| Nguyễn Cẩm Vân | QA/Risk | Rà soát tiêu chí hoàn thành, test/quality/risk; đối chiếu `1.5.x` | Chờ xác nhận |  |
| Nguyễn Lê Anh Vũ | Dev/Docs | Rà soát mục WBS giao diện, AI, tài liệu và demo; đối chiếu các gói `R` theo RACI | Chờ xác nhận |  |

### 4.1. Thống kê tiến độ thực tế (chỉ điền sau khi vào Project)

| Status thực tế | Số mục Project | WBS IDs | Thời điểm kiểm tra / minh chứng |
|---|---:|---|---|
| Backlog | Chưa thống kê | Chưa thống kê | Chờ Project |
| Ready | Chưa thống kê | Chưa thống kê | Chờ Project |
| In progress | Chưa thống kê | Chưa thống kê | Chờ Project |
| In review | Chưa thống kê | Chưa thống kê | Chờ Project |
| Done | Chưa thống kê | Chưa thống kê | Chờ Project |
| **Tổng Project items** | **Chưa đối chiếu** | **26 mã WBS trong baseline** | Cần kiểm tra trực tiếp trên Project |

Tại mốc Task02, nhóm ghi nhận đã tạo **28 Issue** trước khi cập nhật Done; danh sách 26 mã WBS ở trên là phạm vi theo baseline, còn 2 Issue chưa được phân loại trong bảng.

### 4.2. Minh chứng cần bổ sung sau thực hành

1. Link GitHub Project chính thức.
2. Table view đối chiếu các `WBS ID` trong baseline với tiêu đề mục công việc; 26 là số gói WBS, còn tổng Issue được báo cáo riêng sau khi kiểm kê.
3. Board view và các Status thực tế.
4. Một mục mẫu có Description, `WBS ID`, người được giao (nếu dùng), Phase và status.
5. Team view thể hiện phân bổ thành viên.
6. Milestones/Target Dates khi đã chốt lịch.
7. Bằng chứng Project được chia sẻ cho đúng thành viên/giảng viên theo yêu cầu.

## 5. Checklist rà soát trước khi nộp

- [ ] Đủ 26 mã WBS cấp cuối, không trùng, title khớp baseline Task01.
- [ ] Descriptions có đầu ra/tiêu chí hoàn thành theo scope `D1`–`D7`.
- [ ] Người được giao (nếu dùng) khớp người `R` theo RACI và dùng đúng username thật.
- [ ] Không tự tạo Priority/MoSCoW hoặc Scope ngoài baseline nếu nhóm chưa thống nhất.
- [ ] Project fields/status/views được xác minh trực tiếp, không chỉ là đề xuất trong tài liệu.
- [ ] Estimate, Start Date, Target Date được bổ sung sau khi có Task02/Task03 và lịch thật.
- [ ] Số liệu status và minh chứng có thời điểm chụp/đường dẫn.
- [ ] Không ghi mục nào là Done khi chưa có đầu ra và minh chứng.
- [ ] Thực hiện đúng nhánh và quy định commit/push của học phần.

## 6. Kết luận và liên kết

Báo cáo này dùng 26 gói WBS Task01 làm baseline để tổ chức các nhiệm vụ trong GitHub Project ở Task02. Nhóm đã tạo 28 Issue; 26 mã WBS được liệt kê trong bảng, còn 2 Issue chưa được phân loại tại đây. Mốc báo cáo là giai đoạn Task02 trước khi nhóm cập nhật Done; trạng thái Project chi tiết và mapping của hai Issue còn lại cần được xác minh để hoàn thiện báo cáo.

- **Repository nhóm:** https://github.com/ThuHoai10/nhom08-66httt1
- **Nhánh nhóm:** `nhom08-66httt1`
- **Project URL/number:** [Điền sau khi tạo/xác nhận]
- **Nguồn WBS:** [03_wbs_phan_ra_cong_viec.md](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md)
- **Nguồn RACI:** [04_raci_va_kiem_soat_pham_vi.md](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md)
