# 04. Ma trận RACI và kiểm soát phạm vi

## 1. Quy ước RACI

- **R (Responsible):** trực tiếp thực hiện công việc.
- **A (Accountable):** chịu trách nhiệm cuối cùng, phê duyệt đầu ra và quyết định hoàn thành; mỗi gói công việc chỉ có một A.
- **C (Consulted):** được tham vấn hai chiều trước khi chốt phương án.
- **I (Informed):** được thông báo về tiến độ, quyết định và kết quả.

**Vai trò thành viên:**

| Thành viên | Vai trò trong dự án | Trách nhiệm chính trong RACI |
|---|---|---|
| Nguyễn Thị Thu Hoài | Nhóm trưởng (PM) | Điều phối, phê duyệt quản lý, theo dõi tiến độ và tổng hợp dự án |
| Nguyễn Hải Nam | Business Analyst (BA) | Phân tích yêu cầu, khảo sát, phạm vi, deliverables và tài liệu nghiên cứu |
| Dương Việt Anh | Tech Lead | Kiến trúc, công nghệ, thiết kế kỹ thuật và tích hợp hệ thống |
| Nguyễn Cẩm Vân | QA/Risk | Kiểm thử, đánh giá rủi ro, nghiệm thu và ghi nhận cải tiến |
| Nguyễn Lê Anh Vũ | Dev/Docs | Phát triển, hoàn thiện tài liệu, báo cáo, hướng dẫn và demo |

## 2. Ma trận RACI

Ma trận dưới đây ánh xạ với 26 gói công việc cấp cuối đã được cụ thể hóa trong `03_wbs_phan_ra_cong_viec.md`. Phân công R/A là đề xuất theo vai trò; nhóm cần xác nhận năng lực và tải ước lượng trước khi chốt.

**Quy tắc rà soát ma trận:** mỗi gói WBS phải có ít nhất một `R` và đúng một người chịu trách nhiệm cuối cùng `A` (ký hiệu `A/R` nghĩa là cùng một người vừa chịu trách nhiệm cuối cùng vừa trực tiếp thực hiện). Các vai trò `C` và `I` được gán theo nhu cầu phối hợp; mọi thành viên được thông tin về quyết định ảnh hưởng đến phạm vi chung.

| Mã WBS / công việc | Nguyễn Thị Thu Hoài | Nguyễn Hải Nam | Dương Việt Anh | Nguyễn Cẩm Vân | Nguyễn Lê Anh Vũ |
|---|---|---|---|---|---|
| 1.1.1 Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git | A/R | I | C | I | C |
| 1.1.2 Chốt bối cảnh, mục tiêu SMART và các bên liên quan | A/R | C | C | C | I |
| 1.1.3 Lập tuyên bố phạm vi ba luồng AI và tiêu chí nghiệm thu | A | R | C | C | C |
| 1.1.4 Phân rã WBS ba cấp và lập từ điển cho 26 gói công việc | C | C | A/R | C | I |
| 1.1.5 Lập RACI cho 26 gói và quy tắc kiểm soát phạm vi | A | C | C | R | I |
| 1.1.6 Thiết lập quy trình Change Request và sổ theo dõi thay đổi | A | C | C | C | R |
| 1.1.7 Lập kế hoạch mốc, phân công, rủi ro và backlog dự án | A/R | C | C | C | I |
| 1.2.1 Tổng hợp tài liệu nghiên cứu và giải pháp AI hỗ trợ giáo viên | I | A/R | C | C | I |
| 1.2.2 Khảo sát nhu cầu và khó khăn của giáo viên phổ thông | I | A/R | C | C | C |
| 1.2.3 Đặc tả yêu cầu chức năng và phi chức năng có truy vết | I | A/R | C | C | C |
| 1.2.4 Chốt yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên | I | A/R | C | C | C |
| 1.3.1 Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động | I | R | A | C | C |
| 1.3.2 Thiết kế wireframe responsive cho màn hình nhập và kết quả AI | I | C | A | C | R |
| 1.3.3 Lập sơ đồ chức năng và mô hình dữ liệu/luồng xử lý | I | C | A/R | C | C |
| 1.3.4 Đề xuất và xác nhận kiến trúc Web, tích hợp AI và công nghệ | I | C | A/R | C | C |
| 1.4.1 Dựng khung ứng dụng theo stack đã được nhóm xác nhận | I | C | A/R | C | C |
| 1.4.2 Xây dựng giao diện nhập ngữ cảnh và hiển thị bản nháp | I | C | A | C | R |
| 1.4.3 Tạo bản nháp kế hoạch bài dạy từ ngữ cảnh giáo viên | I | C | A | C | R |
| 1.4.4 Tạo dàn ý hoặc nội dung bản nháp bài giảng | I | C | A/R | C | C |
| 1.4.5 Tạo gợi ý hoạt động chuyên môn theo chủ đề và mục tiêu | I | C | A/R | C | C |
| 1.4.6 Tích hợp thao tác xem, chỉnh sửa, lưu hoặc loại bỏ bản nháp | I | C | A | C | R |
| 1.4.7 Tích hợp dịch vụ AI an toàn và xử lý lỗi/giới hạn API | I | C | A/R | C | C |
| 1.5.1 Lập bộ kiểm thử cho ba luồng và các ca lỗi chính | I | C | C | A/R | C |
| 1.5.2 Thực thi kiểm thử chức năng và lưu kết quả có minh chứng | I | C | C | A/R | C |
| 1.5.3 Đánh giá chất lượng, giới hạn AI và tổng hợp cải tiến | C | C | C | A/R | C |
| 1.5.4 Hoàn thiện báo cáo, hướng dẫn, demo và bàn giao | A | C | C | C | R |

