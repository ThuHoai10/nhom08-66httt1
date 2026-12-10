# 03. WBS VÀ TỪ ĐIỂN WBS

**Đề tài:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn.
**Người phụ trách tài liệu:** Dương Việt Anh – Tech Lead
**Trạng thái:** Bản dự thảo rà soát theo mẫu tham khảo; các gói là kế hoạch, chưa phải xác nhận đã hoàn thành. Stack/API chỉ được chốt sau khi nhóm thống nhất.

## 1. Mục đích và nguyên tắc phân rã

WBS chia phạm vi đã nêu tại `02_tuyen_bo_pham_vi.md` thành **26 gói công việc cấp cuối**, có đầu ra và điều kiện kiểm tra để phân công, ước lượng và theo dõi. Cấu trúc có ba cấp: dự án `1.0`, hạng mục `1.x`, gói công việc `1.x.y`.

- **Bao phủ phạm vi:** các gói con bao quát deliverables D1–D7; không đưa chức năng ngoài phạm vi vào backlog nếu chưa được duyệt CR.
- **Gói có thể kiểm tra:** tên gói nêu hành động/đầu ra cụ thể; từ điển ghi mô tả, điều kiện hoàn thành và deliverable.
- **Công nghệ chưa chốt:** kiến trúc, framework, cơ sở dữ liệu và dịch vụ AI là quyết định cần có căn cứ; không coi đề xuất là cam kết triển khai.
- **Phân công:** mỗi gói có một A và ít nhất một R trong tài liệu RACI `04`.
- **Mã ổn định:** các mã WBS dùng chung giữa WBS, RACI, ước lượng nguồn lực và báo cáo ánh xạ Task02; đổi mã cần CR và cập nhật đồng bộ.
- **Không công bố vượt thực tế:** đầu ra là dự kiến; chỉ ghi hoàn thành khi có sản phẩm/minh chứng.

## 2. Cấu trúc WBS ba cấp

```text
1.0 Nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông
├── 1.1 Khởi tạo và quản lý phạm vi
│   ├── 1.1.1 Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git
│   ├── 1.1.2 Chốt bối cảnh, mục tiêu SMART và các bên liên quan
│   ├── 1.1.3 Lập tuyên bố phạm vi ba luồng AI và tiêu chí nghiệm thu
│   ├── 1.1.4 Phân rã WBS ba cấp và lập từ điển cho 26 gói công việc
│   ├── 1.1.5 Lập RACI cho 26 gói và quy tắc kiểm soát phạm vi
│   ├── 1.1.6 Thiết lập quy trình Change Request và sổ theo dõi thay đổi
│   └── 1.1.7 Lập kế hoạch mốc, phân công, rủi ro và backlog dự án
├── 1.2 Nghiên cứu và đặc tả yêu cầu
│   ├── 1.2.1 Tổng hợp tài liệu nghiên cứu và giải pháp AI hỗ trợ giáo viên
│   ├── 1.2.2 Khảo sát nhu cầu và khó khăn của giáo viên phổ thông
│   ├── 1.2.3 Đặc tả yêu cầu chức năng và phi chức năng có truy vết
│   └── 1.2.4 Chốt yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên
├── 1.3 Phân tích và thiết kế giải pháp
│   ├── 1.3.1 Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động
│   ├── 1.3.2 Thiết kế wireframe responsive cho màn hình nhập và kết quả AI
│   ├── 1.3.3 Lập sơ đồ chức năng và mô hình dữ liệu/luồng xử lý
│   └── 1.3.4 Đề xuất và xác nhận kiến trúc Web, tích hợp AI và công nghệ
├── 1.4 Xây dựng prototype Web tích hợp AI
│   ├── 1.4.1 Dựng khung ứng dụng theo stack đã được nhóm xác nhận
│   ├── 1.4.2 Xây dựng giao diện nhập ngữ cảnh và hiển thị bản nháp
│   ├── 1.4.3 Tạo bản nháp kế hoạch bài dạy từ ngữ cảnh giáo viên
│   ├── 1.4.4 Tạo dàn ý hoặc nội dung bản nháp bài giảng
│   ├── 1.4.5 Tạo gợi ý hoạt động chuyên môn theo chủ đề và mục tiêu
│   ├── 1.4.6 Tích hợp thao tác xem, chỉnh sửa, lưu hoặc loại bỏ bản nháp
│   └── 1.4.7 Tích hợp dịch vụ AI an toàn và xử lý lỗi/giới hạn API
└── 1.5 Kiểm thử, đánh giá và bàn giao
    ├── 1.5.1 Lập bộ kiểm thử cho ba luồng và các ca lỗi chính
    ├── 1.5.2 Thực thi kiểm thử chức năng và lưu kết quả có minh chứng
    ├── 1.5.3 Đánh giá chất lượng, giới hạn AI và tổng hợp cải tiến
    └── 1.5.4 Hoàn thiện báo cáo, hướng dẫn, demo và bàn giao
```

