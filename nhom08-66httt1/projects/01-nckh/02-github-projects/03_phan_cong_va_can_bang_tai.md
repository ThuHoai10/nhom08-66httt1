# 03. Phân Công Và Cân Bằng Tải

**Nhóm:** `nhom08-66httt1`  
**Project:** [TASK02 – Quản lý dự án NCKH nền tảng Web tích hợp AI](https://github.com/users/ThuHoai10/projects/4)  
**Căn cứ:** RACI Task01, GitHub Issues và bảng PERT WBS Task03.

## A. Phân công và ước lượng tải

R là người thực hiện chịu trách nhiệm; A là người duyệt đầu ra. Estimate dưới đây là tổng E (person-hours) trong PERT, còn là số sơ bộ chờ R xác nhận. Mỗi thành viên cần tự cập nhật Issue được giao và commit phần việc bằng tài khoản cá nhân theo yêu cầu Task02.

| Thành viên | GitHub username | Vai trò | Số Issue WBS | Tổng Estimate E (giờ) | Tình trạng xác nhận |
|---|---|---|---:|---:|---|
| Nguyễn Thị Thu Hoài | `ThuHoai10` | PM | 2 | 33,0 | Chờ R xác nhận ước lượng |
| Nguyễn Hải Nam | `NguyenHNam241` | BA | 6 | 57,1 | Đã rà soát các Issue #6, #9–#13; cần xác nhận Estimate trên Project |
| Dương Việt Anh | `VietAnh2301` | Tech Lead | 7 | 87,6 | Chờ R xác nhận ước lượng |
| Nguyễn Cẩm Vân | `CamVan3` | QA/Risk | 4 | 40,5 | Chờ R xác nhận ước lượng |
| Nguyễn Lê Anh Vũ | `Zenom3224` | Dev/Docs | 7 | 102,1 | Đã rà soát và xác nhận Estimate 7 gói (#1, #7, #14, #18, #19, #22, #28); sẵn sàng điều phối bớt 1 gói giai đoạn 1.4 nếu nhóm cân bằng tải |
| **Tổng** |  |  | **26** | **320,3** | PERT v0.2; số liệu sơ bộ |

### Nhận xét cân bằng tải

Tải trung bình sơ bộ là khoảng **64,1 giờ/người**. Phần của Anh Vũ (102,1 giờ) và Việt Anh (87,6 giờ) cao hơn trung bình; phần của Hoài (33,0 giờ) và Vân (40,5 giờ) thấp hơn. Đây là cảnh báo để nhóm rà soát lại phân công, không tự ý thay RACI. Cần nhóm trưởng trao đổi với các R, điều chỉnh việc nếu phù hợp rồi cập nhật lại Estimate trên Project và PERT. Nguồn số liệu: [bảng PERT WBS](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md).

## B. Mô phỏng vòng đời tối thiểu 02 Issue

Phiếu Task02 yêu cầu mỗi Issue đi qua: nhận việc và bình luận xác nhận; cập nhật `In Progress`; commit tài liệu/mã nguồn có `Refs #<id>`; chuyển `In Review` và bình luận kèm đường dẫn/commit; A rà Acceptance Criteria và bình luận duyệt; chuyển `Done` và đóng Issue. Chỉ ghi SHA sau khi commit thật đã được đẩy lên nhánh nhóm.

| Issue | R (người thực hiện) | Commit SHA có `Refs #id` | Link bình luận xác nhận nhận việc | Link review/AC đã tick | Kết quả |
|---|---|---|---|---|---|
| [#8 – WBS 1.1.7](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) | Nguyễn Thị Thu Hoài (`ThuHoai10`); đồng Assignee: `NguyenHNam241` | Chờ commit thực tế có `Refs #8` | Chưa thấy trong ảnh; nếu chưa có, bình luận ngày thực hiện thật, không ghi lùi ngày | Chờ A rà checklist nghiệm thu và lưu bình luận review | Ảnh xác nhận Project Status `In Progress`, Issue Status `Todo`; mục rủi ro chưa tick. Hoài xác nhận đã nhập Labels/Priority và Estimate 24,7 giờ |
| Chọn Issue đang mở của một R khác | R của Issue được chọn | Chờ R đó tạo và cung cấp SHA có `Refs #id` | Chờ liên kết bình luận nhận việc | Chờ A rà và liên kết bình luận review | Chưa chọn Issue; không dùng Issue đã Done |
| [#14 – WBS 1.3.2](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | Nguyễn Lê Anh Vũ (`Zenom3224`) | Commit `[task02]` trên nhánh `nhom08-66httt1` (`Refs #14`) | [Bình luận xác nhận #14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | Chờ Tech Lead (`VietAnh2301`) duyệt AC sau khi hoàn tất wireframe | Đã nhận việc, chuyển `In Progress`, xác nhận Estimate 12,3 giờ và phụ thuộc `#11, #12, #13` |

Không ghi các Issue Done phát sinh sau mốc báo cáo Task02 thành kết quả lịch sử. Nếu nhóm hoàn thành mô phỏng theo phiếu hiện tại, ghi rõ ngày thực hiện và dùng đúng hai Issue được chọn; không suy diễn lịch sử từ trạng thái hiện nay.

### Acceptance Criteria cần có trong Issue #8

Ảnh Issue #8 trước đó cho thấy phần `Tiêu chí hoàn thành` là một câu mô tả, chưa có checklist nghiệm thu. Các ô tick ở mục `Đầu việc` là danh sách bước thực hiện, không thay cho Acceptance Criteria. Sau khi bổ sung checklist dưới đây vào Issue, chỉ tick từng tiêu chí khi có đầu ra kiểm tra được:

```markdown
## Tiêu chí nghiệm thu
- [ ] Kế hoạch bao phủ 26 gói WBS hiện hành, khớp WBS Task01 và phân biệt riêng hai Issue WBS cũ #4, #25.
- [ ] Backlog/Project có phân công R cho từng gói và liên kết đúng Milestone/Phase tương ứng WBS cấp 2.
- [ ] Mỗi rủi ro có mô tả, người theo dõi và phương án ứng phó; có link minh chứng tới sổ rủi ro.
- [ ] Các trường Start Date, Target Date, Estimate của các Issue được điền bằng giá trị nhóm đã thống nhất; giá trị Estimate sơ bộ được R xác nhận.
```

Trước khi dán checklist, PM/R cần đối chiếu xem các tiêu chí này đúng phạm vi Issue #8 và bổ sung link thật tới kế hoạch, backlog/sổ rủi ro. Không tick tiêu chí chỉ vì đã nhập nội dung.

### Sổ rủi ro nháp để bổ sung vào #8

Các owner dưới đây đề xuất theo vai trò hiện có; PM xác nhận với thành viên trước khi lưu lên Issue.

| ID | Rủi ro | Người theo dõi đề xuất | Ứng phó |
|---|---|---|---|
| R-01 | Thành viên thiếu thời gian do lịch học hoặc công việc cá nhân, làm chậm gói WBS. | Nguyễn Thị Thu Hoài (PM) | R báo sớm khi bị vướng; PM rà backlog/ưu tiên và đề xuất điều chỉnh theo thống nhất nhóm. |
| R-02 | Estimate chưa chính xác hoặc tải tập trung ở một số thành viên. | R của từng gói; PM theo dõi tổng thể | R xác nhận E; PM rà tổng tải định kỳ và chỉ điều chuyển khi thành viên liên quan thống nhất. |
| [#14 – WBS 1.3.2](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | Nguyễn Lê Anh Vũ (`Zenom3224`) | Commit `[task02]` trên nhánh `nhom08-66httt1` (`Refs #14`) | [Bình luận xác nhận #14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | Chờ Tech Lead (`VietAnh2301`) duyệt AC sau khi hoàn tất wireframe | Đã nhận việc, chuyển `In Progress`, xác nhận Estimate 12,3 giờ và phụ thuộc `#11, #12, #13` |
| R-03 | Không tiếp cận đủ giáo viên để khảo sát nhu cầu. | Nguyễn Hải Nam (BA) | Liên hệ sớm qua các kênh phù hợp; nếu không đủ mẫu, xin GVHD chấp thuận phương án thay thế và ghi rõ giới hạn. |
| R-04 | API AI bị giới hạn/lỗi hoặc lộ khóa truy cập. | Dương Việt Anh (Tech Lead) | Thử tích hợp sớm, xử lý lỗi/timeout, giữ khóa ngoài mã nguồn và giới hạn dữ liệu gửi đi. |
| R-05 | Yêu cầu phát sinh làm tăng phạm vi hoặc ảnh hưởng thời gian. | Nguyễn Thị Thu Hoài (PM) | Tạo CR, đánh giá tác động WBS/thời gian/nhân lực; không triển khai trước khi được phê duyệt. |

PM/R có thể sao chép bảng này vào phần minh chứng của Issue #8 sau khi các owner xác nhận; đây là rủi ro dự kiến, cần cập nhật khi có tình hình thực tế.

### Trạng thái #8 và cập nhật sau ảnh

- Issue header đang hiện `Todo`, trong khi Status của item trong Project là `In Progress`; cần thống nhất để cùng phản ánh trạng thái thực tế.
- Assignees đang có `ThuHoai10` và `NguyenHNam241`; R của WBS 1.1.7 là Hoài.
- `Start date` là 2026-12-09, `Target date` là 2026-12-13. Hoài xác nhận đã nhập Labels/Priority và Estimate 24,7 giờ theo PERT cho các WBS; các R cần rà lại Estimate của mình.
- Milestone/Phase trong ảnh là 1.1; Milestone chưa có Due date. Sau ảnh, Hoài xác nhận đã thêm labels và estimates theo danh sách đã thống nhất; cần kiểm tra trực tiếp trên Project nếu báo cáo cần ghi trạng thái hiện tại chính xác.
- Trong mục `Đầu việc`, ba ô được tick và việc lập rủi ro/người theo dõi/ứng phó còn chưa tick. Chưa chuyển sang review/Done cho đến khi có sổ rủi ro và link minh chứng.

## C. Báo cáo xử lý Change Request `[CR-01]`

### Nội dung giả lập để PM đăng thành Issue

**Tiêu đề:** `[CR-01] Tích hợp đồng bộ kế hoạch bài dạy với hệ thống LMS của trường`

```markdown
## 1. Nguồn phát sinh và yêu cầu mới
Tình huống giả lập: một giáo viên đề nghị gửi kế hoạch bài dạy đã soạn trực tiếp sang hệ thống LMS của trường bằng tài khoản của trường.

## 2. Phân tích tác động
- Phạm vi/WBS: yêu cầu tích hợp LMS và xác thực tài khoản trường chưa nằm trong 26 gói WBS; Task01 xác định tích hợp LMS là ngoài phạm vi.
- Tiến độ: cần khảo sát API/điều kiện truy cập và bổ sung thiết kế, tích hợp, kiểm thử.
- Nhân lực: cần Tech Lead/Dev, BA và QA đánh giá bảo mật, quyền truy cập, dữ liệu và kiểm thử tích hợp.

## 3. Phương án đề xuất
Đề xuất không đưa vào prototype hiện tại; ghi nhận thành hướng phát triển sau khi có phạm vi, quyền truy cập LMS và kế hoạch mới.

## 4. Quyết định PM
PM xác nhận quyết định và lý do tại đây. Nếu từ chối ở giai đoạn hiện tại, gắn nhãn `out-of-scope` và đóng Issue với lý do `not planned`.
```

PM cần đăng nội dung trên thành Issue thật, gắn `type:change-request`, ghi quyết định trong Issue, rồi thay phần link/kết quả dưới đây bằng URL Issue.

| Trường thông tin | Kết quả |
|---|---|
| Link Issue `[CR-01]` | Nhóm trưởng tạo Issue mới trên kho nhóm, gắn `type:change-request`, rồi chèn link tại đây |
| Nguồn phát sinh và yêu cầu mới | Ghi rõ người đề xuất, lý do, đầu ra mong muốn và phần nằm ngoài baseline Task01 |
| Tác động tới WBS, tiến độ, nhân lực | R và PM đánh giá các gói bị ảnh hưởng, Estimate/Target Date và tải thành viên |
| Phương án đề xuất | Chấp nhận và cập nhật baseline, hoặc từ chối/hoãn; ghi căn cứ quyết định |
| Quyết định PM | PM ghi quyết định thật trong Issue/comment; nếu từ chối, thêm `out-of-scope` và đóng `not planned` |

**Tình trạng:** hồ sơ local hiện chưa có link hoặc kết quả mô phỏng CR-01; không ghi là đã hoàn thành trước khi Issue tồn tại và quyết định được lưu trên GitHub.

## D. Theo dõi đóng góp cá nhân

Task02 yêu cầu cả 5 thành viên tự cập nhật Issue thuộc WBS mình phụ trách và có tối thiểu một commit `[task02]` bằng tài khoản GitHub cá nhân. Trong lịch sử nhánh được kiểm tra hiện có commit `[task02]` của **Nguyễn Thị Thu Hoài** và **Nguyễn Hải Nam**; chưa thấy commit `[task02]` của **Dương Việt Anh, Nguyễn Cẩm Vân, Nguyễn Lê Anh Vũ**.

| Thành viên | Commit `[task02]` thấy trong lịch sử nhánh | Việc cần làm |
|---|---|---|
| Nguyễn Thị Thu Hoài | Có | Hoàn thiện phần PM/CR và xác nhận quyền Project |
| Nguyễn Hải Nam | Có | Xác nhận Estimate các gói mình là R và hoàn tất Issue được chọn cho mô phỏng |
| Dương Việt Anh | Chưa thấy | Tự cập nhật Issue WBS của mình và commit `[task02]` bằng tài khoản cá nhân |
| Nguyễn Cẩm Vân | Chưa thấy | Tự cập nhật Issue WBS của mình và commit `[task02]` bằng tài khoản cá nhân |
| Nguyễn Lê Anh Vũ | Có (`[task02]`) | Đã cập nhật 7 Issue WBS (`#1, #7, #14, #18, #19, #22, #28`), chọn `#14` mô phỏng vòng đời và commit phần việc bằng tài khoản `Zenom3224` |

## Kết luận Checklist 3

Đã có bảng đếm Issue và tổng Estimate sơ bộ theo RACI để nhóm rà soát tải. Báo cáo chỉ hoàn tất khi có kết quả thật của hai vòng đời Issue, CR-01, xác nhận Estimate của các R và commit `[task02]` của đủ năm thành viên.