> Tất cả thành viên được **I** đối với các đầu ra ngoài công việc trực tiếp của họ khi cần theo dõi kết quả chung. Có thể thay đổi vai trò bằng Change Request nhưng không được bỏ người thực hiện hoặc người chịu trách nhiệm cuối cùng cho gói công việc.

### 2.1. Phân công trách nhiệm trong xử lý Change Request

Bảng này bổ sung vai trò theo từng bước CR; nội dung cần thống nhất với quy trình 8 bước tại Mục 3 và tài liệu `05`.

| Bước CR | Nguyễn Thị Thu Hoài (PM) | Nguyễn Hải Nam (BA) | Dương Việt Anh (Tech Lead) | Nguyễn Cẩm Vân (QA/Risk) | Nguyễn Lê Anh Vũ (Dev/Docs) |
|---|---|---|---|---|---|
| Ghi nhận và cấp mã CR | A/R | C | I | I | I |
| Phân loại và xác định phần bị ảnh hưởng | A | R | C | C | I |
| Đánh giá tác động kỹ thuật, nguồn lực và rủi ro | A | C | R | R | C |
| Rà soát phương án với mục tiêu, phạm vi và tiêu chí | A/R | C | C | C | I |
| Phê duyệt nội bộ / trình giảng viên khi thuộc cấp cốt lõi | A/R* | C | C | C | I |
| Cập nhật baseline sau khi được duyệt | A | R** | R** | C | R** |
| Triển khai, kiểm tra và thông báo | A | C | R | R | R |
| Lưu hồ sơ CR và đóng yêu cầu | A | I | C | C | R |

`*` PM xử lý thay đổi nội bộ sau khi lấy ý kiến nhóm; thay đổi mục tiêu, yêu cầu học phần hoặc deliverable bắt buộc phải trình GVHD Đỗ Oanh Cường phê duyệt. `**` Người thực hiện cụ thể phụ thuộc tài liệu bị ảnh hưởng và phân công WBS; PM rà soát tính đồng bộ.

## 3. Quy trình kiểm soát phạm vi

### 3.1. Nguyên tắc

- Phạm vi đã chốt gồm các deliverables, in-scope, out-of-scope, WBS và tiêu chí nghiệm thu tương ứng.
- Chỉ thay đổi phạm vi sau khi có đề xuất bằng văn bản và được phê duyệt.
- Không tự bổ sung chức năng, công nghệ hoặc deliverables mới trong quá trình triển khai.
- Thay đổi khẩn cấp vẫn phải được ghi nhận và đánh giá tác động, sau đó có quyết định theo quy trình.