| Hạng mục | Tên | Số gói cấp cuối |
|---|---|---:|
| `1.1` | Khởi tạo và quản lý phạm vi | 7 |
| `1.2` | Nghiên cứu và đặc tả yêu cầu | 4 |
| `1.3` | Phân tích và thiết kế giải pháp | 4 |
| `1.4` | Xây dựng prototype Web tích hợp AI | 7 |
| `1.5` | Kiểm thử, đánh giá và bàn giao | 4 |
| **Tổng** |  | **26** |

## 3. Từ điển WBS – gói công việc cấp cuối

| Mã | Tên gói công việc | Mô tả cụ thể | Đầu ra / điều kiện hoàn thành | Deliverable |
|---|---|---|---|---|
| `1.1.1` | Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git | Đối chiếu repository/nhánh nhóm, danh sách 5 thành viên và thống nhất quy tắc nhánh, commit, lưu tài liệu. | Thông tin repository, danh sách nhóm và quy ước Git được ghi/kiểm tra; không đưa bí mật vào kho. | D1 |
| `1.1.2` | Chốt bối cảnh, mục tiêu SMART và các bên liên quan | Mô tả vấn đề giáo viên, đối tượng, stakeholder và mục tiêu đo được; đánh dấu nội dung cần xác minh bằng khảo sát. | Tài liệu tổng quan có bối cảnh, mục tiêu, đối tượng và stakeholder; giả định chưa được xác minh được ghi rõ. | D1 |
| `1.1.3` | Lập tuyên bố phạm vi ba luồng AI và tiêu chí nghiệm thu | Chốt In-Scope/Out-of-Scope, ba luồng tạo bản nháp, deliverables, giả định, ràng buộc và tiêu chí nghiệm thu. | Tuyên bố phạm vi liên kết được mỗi đầu ra với tiêu chí kiểm tra; nội dung ngoài phạm vi không bị ngầm cam kết. | D1 |
| `1.1.4` | Phân rã WBS ba cấp và lập từ điển cho 26 gói công việc | Phân rã phạm vi thành các gói cuối có mã, mô tả, đầu ra, tiêu chí hoàn thành và liên kết deliverable. | Có 26 gói WBS cấp cuối, mỗi gói có đầu ra kiểm tra được; mã khớp RACI và Task02/Task03. | D1 |
| `1.1.5` | Lập RACI cho 26 gói và quy tắc kiểm soát phạm vi | Gán R/A/C/I theo vai trò 5 thành viên; bảo đảm mỗi gói có R và đúng một A; quy định rà soát tải việc. | Ma trận có đủ 26 mã WBS, mỗi dòng có ít nhất một R và đúng một A; phân công được nhóm rà soát. | D1 |
| `1.1.6` | Thiết lập quy trình Change Request và sổ theo dõi thay đổi | Định nghĩa tiếp nhận, đánh giá, phê duyệt, cập nhật baseline và lưu vết CR; tạo biểu mẫu và sổ thay đổi. | Có quy trình, biểu mẫu và sổ theo dõi; thay đổi phạm vi chỉ được triển khai sau khi duyệt đúng thẩm quyền. | D1 |
| `1.1.7` | Lập kế hoạch mốc, phân công, rủi ro và backlog dự án | Lập kế hoạch theo lịch học phần đã xác nhận; đưa WBS vào backlog/Project; ghi rủi ro và người theo dõi. | Kế hoạch khớp WBS; ngày/ước lượng chưa xác nhận để trống; rủi ro có mô tả, người theo dõi và cách ứng phó. | D3 |
| `1.2.1` | Tổng hợp tài liệu nghiên cứu và giải pháp AI hỗ trợ giáo viên | Tìm tài liệu về soạn kế hoạch bài dạy, bài giảng, hoạt động chuyên môn và các giải pháp liên quan; ghi nguồn, ngày truy cập. | Có tối thiểu 5 nguồn có thể kiểm tra, mỗi nguồn nêu nội dung liên quan và giới hạn áp dụng. | D2 |
| `1.2.2` | Khảo sát nhu cầu và khó khăn của giáo viên phổ thông | Chuẩn bị câu hỏi, thu thập ý kiến giáo viên nếu tiếp cận được, ẩn danh dữ liệu và ghi phương pháp/giới hạn. | Có công cụ và kết quả khảo sát tối thiểu 3 giáo viên; nếu không khả thi, ghi rõ giới hạn và phương án được GVHD chấp thuận. | D2 |
| `1.2.3` | Đặc tả yêu cầu chức năng và phi chức năng có truy vết | Chuyển nhu cầu thành yêu cầu có mã, mô tả, nguồn, mức ưu tiên do nhóm xác nhận và tiêu chí kiểm tra. | Mỗi yêu cầu có mã và nguồn/truy vết; bao phủ ba luồng, khả năng chỉnh sửa, bảo mật và giới hạn AI. | D2 |
| `1.2.4` | Chốt yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên | Xác định trường ngữ cảnh tối thiểu cho từng luồng, dạng kết quả, thao tác xem/sửa/lưu/bỏ và dữ liệu không thu thập. | Bảng đầu vào/đầu ra cho ba luồng nhất quán với phạm vi; không yêu cầu dữ liệu cá nhân học sinh. | D2 |
| `1.3.1` | Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động | Vẽ ba luồng từ nhập môn học/khối lớp/chủ đề/mục tiêu đến nhận bản nháp và giáo viên rà soát. | Mỗi luồng có bước nhập ngữ cảnh, tạo gợi ý, xem và chỉnh sửa; có nhánh lỗi/thiếu dữ liệu chính. | D4 |
| `1.3.2` | Thiết kế wireframe responsive cho màn hình nhập và kết quả AI | Phác thảo màn hình nhập ngữ cảnh, trạng thái chờ/lỗi, kết quả và thao tác chỉnh sửa cho ba luồng. | Wireframe bao phủ luồng chính trên kích thước màn hình mục tiêu; nhãn AI tham khảo và thao tác người dùng rõ ràng. | D4 |
| `1.3.3` | Lập sơ đồ chức năng và mô hình dữ liệu/luồng xử lý | Biểu diễn chức năng chính, dữ liệu vào/ra, thành phần xử lý và quan hệ giữa giao diện, backend, AI, lưu trữ. | Sơ đồ thống nhất với yêu cầu; xác định dữ liệu nào được lưu, dữ liệu nào không lưu và điểm kiểm soát lỗi. | D4 |
| `1.3.4` | Đề xuất và xác nhận kiến trúc Web, tích hợp AI và công nghệ | So sánh phương án frontend, backend, lưu trữ, AI/API theo năng lực nhóm, chi phí, bảo mật và khả năng demo; ghi quyết định. | Tài liệu kiến trúc có sơ đồ thành phần, giao tiếp và lý do chọn; công nghệ chưa được nhóm chốt vẫn ghi là đề xuất. | D4 |
| `1.4.1` | Dựng khung ứng dụng theo stack đã được nhóm xác nhận | Khởi tạo cấu trúc mã nguồn, cấu hình chạy local, kết nối các thành phần đã chọn và quản lý cấu hình bí mật an toàn. | Ứng dụng khởi chạy theo hướng dẫn; khóa API/mật khẩu không nằm trong mã nguồn hoặc commit. | D5 |
| `1.4.2` | Xây dựng giao diện nhập ngữ cảnh và hiển thị bản nháp | Hiện trường nhập theo yêu cầu, kiểm tra dữ liệu bắt buộc, trạng thái đang xử lý/lỗi và khu vực kết quả AI. | Người dùng nhập được ngữ cảnh hợp lệ, nhận được trạng thái rõ ràng và xem được kết quả; giao diện khớp wireframe đã duyệt. | D5 |
| `1.4.3` | Tạo bản nháp kế hoạch bài dạy từ ngữ cảnh giáo viên | Xây dựng luồng tạo kế hoạch có cấu trúc theo đầu vào, trình bày mục tiêu/nội dung/tiến trình theo yêu cầu đã duyệt. | Tạo được bản nháp từ ngữ cảnh mẫu; đầu ra hiển thị cảnh báo tham khảo và cho phép giáo viên rà soát. | D5 |
| `1.4.4` | Tạo dàn ý hoặc nội dung bản nháp bài giảng | Xây dựng luồng tạo dàn ý/nội dung bài giảng theo môn, khối lớp, chủ đề và mục tiêu đã cung cấp. | Tạo được dàn ý/nội dung từ ngữ cảnh mẫu; giáo viên xem và chỉnh sửa được; không tuyên bố nội dung đã được thẩm định. | D5 |
| `1.4.5` | Tạo gợi ý hoạt động chuyên môn theo chủ đề và mục tiêu | Xây dựng luồng đề xuất hoạt động phù hợp ngữ cảnh do giáo viên cung cấp, kèm thông tin giải thích nếu phạm vi yêu cầu. | Tạo được danh sách gợi ý từ ngữ cảnh mẫu; giáo viên có thể xem, chỉnh sửa hoặc bỏ gợi ý. | D5 |
| `1.4.6` | Tích hợp thao tác xem, chỉnh sửa, lưu hoặc loại bỏ bản nháp | Kết nối ba luồng với giao diện thống nhất và cung cấp thao tác giáo viên kiểm soát nội dung AI tạo. | Cả ba luồng cho phép xem và chỉnh sửa; thao tác lưu/bỏ hoạt động theo phạm vi đã duyệt và không làm mất dữ liệu ngoài dự kiến. | D5 |
| `1.4.7` | Tích hợp dịch vụ AI an toàn và xử lý lỗi/giới hạn API | Kết nối backend với dịch vụ AI được nhóm chọn; xử lý lỗi, timeout/hạn mức và tránh gửi dữ liệu không cần thiết. | Lỗi dịch vụ không làm sập giao diện; thông báo an toàn; khóa API được bảo vệ; dữ liệu gửi đi phù hợp quy tắc đã duyệt. | D5 |
| `1.5.1` | Lập bộ kiểm thử cho ba luồng và các ca lỗi chính | Viết tình huống, dữ liệu vào, kết quả mong đợi và điều kiện đạt cho chức năng, dữ liệu thiếu và lỗi dịch vụ. | Có tối thiểu 10 tình huống bao phủ ba luồng, chỉnh sửa kết quả và ít nhất một số ca lỗi/biên. | D6 |
| `1.5.2` | Thực thi kiểm thử chức năng và lưu kết quả có minh chứng | Chạy bộ kiểm thử trên phiên bản prototype, ghi kết quả thực tế, Pass/Fail, lỗi và bằng chứng. | Mỗi tình huống có kết quả thực tế và kết luận; lỗi nghiêm trọng được xử lý hoặc ghi rõ lý do tồn tại. | D6 |
| `1.5.3` | Đánh giá chất lượng, giới hạn AI và tổng hợp cải tiến | Đánh giá tính liên quan, đầy đủ, dễ chỉnh sửa của đầu ra; ghi rõ đánh giá nội bộ hay phản hồi người dùng thực tế. | Có tiêu chí đánh giá và kết quả; không trình bày ý kiến nhóm như khảo sát người dùng; có danh sách giới hạn/cải tiến. | D6 |
| `1.5.4` | Hoàn thiện báo cáo, hướng dẫn, demo và bàn giao | Tổng hợp kết quả, công nghệ thực tế, giới hạn; chuẩn bị hướng dẫn chạy, slide/kịch bản demo và danh mục bàn giao. | Tài liệu khớp phiên bản prototype; hướng dẫn có thể làm theo; demo trình bày đúng chức năng có thật; có danh sách bàn giao. | D7 |