### 3.2. Quy trình đề xuất và phê duyệt

| Bước | Thực hiện | Người phụ trách | Kết quả |
|---|---|---|---|
| 1. Ghi nhận yêu cầu | Thành viên mô tả thay đổi, lý do, đầu ra mong muốn và phạm vi ảnh hưởng | Người đề xuất; Nguyễn Thị Thu Hoài (PM) ghi mã CR | Phiếu Change Request ở trạng thái **Đang ghi nhận** |
| 2. Phân loại và đánh giá ban đầu | Xác định thay đổi thuộc nội dung, công nghệ, thời gian, nhân lực, tài nguyên hay rủi ro | Nguyễn Thị Thu Hoài (A); Nguyễn Hải Nam (BA) hỗ trợ phân tích | Phạm vi và deliverables bị ảnh hưởng được xác định |
| 3. Đánh giá tác động | Phân tích mục tiêu, WBS, deliverables, thời gian, nhân lực, công nghệ, chi phí, rủi ro, phụ thuộc và tiêu chí nghiệm thu | PM tổng hợp; Dương Việt Anh đánh giá kỹ thuật; Nguyễn Cẩm Vân đánh giá rủi ro/QA | Báo cáo tác động có phương án thay thế và đề xuất xử lý |
| 4. Rà soát | Nhóm đối chiếu tác động với mục tiêu SMART, tiêu chí, ngân sách thời gian và khả năng hoàn thành | Nguyễn Thị Thu Hoài (PM) chủ trì; toàn nhóm tham gia | Ý kiến đồng thuận hoặc phương án điều chỉnh |
| 5. Phê duyệt | Nhóm trình giảng viên hướng dẫn nếu thay đổi làm thay đổi mục tiêu, phạm vi cốt lõi, deliverables bắt buộc hoặc yêu cầu học phần; nếu không thuộc nhóm này, PM có thể tổng hợp quyết định theo ý kiến thống nhất của nhóm | Giảng viên hướng dẫn hoặc Nhóm trưởng theo thẩm quyền được giao | Trạng thái **Đã duyệt**, **Từ chối** hoặc **Hoãn** |
| 6. Cập nhật đường cơ sở | Chỉ khi được duyệt, cập nhật tuyên bố phạm vi, WBS, RACI, kế hoạch, nguồn lực và tài liệu liên quan; ghi phiên bản và ngày hiệu lực | Thành viên phụ trách tài liệu tương ứng; PM kiểm tra | Đường cơ sở mới và danh sách tài liệu liên quan |
| 7. Triển khai và thông báo | Giao task mới, cập nhật tiến độ, thông báo quyết định cho các bên liên quan và ghi nhận kết quả | PM điều phối; thành viên R thực hiện; QA kiểm tra đầu ra | Công việc được triển khai và nghiệm thu |
| 8. Lưu vết | Lưu phiếu CR, đánh giá tác động, quyết định, tài liệu trước/sau thay đổi và bằng chứng nghiệm thu | PM, nhóm trưởng lưu trong thư mục dự án hoặc Issue/Pull Request | Hồ sơ kiểm soát thay đổi đầy đủ |

### 3.3. Trạng thái và quyền phê duyệt

- **Đang ghi nhận:** yêu cầu đã được ghi lại nhưng chưa đánh giá.
- **Đang đánh giá:** tác động đang được phân tích.
- **Hoãn:** cần thêm dữ liệu hoặc chờ thẩm quyền quyết định.
- **Đã duyệt:** thay đổi được phép triển khai và cập nhật cơ sở phạm vi.
- **Từ chối:** không thực hiện thay đổi; lý do và phản hồi được ghi rõ.
- **Hoàn thành:** thay đổi đã triển khai và được nghiệm thu.

**Quy tắc phê duyệt:** nhóm trưởng là đầu mối tiếp nhận, tổng hợp và theo dõi CR. PM chỉ chốt thay đổi nội bộ sau khi đã lấy ý kiến các thành viên bị ảnh hưởng; thay đổi mục tiêu, phạm vi cốt lõi, deliverable bắt buộc hoặc yêu cầu học phần phải trình GVHD Đỗ Oanh Cường phê duyệt. Tech Lead đánh giá thay đổi kỹ thuật; QA/Risk đánh giá rủi ro và tiêu chí kiểm tra. Nếu chưa có quyết định, trạng thái là **Hoãn**, không triển khai thay đổi.

## 4. Biểu mẫu Change Request

| Trường thông tin | Nội dung |
|---|---|
| Mã CR / ngày đề xuất | Ví dụ: CR-01 / 08-12-2026 |
| Người đề xuất | Họ tên và vai trò |
| Trạng thái | Đang ghi nhận / Đang đánh giá / Hoãn / Đã duyệt / Từ chối / Hoàn thành |
| Mô tả thay đổi | Nội dung cần thêm, bớt hoặc điều chỉnh |
| Lý do và đầu ra mong muốn | Tính cấp thiết, lợi ích, tiêu chuẩn hoặc vấn đề cần giải quyết |
| Mã WBS / deliverable liên quan | Liệt kê công việc và sản phẩm bị ảnh hưởng |
| Tác động tới mục tiêu và phạm vi | Phân tích ảnh hưởng tới mục tiêu SMART, in-scope/out-of-scope |
| Tác động tới thời gian và nhân lực | Thời gian tăng/giảm, người phụ trách, phụ thuộc và mốc giao mới |
| Tác động tới công nghệ và chi phí | Công cụ/API mới, dữ liệu, thiết bị, chi phí hoặc ràng buộc tài nguyên |
| Tác động tới rủi ro và QA | Rủi ro mới, rủi ro gia tăng, giải pháp giảm thiểu và trường hợp kiểm thử |
| Phương án thay thế | Cách xử lý thay thế và lý do đề xuất phương án chính |
| Quyết định | Duyệt / Từ chối / Hoãn và lý do |
| Người phê duyệt | Giảng viên hướng dẫn hoặc Nguyễn Thị Thu Hoài |
| Ngày quyết định / ngày hiệu lực | Ngày chốt quyết định và phiên bản tài liệu được cập nhật |
| Kết quả triển khai và nghiệm thu | Người thực hiện, bằng chứng hoàn thành, ngày hoàn thành và người xác nhận |

## 5. Sổ theo dõi thay đổi phạm vi

| Mã CR | Ngày | Người đề xuất | Nội dung thay đổi | Ảnh hưởng | Quyết định | Người phê duyệt | Trạng thái |
|---|---|---|---|---|---|---|---|
| CR-01 | [Ngày] | [Tên] | [Thay đổi] | [Thời gian/chi phí/phạm vi/rủi ro] | [Duyệt/Từ chối/Hoãn] | [Tên] | [Trạng thái] |

## 6. Tiêu chí kiểm soát và lưu vết

- Mỗi thay đổi có mã CR, người đề xuất, ngày ghi nhận, đánh giá tác động và quyết định.
- Tài liệu cơ sở chỉ được cập nhật sau khi có quyết định duyệt.
- Phiếu CR, báo cáo tác động và bằng chứng phê duyệt được lưu trong Issue/Pull Request hoặc thư mục tài liệu dự án.
- Mỗi cập nhật cơ sở ghi rõ phiên bản hoặc ngày hiệu lực và đối chiếu thay đổi giữa tài liệu cũ/mới.
- Thành viên không được khởi tạo công việc nằm ngoài WBS nếu chưa cập nhật cơ sở phạm vi qua CR.
- PM chịu trách nhiệm bảo đảm thay đổi được thông báo tới toàn nhóm và các bên liên quan có ảnh hưởng.
> Đã rà soát ma trận RACI và quy trình kiểm soát phạm vi; Issue #3 được Nguyễn Cẩm Vân hoàn thiện.