## 4. Truy vết WBS với deliverables

| Deliverable | Gói WBS | Nội dung kiểm tra |
|---|---|---|
| **D1 – Hồ sơ xác định phạm vi** | `1.1.1`–`1.1.6` | Đủ hồ sơ Task01; mục tiêu, phạm vi, WBS, RACI và CR nhất quán. |
| **D2 – Hồ sơ nghiên cứu và yêu cầu** | `1.2.1`–`1.2.4` | Nguồn nghiên cứu, ý kiến/giới hạn khảo sát và yêu cầu có mã, nguồn, mức ưu tiên. |
| **D3 – Hồ sơ quản lý dự án** | `1.1.7`, `1.5.4` | Kế hoạch, phân công, rủi ro, báo cáo và bàn giao khớp baseline. |
| **D4 – Tài liệu thiết kế** | `1.3.1`–`1.3.4` | Ba luồng, wireframe, sơ đồ chức năng/dữ liệu và kiến trúc có căn cứ. |
| **D5 – Prototype Web tích hợp AI** | `1.4.1`–`1.4.7` | Ba luồng hoạt động; giáo viên xem/chỉnh sửa; xử lý lỗi và bảo vệ thông tin. |
| **D6 – Tài liệu kiểm tra và đánh giá** | `1.5.1`–`1.5.3` | Tình huống, kết quả kiểm thử, giới hạn AI và cải tiến có minh chứng. |
| **D7 – Báo cáo, hướng dẫn và demo** | `1.5.4` | Báo cáo, hướng dẫn, slide/kịch bản demo và danh mục bàn giao khớp sản phẩm thực tế. |

## 5. Phụ thuộc và điều kiện thực hiện

- `1.2.x` cung cấp căn cứ cho `1.3.x`; thiết kế phải truy vết về yêu cầu đã được nhóm rà soát.
- `1.4.x` chỉ triển khai sau khi nhóm xác nhận stack/AI/API và ranh giới dữ liệu tại `1.3.4`.
- `1.5.1` cần bám tiêu chí nghiệm thu D5; `1.5.2` chỉ ghi kết quả sau khi chạy trên phiên bản có thể kiểm tra.
- `1.5.3` phân biệt đánh giá nội bộ với phản hồi giáo viên thực tế; không bịa số liệu hoặc kết quả khảo sát.
- `1.5.4` phản ánh đúng sản phẩm, giới hạn và công nghệ đã dùng; không tuyên bố tính năng chưa xây dựng.
- Mọi thay đổi gói, phạm vi hoặc tiêu chí nghiệm thu phải qua quy trình tại `05_kiem_soat_thay_doi_pham_vi.md`.

## 6. Liên kết tài liệu

- Phạm vi và deliverables: [02_tuyen_bo_pham_vi.md](./02_tuyen_bo_pham_vi.md)
- Phân công RACI: [04_raci_va_kiem_soat_pham_vi.md](./04_raci_va_kiem_soat_pham_vi.md)
- Kiểm soát thay đổi: [05_kiem_soat_thay_doi_pham_vi.md](./05_kiem_soat_thay_doi_pham_vi.md)
- Ước lượng nguồn lực: [02_bang_uoc_luong_pert_wbs.md](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md)
- Ánh xạ Task02: [bao_cao_anh_xa_github_projects.md](../02-github-projects/bao_cao_anh_xa_github_projects.md)
