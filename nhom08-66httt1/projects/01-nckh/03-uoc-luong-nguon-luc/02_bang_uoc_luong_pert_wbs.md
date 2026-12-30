# 02. Bảng ước lượng PERT theo WBS cấp 3

- **Người phụ trách tệp:** Nguyễn Hải Nam (BA)
- **Căn cứ WBS:** `01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md` (26 gói cấp cuối); **R/A:** `04_raci_va_kiem_soat_pham_vi.md`; **Issue:** GitHub Issues #1–#28
- **Phiên bản:** v0.6 – 30/12/2026

> **Trạng thái số liệu:** Nhóm trưởng đã duyệt baseline PERT toàn dự án ngày 17/12/2026: tổng E **328,5 giờ**, dự phòng **15% = 49,3 giờ**, tổng kế hoạch gồm dự phòng **377,8 giờ**. Nguyễn Hải Nam và Nguyễn Thị Thu Hoài đã xác nhận các dòng được ghi tại cột người ước lượng. Với các dòng do BA tổng hợp từ khối lượng WBS, phê duyệt này chốt giá trị dùng cho kế hoạch nhóm; không ghi thành xác nhận cá nhân của R nếu R chưa trực tiếp xác nhận. Actual effort Hoài báo cho `1.1.2` và `1.1.7` lần lượt là 12h và 18h, hồi cứu do không có time log.

## 1. Hướng dẫn điền

- Ước lượng **person-hours** cho toàn bộ effort thực tế của gói, gồm người thực hiện và phần phối hợp/review; không đếm trùng giờ giữa các thành viên.
- Điền ba điểm: `O` (thuận lợi), `M` (khả dĩ nhất), `P` (có trở ngại), bảo đảm `O ≤ M ≤ P`.
- Áp dụng Bottom-Up cho từng gói WBS cấp 3: phân rã đầu việc thành các bước/đầu ra nhỏ, ước lượng person-hours từng bước rồi cộng lại thành O, M và P của gói. Cộng E của các gói lên WBS cấp 2 và toàn dự án.
- Với mỗi gói, giải trình riêng ba kịch bản: **O** cộng giờ các bước khi điều kiện thuận lợi; **M** cộng giờ theo cách làm thông thường, gồm rà soát và phối hợp dự kiến; **P** cộng thêm thời gian cho rủi ro cụ thể như liên hệ trễ, lỗi tích hợp hoặc vòng sửa. Không dùng một câu mô tả chung để thay cho căn cứ của cả ba số.
- Tính `E = (O + 4 × M + P) / 6`; `sigma = (P − O) / 6`. Ghi Basis of Estimates bằng khối lượng/đầu ra, giả định về giờ cho từng bước và rủi ro tạo ra chênh lệch O–M–P. Không có căn cứ cho một thành phần thì ghi **chờ R xác nhận/ước lượng**, không suy diễn giờ.
- Không cộng cùng một person-hour vào nhiều gói: phân biệt người viết mã sửa lỗi với người chạy lại test; phân biệt phần họp với phần chuẩn bị/theo dõi; ghi rõ ở dòng nào nhận effort của từng việc ẩn trong Mục 4.
- 11 gói đã Done (`1.1.1`–`1.1.7`, `1.2.1`–`1.2.4`); `1.3.1` đang In Review. Dòng nào ghi **hồi cứu** là ước lượng lại dựa trên đầu ra thực tế, vì nhóm không có nhật ký giờ (time log).
- Mỗi mã WBS cấp 3 ghép với đúng một GitHub Issue (đã đối chiếu tiêu đề `[WBS x.x.x]` ngày 10/12/2026).

> **Trạng thái giải trình:** Nhóm trưởng đã duyệt dùng các O/M/P/E trong bảng làm baseline kế hoạch ngày 17/12/2026. Các căn cứ được bóc tách theo đầu ra/khối lượng WBS và Issue; phê duyệt baseline không biến số liệu hồi cứu thành time log, cũng không thay cho việc R cập nhật nếu khối lượng thực tế thay đổi trong quá trình làm.

## 2. Bảng PERT cho toàn bộ WBS cấp 3

| WBS | Công việc | R (RACI) | A | O (giờ) | M (giờ) | P (giờ) | E (giờ) | sigma | Basis of Estimates / rủi ro | Người ước lượng | GitHub Issue |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|
| `1.1.1` | Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài | 2 | 3 | 5 | 3,2 | 0,5 | **PERT hồi cứu, chưa có time log chi tiết.** O=2h: kiểm tra fork/nhánh 0,5h + danh sách 5 thành viên 0,5h + quy chuẩn Git 0,5h + ghi kết quả 0,5h. M=3h: thêm 1h đối chiếu quyền truy cập và rà tên/nhánh. P=5h: thêm tối đa 2h nếu phải sửa quyền hoặc quy ước không thống nhất. Hoài báo đã dùng 8h cho phần việc này; số hồi cứu cao hơn E 3,2h là 4,8h, cần giữ như sai lệch thực tế báo cáo chứ không trình bày E là actual. Cột R vẫn là Anh Vũ theo RACI Task01; cần PM đối chiếu người thực hiện/Assignee và không tự đổi R từ số giờ thực tế. | Hoài báo actual hồi cứu 8h; R và PM cần đối chiếu | [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) |
| `1.1.2` | Chốt bối cảnh, mục tiêu SMART và các bên liên quan | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | 6 | 8 | 12 | 8,3 | 1,0 | **PERT hồi cứu, Hoài xác nhận O/M/P ngày 16/12/2026; actual effort 12h, không có time log chi tiết.** O=6h: đọc đề tài/lập dàn ý 1h + viết bối cảnh/vấn đề 2h + lập 3 mục tiêu SMART 1h + xác định 6 stakeholder 1h + ghép/soát tệp 1h. M=8h: O + 2h rà tính nhất quán và hai lượt chỉnh sửa. P=12h: M + tối đa 4h viết lại mục tiêu/đối tượng nếu giả định thay đổi. Đầu ra có 7 mục, 3 mục tiêu SMART, 6 stakeholder và 2 lượt sửa; năng lực nhóm ở mức cơ bản. | Nguyễn Thị Thu Hoài xác nhận O/M/P; actual hồi cứu 12h| [#2](https://github.com/ThuHoai10/nhom08-66httt1/issues/2) |
| `1.1.3` | Lập tuyên bố phạm vi ba luồng AI và tiêu chí nghiệm thu | Nguyễn Hải Nam | Nguyễn Thị Thu Hoài | 6 | 9 | 13 | 9,2 | 1,2 | Hồi cứu theo đầu ra: O=6h gồm mô tả 3 luồng × 1h (3h), 7 deliverable/tiêu chí (2h), In/Out và giả định/ràng buộc (1h). M=9h cộng 2h rà truy vết và 1h PM review. P=13h cộng 4h sửa nếu tiêu chí hoặc ranh giới luồng không nhất quán. | Nguyễn Hải Nam ước lượng | [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6) |
| `1.1.4` | Phân rã WBS ba cấp và lập từ điển cho 26 gói công việc | Dương Việt Anh | Dương Việt Anh | 8 | 12 | 18 | 12,3 | 1,7 | O=8h tương đương khoảng 18 phút/gói để rà cây WBS và ghi tên/mô tả/đầu ra tối thiểu. M=12h (28 phút/gói) gồm kiểm tra phụ thuộc, ranh giới và từ điển deliverable. P=18h thêm 6h cho một lượt phân rã lại và đồng bộ mã nếu phát hiện trùng/thiếu; căn cứ 26 gói, cần R xác nhận thời gian đơn vị. | PM duyệt baseline ngày 17/12/2026 | [#5](https://github.com/ThuHoai10/nhom08-66httt1/issues/5) |
| `1.1.5` | Lập RACI cho 26 gói và quy tắc kiểm soát phạm vi | Nguyễn Cẩm Vân | Nguyễn Thị Thu Hoài | 5 | 8 | 12 | 8,2 | 1,2 | O=5h: điền 26×5 ô RACI khoảng 4h (18 phút/gói) + 1h quy tắc CR. M=8h thêm 2h rà mỗi gói có đúng một R/A và 1h rà quy trình. P=12h thêm 4h chỉnh ma trận khi WBS/phân công đổi. | Nguyễn Cẩm Vân ước lượng – đã xác nhận ngày 16/12/2026 | [#3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3) |
| `1.1.6` | Thiết lập quy trình Change Request và sổ theo dõi thay đổi | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài | 5 | 8 | 12 | 8,2 | 1,2 | O=5h: phác 8 bước (2h), mẫu CR (1,5h), sổ theo dõi (1h), rà liên kết (0,5h). M=8h thêm 3h thử một yêu cầu giả lập và rà vai trò/phê duyệt. P=12h thêm 4h nếu phải sửa luồng phê duyệt hoặc đồng bộ trường dữ liệu. | Đã Done — Anh Vũ & chị Nguyễn Thị Thu Hoài cùng làm (Anh Vũ xác nhận 17/12/2026) | [#7](https://github.com/ThuHoai10/nhom08-66httt1/issues/7) |
| `1.1.7` | Lập kế hoạch mốc, phân công, rủi ro và backlog dự án | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | 28 | 32 | 42 | 33,0 | 2,3 | **PERT bottom-up, Hoài xác nhận O/M/P ngày 16/12/2026; actual effort cá nhân Hoài báo là 18h, không có time log chi tiết.** O=28h: 20h họp nhóm (8 buổi × 0,5h × 5 người; Hoài dự đủ thì 4h cá nhân) + lập/soát 5 milestone 2h + rà 26 gói backlog 3h + ghi 5 rủi ro 2h + tổng hợp quyết định/phân công 1h. M=32h: 20h họp + 3h milestone + 5h rà backlog + 3h risk log + 1h tổng hợp. P=42h: M + 5h cho 2 buổi xử lý rủi ro bổ sung + 5h cập nhật kế hoạch/backlog/risk log. O/M/P là tổng person-hours toàn gói; 18h là actual của Hoài, không phải tổng effort nhóm. | Nguyễn Thị Thu Hoài xác nhận O/M/P; actual cá nhân hồi cứu 18h| [#8](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) |
| `1.2.1` | Tổng hợp tài liệu nghiên cứu và giải pháp AI hỗ trợ giáo viên | Nguyễn Hải Nam | Nguyễn Hải Nam | 6 | 9 | 14 | 9,3 | 1,3 | Hồi cứu: O=6h cho 9 nguồn (khoảng 40 phút/nguồn tìm/đọc/ghi ý chính). M=9h thêm 3h kiểm tra giới hạn, nhóm chủ đề và trích dẫn (20 phút/nguồn). P=14h thêm tối đa 5h nếu nguồn khó tiếp cận hoặc phải thay nguồn không phù hợp; thời lượng là ước lượng của R, không phải log. | Nguyễn Hải Nam ước lượng | [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9) |
| `1.2.2` | Khảo sát nhu cầu và khó khăn của giáo viên phổ thông | Nguyễn Hải Nam | Nguyễn Hải Nam | 8 | 12 | 20 | 12,7 | 2,0 | O=8h: công cụ 19 câu hỏi/kịch bản 4h + 3 giáo viên × 1h trao đổi + 1h tổng hợp. M=12h: công cụ 4h + 5 giáo viên × 1h + 3h tổng hợp/ẩn danh. P=20h thêm 8h liên hệ lại, lịch hủy hoặc làm sạch câu trả lời; P cao do khó tiếp cận người tham gia. Thực tế (15/12/2026) có 3 giáo viên trả lời qua Google Forms, đúng số người của kịch bản O; giữ nguyên baseline O/M/P. | Nguyễn Hải Nam ước lượng | [#10](https://github.com/ThuHoai10/nhom08-66httt1/issues/10) |
| `1.2.3` | Đặc tả yêu cầu chức năng và phi chức năng có truy vết | Nguyễn Hải Nam | Nguyễn Hải Nam | 8 | 12 | 18 | 12,3 | 1,7 | Hồi cứu: O=8h để ghi 42 yêu cầu (khoảng 11 phút/yêu cầu) gồm mã, nguồn, ưu tiên, tiêu chí. M=12h thêm 2h kiểm tra truy vết và 2h họp rà ưu tiên (4 người × 0,5h). P=18h thêm 6h sửa yêu cầu mơ hồ/trùng sau review; giả định đã có nguồn đầu vào. | Nguyễn Hải Nam ước lượng | [#11](https://github.com/ThuHoai10/nhom08-66httt1/issues/11) |
| `1.2.4` | Chốt yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên | Nguyễn Hải Nam | Nguyễn Hải Nam | 4 | 6 | 10 | 6,3 | 1,0 | Hồi cứu: O=4h rà 12 trường đầu vào (2h), 3 cấu trúc đầu ra (1h), 7 thao tác và ranh giới dữ liệu (1h). M=6h thêm 2h đối chiếu nhất quán giữa đầu vào/đầu ra. P=10h thêm 4h nếu cần loại trường nhạy cảm hoặc sửa ranh giới theo phản hồi. | Nguyễn Hải Nam ước lượng | [#12](https://github.com/ThuHoai10/nhom08-66httt1/issues/12) |
| `1.3.1` | Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động | Nguyễn Hải Nam | Dương Việt Anh | 5 | 7 | 11 | 7,3 | 1,0 | Hồi cứu: O=5h cho 3 luồng chính và 4 sơ đồ Mermaid (khoảng 1h/luồng + 2h vẽ/ghi chú). M=7h thêm 1h mô tả 6 nhánh lỗi và 1h Tech Lead rà. P=11h thêm 4h chỉnh sơ đồ/luồng nếu review phát hiện nhánh thiếu hoặc sai thứ tự. | Nguyễn Hải Nam ước lượng | [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) |
| `1.3.2` | Thiết kế wireframe responsive cho màn hình nhập và kết quả AI | Nguyễn Lê Anh Vũ | Dương Việt Anh | 8 | 12 | 18 | 12,3 | 1,7 | O=8h cho 6 màn hình/trạng thái cơ bản (khoảng 1h/màn hình + 2h kết nối luồng). M=12h cho 8 trạng thái (1h/trạng thái + 4h rà responsive/nhận xét). P=18h thêm 6h sửa bố cục nếu yêu cầu ba luồng hoặc trạng thái lỗi thay đổi. Số màn hình là giả định kế hoạch theo mô tả Issue, được PM duyệt; đối chiếu khi chốt prototype. | PM duyệt baseline ngày 17/12/2026; Anh Vũ (R) xác nhận 17/12/2026 | [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) |
| `1.3.3` | Lập sơ đồ chức năng và mô hình dữ liệu/luồng xử lý | Dương Việt Anh | Dương Việt Anh | 6 | 10 | 15 | 10,2 | 1,5 | O=6h cho sơ đồ chức năng (2h), ERD 3 bảng (2h), luồng gọi AI (2h). M=10h thêm 2h rà quan hệ/luồng dữ liệu và 2h cập nhật theo phản hồi. P=15h thêm 5h nếu phát sinh bảng/quan hệ hoặc phải điều chỉnh luồng xử lý; số bảng cần Tech Lead xác nhận. | PM duyệt baseline ngày 17/12/2026 | [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) |
| `1.3.4` | Đề xuất và xác nhận kiến trúc Web, tích hợp AI và công nghệ | Dương Việt Anh | Dương Việt Anh | 6 | 10 | 16 | 10,3 | 1,7 | O=6h: so sánh 2 phương án stack (2h), rà lựa chọn API AI (2h), lập sơ đồ kiến trúc (2h). M=10h thêm 2h spike gọi API và 2h rà yêu cầu bảo mật/vận hành. P=16h thêm 6h nếu API không phù hợp, phải thử phương án thay thế hoặc điều chỉnh kiến trúc; số phương án là giả định kế hoạch được PM duyệt. | PM duyệt baseline ngày 17/12/2026 | [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) |
| `1.4.1` | Dựng khung ứng dụng theo stack đã được nhóm xác nhận | Dương Việt Anh | Dương Việt Anh | 8 | 12 | 20 | 12,7 | 2,0 | O=8h: khởi tạo frontend/backend/CSDL (4h), cấu hình `.env` (2h), README chạy local (2h). M=12h thêm 2h kiểm tra cài đặt và chạy thử trên một máy khác. P=20h thêm 8h xử lý lỗi phiên bản/gói hoặc khác biệt môi trường; sinh viên năm 3, kinh nghiệm stack ở mức cơ bản. | PM duyệt baseline ngày 17/12/2026 | [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) |
| `1.4.2` | Xây dựng giao diện nhập ngữ cảnh và hiển thị bản nháp | Nguyễn Lê Anh Vũ | Dương Việt Anh | 14 | 20 | 32 | 21,0 | 3,0 | O=14h: 3 form × 3h (9h) + hiển thị/chỉnh sửa bản nháp (3h) + trạng thái chờ/lỗi (2h). M=20h thêm 3h kiểm tra responsive/validation và 3h sửa sau review. P=32h thêm 12h nếu luồng hoặc phản hồi API làm phải chỉnh nhiều trạng thái/component; chưa có prototype đo thời gian, các giờ là cơ sở baseline kế hoạch được PM duyệt và sẽ theo dõi sai lệch khi làm. | PM duyệt baseline ngày 17/12/2026; Anh Vũ (R) xác nhận 17/12/2026 | [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) |
| `1.4.3` | Tạo bản nháp kế hoạch bài dạy từ ngữ cảnh giáo viên | Nguyễn Lê Anh Vũ | Dương Việt Anh | 10 | 15 | 24 | 15,7 | 2,3 | O=10h: prompt và mapping đầu vào (3h), gọi API/nhận kết quả (3h), kiểm tra các phần FR-KHBD (4h). M=15h thêm 3h xử lý định dạng và 2h thử các đầu vào mẫu. P=24h thêm 9h nếu đầu ra thiếu/sai cấu trúc và cần chỉnh prompt/API nhiều vòng; giả định kỹ năng code cơ bản. | PM duyệt baseline ngày 17/12/2026; Anh Vũ (R) xác nhận 17/12/2026 | [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) |
| `1.4.4` | Tạo dàn ý hoặc nội dung bản nháp bài giảng | Dương Việt Anh | Dương Việt Anh | 8 | 12 | 20 | 12,7 | 2,0 | O=8h: tái sử dụng kết nối AI của luồng trước (3h), prompt dàn ý (3h), kiểm tra một đầu ra mẫu (2h). M=12h thêm 2h lựa chọn mức chi tiết và 2h rà chất lượng/định dạng. P=20h thêm 8h nếu prompt cho nội dung thiếu hoặc cần sửa tích hợp; tái sử dụng là giả định, R cần xác nhận. | PM duyệt baseline ngày 17/12/2026 | [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) |
| `1.4.5` | Tạo gợi ý hoạt động chuyên môn theo chủ đề và mục tiêu | Dương Việt Anh | Dương Việt Anh | 8 | 12 | 20 | 12,7 | 2,0 | O=8h: prompt nhận chủ đề/mục tiêu (3h), sinh gợi ý (3h), định dạng 6 thành phần (2h). M=12h thêm 2h điều chỉnh số gợi ý và 2h kiểm tra đầu ra mẫu. P=20h thêm 8h nếu gợi ý không bám mục tiêu hoặc phải sửa prompt/luồng AI nhiều vòng. | PM duyệt baseline ngày 17/12/2026 | [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) |
| `1.4.6` | Tích hợp thao tác xem, chỉnh sửa, lưu hoặc loại bỏ bản nháp | Nguyễn Lê Anh Vũ | Dương Việt Anh | 12 | 18 | 28 | 18,7 | 2,7 | O=12h: 4 thao tác CRUD (8h, khoảng 2h/thao tác) + đăng nhập demo/phân quyền (2h) + xác nhận rời trang (2h). M=18h thêm 3h nối UI/API và 3h kiểm tra quyền/lưu dữ liệu. P=28h thêm 10h nếu lỗi trạng thái đăng nhập, quyền truy cập hoặc mất dữ liệu cần sửa và thử lại. | PM duyệt baseline ngày 17/12/2026; Anh Vũ (R) xác nhận 17/12/2026 | [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) |
| `1.4.7` | Tích hợp dịch vụ AI an toàn và xử lý lỗi/giới hạn API | Dương Việt Anh | Dương Việt Anh | 10 | 16 | 26 | 16,7 | 2,7 | O=10h: cấu hình một API AI và bảo vệ khóa (3h), tích hợp luồng gọi (4h), xử lý timeout/khóa sai cơ bản (3h). M=16h thêm giới hạn lượt gọi/quota (3h) và thử 3 tình huống lỗi (3h). P=26h thêm 10h nếu quota, timeout hoặc thay đổi API buộc phải dùng mock/fallback và sửa tích hợp. | PM duyệt baseline ngày 17/12/2026 | [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) |
| `1.5.1` | Lập bộ kiểm thử cho ba luồng và các ca lỗi chính | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 6 | 9 | 14 | 9,3 | 1,3 | O=6h: tối thiểu 10 ca (3 luồng thành công + 7 ca lỗi E1–E4 và biến thể), khoảng 30 phút/ca để viết bước/kết quả mong đợi. M=9h thêm 2h bao phủ đầu vào biên và 1h review. P=14h thêm 5h nếu phải bổ sung ca do yêu cầu/luồng lỗi thay đổi. | PM duyệt baseline ngày 17/12/2026 | [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) |
| `1.5.2` | Thực thi kiểm thử chức năng và lưu kết quả có minh chứng | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 8 | 12 | 20 | 12,7 | 2,0 | O=8h: chạy 10 ca × khoảng 30 phút (5h) + lưu/chụp minh chứng 3h. M=12h thêm 1 vòng hồi quy 2h và tổng hợp lỗi 2h. P=20h thêm 2 vòng sửa-chạy lại (8h); không gồm giờ sửa mã của dev, tránh tính trùng. | PM duyệt baseline ngày 17/12/2026 | [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) |
| `1.5.3` | Đánh giá chất lượng, giới hạn AI và tổng hợp cải tiến | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 6 | 10 | 16 | 10,3 | 1,7 | O=6h: chấm đầu ra ba luồng theo bộ tiêu chí (khoảng 1h/luồng) + ghi hạn chế/cải tiến (3h). M=10h thêm 2h tổng hợp lỗi test và 2h đối chiếu phản hồi giáo viên nếu thu thập được. P=16h thêm 6h nếu cần chấm lại sau sửa hoặc thiếu phản hồi khảo sát; phản hồi giáo viên là giả định, không coi đã có. | PM duyệt baseline ngày 17/12/2026 | [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) |
| `1.5.4` | Hoàn thiện báo cáo, hướng dẫn, demo và bàn giao | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài | 16 | 22 | 34 | 23,0 | 3,0 | O=16h: tổng hợp báo cáo khoảng 8 trang (8h), hướng dẫn chạy (3h), slide khoảng 10 trang (3h), kịch bản/demo 2h. M=22h thêm 2h rà trích dẫn/định dạng, 2h đồng bộ nội dung và 2h diễn tập. P=34h thêm 12h cho 1 vòng sửa báo cáo/slide và một lần demo lỗi cần chuẩn bị lại; số trang dự kiến (Anh Vũ xác nhận ngày 17/12/2026). | PM duyệt baseline ngày 17/12/2026; Anh Vũ (R) xác nhận 17/12/2026 | [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) |

### 2.1. Cảnh báo các gói có độ bất định cao

Để ưu tiên rà soát, tạm gắn cờ gói có `sigma ≥ 2,0 giờ` hoặc khoảng `P − O ≥ 12 giờ`. Đây là ngưỡng sàng lọc đề xuất cho nhóm, không phải tiêu chuẩn thống kê bắt buộc; các R rà lại khi xác nhận O/M/P.

| WBS / Issue | sigma / P−O | Lý do cần theo dõi | Hành động giảm rủi ro đề xuất |
|---|---:|---|---|
| `1.1.7` / #8 | 2,3 / 14 giờ | 20h họp đã xác nhận; phần việc kế hoạch/backlog/rủi ro và số buổi xử lý rủi ro bổ sung còn cần R xác nhận | Đối chiếu lịch sử họp, tránh tính trùng phiên rà yêu cầu ở `1.2.3`; cập nhật O/M/P nếu 8 buổi đã gồm họp rủi ro. |
| `1.2.2` / #10 | 2,0 / 12 giờ | Khó tiếp cận giáo viên khảo sát | Đã khép lại: đủ mẫu tối thiểu 3 giáo viên ngày 15/12/2026, không cần phương án thay thế. |
| `1.4.1` / #17 | 2,0 / 12 giờ | Khác biệt môi trường phát triển giữa máy thành viên | Dựng khung và kiểm tra chạy sớm trên môi trường nhóm thống nhất. |
| `1.4.2` / #18 | 3,0 / 18 giờ | Nhiều form/trạng thái giao diện | Duyệt wireframe và làm luồng chính trước; chia sẻ component và rà theo mốc. |
| `1.4.3` / #19 | 2,3 / 14 giờ | Prompt/đầu ra AI có thể cần nhiều vòng chỉnh | Chốt tiêu chí đầu ra và thử prompt sớm trên dữ liệu giả lập. |
| `1.4.4` / #20 | 2,0 / 12 giờ | Tạo nội dung bài giảng phụ thuộc chất lượng luồng AI chung | Tái sử dụng khung đã kiểm chứng từ luồng đầu; lưu ca thử. |
| `1.4.5` / #21 | 2,0 / 12 giờ | Gợi ý hoạt động cần cấu trúc nội dung phù hợp | Chốt mẫu đầu ra và tiêu chí QA trước khi tích hợp. |
| `1.4.6` / #22 | 2,7 / 16 giờ | Tích hợp CRUD, đăng nhập và các luồng tạo bản nháp | Kiểm tra tích hợp theo từng thao tác; giữ người dự phòng review. |
| `1.4.7` / #23 | 2,7 / 16 giờ | API có thể timeout, hết quota hoặc lỗi cấu hình | Spike API sớm; kiểm thử timeout/quota và chuẩn bị mock/local fallback. |
| `1.5.2` / #26 | 2,0 / 12 giờ | Có thể phát sinh sửa lỗi và hồi quy sau test | Ưu tiên test case theo rủi ro; dành khoảng thời gian cho ít nhất một vòng hồi quy. |
| `1.5.4` / #28 | 3,0 / 18 giờ | Báo cáo, hướng dẫn, slide và demo cần đồng bộ | Chốt dàn ý sớm; khóa bản demo và dành thời gian diễn tập/bàn giao. |

## 3. Tổng hợp Bottom-Up

Độ lệch chuẩn của một nhóm gói tính theo `sigma_nhóm = √(Σ sigma²)` (giả định các gói độc lập).

| Hạng mục WBS cấp 2 | Số gói | Tổng E (giờ) | sigma nhóm |
|---|:-:|---:|---:|
| `1.1` – Khởi tạo và quản lý phạm vi | 7 | 82,3 | 3,7 |
| `1.2` – Nghiên cứu và đặc tả yêu cầu | 4 | 40,7 | 3,1 |
| `1.3` – Phân tích và thiết kế giải pháp | 4 | 40,2 | 3,0 |
| `1.4` – Xây dựng prototype Web tích hợp AI | 7 | 110,0 | 6,4 |
| `1.5` – Kiểm thử, đánh giá và bàn giao | 4 | 55,3 | 4,2 |
| **Tổng E dự án** | **26** | **328,5** | **9,5** |

| Chỉ tiêu | Giá trị | Phép tính |
|---|---:|---|
| Tổng E | 328,5 giờ | Cộng E chưa làm tròn của 26 gói; nếu cộng các E đã làm tròn 1 chữ số thập phân thì được 328,6 giờ, lệch 0,1 giờ do làm tròn; tăng 8,0h do bóc tách thêm đầu ra ở `1.1.7` |
| Dự phòng rủi ro **15%** (baseline được nhóm trưởng duyệt) | 49,3 giờ | 328,5 × 15% |
| **Tổng effort gồm dự phòng** | **377,8 giờ** | 328,5 + 49,3 |
| Khoảng tin cậy ~95% của tổng E (E ± 2·sigma) | 309,5 – 347,5 giờ | sigma tổng = 9,5 |

**Nhận xét:** Nhóm trưởng duyệt tổng E **328,5 giờ** trước dự phòng và dự phòng **15%** ngày 17/12/2026; tổng kế hoạch là **377,8 giờ**. Riêng `1.1.7` dùng O=28, M=32, P=42, gồm 20 person-hours họp và phần lập mốc/backlog/rủi ro. Đây là baseline kế hoạch được phê duyệt; thành viên cập nhật lại estimate nếu phát sinh bằng chứng làm thay đổi khối lượng hoặc giả định.

### 3.1. Tổng E theo người R (đầu vào cho tệp `03` – cân bằng nguồn lực)

E của gói có nhiều người tham gia được tính trọn cho người R. Vì effort đã gồm phần phối hợp/review của người khác, đây là **cận trên** của tải từng người.

| Thành viên | Gói WBS có tên ở cột R | Số gói | Tổng E (giờ) |
|---|---|:-:|---:|
| Nguyễn Thị Thu Hoài | `1.1.2`, `1.1.7` | 2 | 41,3 |
| Nguyễn Hải Nam | `1.1.3`, `1.2.1`, `1.2.2`, `1.2.3`, `1.2.4`, `1.3.1` | 6 | 57,2 (đã xác nhận) |
| Dương Việt Anh | `1.1.4`, `1.3.3`, `1.3.4`, `1.4.1`, `1.4.4`, `1.4.5`, `1.4.7` | 7 | 87,5 |
| Nguyễn Cẩm Vân | `1.1.5`, `1.5.1`, `1.5.2`, `1.5.3` | 4 | 40,5 |
| Nguyễn Lê Anh Vũ | `1.1.1`, `1.1.6`, `1.3.2`, `1.4.2`, `1.4.3`, `1.4.6`, `1.5.4` | 7 | 102,0 |
| **Tổng** |  | **26** | **328,5** |

> Demand phân theo người R cộng thành 328,5 giờ. Capacity **423,63 giờ** là kịch bản 12 tuần với Focus Factor 0,75, chưa được cả nhóm xác nhận; mức tải cá nhân không đều như bảng `03`. Không kết luận “không cần leveling” chỉ từ tổng Capacity. Phần hỗ trợ cụ thể đã được phân ở Task04 (64,55 giờ qua 12 gói, không làm tăng tổng E); giờ khả dụng từng người vẫn cần xác nhận.

### 3.2. Đối chiếu E với giờ thực tế các gói của Nguyễn Hải Nam

Giờ thực tế là số hồi cứu do Nam xác nhận ngày 17/12/2026, không có time log.

| WBS / Issue | E (giờ) | Thực tế (giờ) | Thực tế − E | Trạng thái |
|---|---:|---:|---:|---|
| `1.1.3` / #6 | 9,2 | 4 | −5,2 | Done |
| `1.2.1` / #9 | 9,3 | 4 | −5,3 | Done |
| `1.2.2` / #10 | 12,7 | 6 | −6,7 | Done |
| `1.2.3` / #11 | 12,3 | 5 | −7,3 | Done |
| `1.2.4` / #12 | 6,3 | 2 | −4,3 | Done |
| `1.3.1` / #13 | 7,3 | 3 | Chưa kết luận | In Review, dự kiến còn 2 giờ |
| **Tổng** | **57,2** | **24** |  |  |

Năm gói đã Done dùng 21 giờ, bằng khoảng 42% của tổng E 49,8 giờ. Nguyên nhân chính là có dùng công cụ AI hỗ trợ soạn thảo tài liệu, điều mà ước lượng ban đầu chưa tính đến. Không sửa O/M/P theo số thực tế, để giữ baseline làm mốc so sánh. Mức chênh này chỉ rút ra từ gói tài liệu, không dùng để giảm E của các gói lập trình `1.4.x`.

## 4. Rà soát sáu nhóm công việc ẩn theo hướng dẫn TH3

Không tạo WBS/Issue mới cho phần việc ẩn. Gắn chúng vào gói WBS hiện có nếu thuộc phạm vi; nếu một hoạt động không áp dụng với đề tài, ghi rõ lý do và ranh giới phạm vi. Dấu `[x]` cho biết đã có chỗ gắn vào WBS, không có nghĩa số giờ thành phần đã được R xác nhận.

| Nhóm công việc ẩn | Gói WBS nhận effort | Phần đã có trong cơ sở hiện tại | Bổ sung để giải trình O/M/P và tránh tính trùng |
|---|---|---|---|
| Họp định kỳ, cập nhật tiến độ và họp xử lý rủi ro | `1.1.7` | Hoài xác nhận 8 buổi × 0,5 giờ × 5 người = 20 person-hours; O/M đều gồm effort họp này và phần lập mốc, backlog, risk log. | Xác nhận 8 buổi có bao gồm họp xử lý rủi ro không. P hiện giả định thêm 2 buổi rủi ro (5 person-hours) và một vòng cập nhật kế hoạch (5h); nếu không phát sinh 2 buổi riêng, bỏ 5h này và tính lại P/E. Không cộng lại giờ họp vào WBS khác. |
| Thu thập, làm sạch và gán nhãn dữ liệu | `1.2.1`–`1.2.2` | Có 9 nguồn tài liệu; dự kiến khảo sát 3–5 giáo viên, tổng hợp và ẩn danh. | Bổ sung số nguồn/bản ghi, giờ tìm/đọc/làm sạch/ẩn danh và người thực hiện. Xác nhận gán nhãn dữ liệu có áp dụng không; nếu không, ghi rõ lý do theo phạm vi. Không tính lại phần thiết kế công cụ khảo sát đã hoàn thành. |
| Tích hợp các thành phần | `1.4.6`–`1.4.7` | Đã nêu ghép giao diện, backend, AI và CSDL. | R phân rã số điểm nối/luồng tích hợp, cấu hình môi trường, kiểm tra luồng đầu-cuối và xử lý lỗi. Ghi rõ sửa mã tích hợp ở `1.4.x`; test hồi quy ở `1.5.2`, tránh cộng giờ sửa lỗi ở cả hai nơi. |
| Kiểm thử, sửa lỗi và chỉnh sửa tài liệu | `1.5.1`–`1.5.2`; sửa mã tại WBS phát triển `1.4.x`; tài liệu tại `1.5.4` hoặc gói tài liệu tương ứng | Có tối thiểu 10 ca, 1–2 vòng hồi quy; sửa lỗi đang nêu chung trong P của `1.4.x`. | Nêu số ca × thời gian chạy/ghi minh chứng và số vòng test lại. Tách effort sửa mã khỏi chạy lại test. Ghi số vòng sửa tài liệu tại đúng gói; không tính cùng một vòng sửa trong P của nhiều gói. |
| Viết báo cáo NCKH | `1.5.4` | Có đầu ra báo cáo PDF. | R xác định các phần phải viết, hình/bảng/tài liệu tham khảo và số vòng rà soát; phân rã giờ soạn, kiểm tra trích dẫn, biên tập và xuất bản. Phân biệt giờ viết nội dung chuyên môn ở WBS khác với giờ tổng hợp báo cáo. |
| Chuẩn bị slide và kịch bản bảo vệ | `1.5.4` | Có slide và 1–2 lần diễn tập. | Bổ sung đầu ra kịch bản/thời lượng trình bày, số lượt diễn tập và thành viên tham gia; tính giờ chuẩn bị, rà slide và diễn tập. Không cộng phần sửa slide/báo cáo cùng một giờ ở cả hai đầu ra. |
| Rà soát/xác nhận ưu tiên yêu cầu (công việc phối hợp liên quan) | `1.2.3` | Dự kiến 1 buổi × khoảng 1 giờ × 4 người C. | Giữ riêng với họp định kỳ nếu là phiên chuyên môn khác; nếu đã nằm trong 8 buổi ở `1.1.7`, chuyển hoặc loại giờ trùng và ghi rõ cách tính. |

### 4.1. Cách cập nhật căn cứ từng dòng PERT

Người R bổ sung vào ô Basis of Estimates theo cấu trúc: `O = [các bước + giờ từng bước]; M = [các bước thông thường + review/phối hợp]; P = [M + rủi ro cụ thể và giờ phát sinh]`. Căn cứ phải khớp khối lượng đầu ra WBS và công việc ẩn ở bảng trên. Nếu chưa có số liệu, ghi thành phần cần R ước lượng thay vì tự gán giờ.

## 5. Đồng bộ dự kiến với GitHub Projects

> Estimate dùng baseline đã được nhóm trưởng duyệt. Start/Target Date lấy từ bảng Roadmap ở Task04 (`03_bieu_do_gantt_va_toi_uu_tien_do.md`, Mục 3). Theo checklist Task04 (S09), nhóm trưởng đã đối chiếu Project ngày 26/12/2026: đủ ngày cho 26 Issue và Estimate giữ theo PERT. Ngày của #1–#12 là lịch kế hoạch để trình bày, không phải ngày đóng Issue thực tế; ngày của #13–#28 là dự báo CPM.

| WBS | Issue | Estimate E (giờ) | Start Date | Target Date | Đã đối chiếu Issue ID? | Đã cập nhật Estimate lên Project? |
|---|---|---:|---|---|:-:|:-:|
| `1.1.1` | [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) | 3,2 | 23/11/2026 | 25/11/2026 | [x] | [x] |
| `1.1.2` | [#2](https://github.com/ThuHoai10/nhom08-66httt1/issues/2) | 8,3 | 26/11/2026 | 01/12/2026 | [x] | [x] |
| `1.1.3` | [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6) | 9,2 | 02/12/2026 | 07/12/2026 | [x] | [x] |
| `1.1.4` | [#5](https://github.com/ThuHoai10/nhom08-66httt1/issues/5) | 12,3 | 08/12/2026 | 15/12/2026 | [x] | [x] |
| `1.1.5` | [#3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3) | 8,2 | 16/12/2026 | 21/12/2026 | [x] | [x] |
| `1.1.6` | [#7](https://github.com/ThuHoai10/nhom08-66httt1/issues/7) | 8,2 | 22/12/2026 | 23/12/2026 | [x] | [x] |
| `1.1.7` | [#8](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) | 33,0 | 22/12/2026 | 23/12/2026 | [x] | [x] |
| `1.2.1` | [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9) | 9,3 | 08/12/2026 | 13/12/2026 | [x] | [x] |
| `1.2.2` | [#10](https://github.com/ThuHoai10/nhom08-66httt1/issues/10) | 12,7 | 02/12/2026 | 10/12/2026 | [x] | [x] |
| `1.2.3` | [#11](https://github.com/ThuHoai10/nhom08-66httt1/issues/11) | 12,3 | 14/12/2026 | 21/12/2026 | [x] | [x] |
| `1.2.4` | [#12](https://github.com/ThuHoai10/nhom08-66httt1/issues/12) | 6,3 | 22/12/2026 | 23/12/2026 | [x] | [x] |
| `1.3.1` | [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | 7,3 | 23/12/2026 | 24/12/2026 | [x] | [x] |
| `1.3.2` | [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | 12,3 | 25/12/2026 | 01/01/2027 | [x] | [x] |
| `1.3.3` | [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | 10,2 | 23/12/2026 | 29/12/2026 | [x] | [x] |
| `1.3.4` | [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | 10,3 | 30/12/2026 | 04/01/2027 | [x] | [x] |
| `1.4.1` | [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | 12,7 | 05/01/2027 | 17/01/2027 | [x] | [x] |
| `1.4.2` | [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | 21,0 | 18/01/2027 | 01/02/2027 | [x] | [x] |
| `1.4.3` | [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | 15,7 | 02/02/2027 | 13/02/2027 | [x] | [x] |
| `1.4.4` | [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | 12,7 | 02/02/2027 | 08/02/2027 | [x] | [x] |
| `1.4.5` | [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | 12,7 | 02/02/2027 | 08/02/2027 | [x] | [x] |
| `1.4.6` | [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | 18,7 | 14/02/2027 | 26/02/2027 | [x] | [x] |
| `1.4.7` | [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | 16,7 | 18/01/2027 | 27/01/2027 | [x] | [x] |
| `1.5.1` | [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | 9,3 | 16/02/2027 | 26/02/2027 | [x] | [x] |
| `1.5.2` | [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | 12,7 | 27/02/2027 | 09/03/2027 | [x] | [x] |
| `1.5.3` | [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | 10,3 | 10/03/2027 | 18/03/2027 | [x] | [x] |
| `1.5.4` | [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) | 23,0 | 02/03/2027 | 18/03/2027 | [x] | [x] |

### 5.1. Hai Issue chênh lệch so với 26 gói WBS

Đối chiếu 28 Issue với 26 mã WBS ngày 10/12/2026 cho thấy 2 Issue mang mã của **WBS phiên bản cũ**. Kiểm tra lại ngày 30/12/2026: #4 đã bị xóa khỏi kho, chỉ còn #25 đang mở.

| Issue | Tiêu đề | Lý do chênh | Đề xuất |
|---|---|---|---|
| [#4](https://github.com/ThuHoai10/nhom08-66httt1/issues/4) | [WBS 1.1.3] Theo dõi tiến độ và quản lý dự án | Mã `1.1.3` hiện là "Lập tuyên bố phạm vi…" (#6). Việc theo dõi tiến độ nay nằm trong `1.1.7` (#8) | Đã xóa khỏi kho; việc theo dõi tiến độ tính trong #8 |
| [#25](https://github.com/ThuHoai10/nhom08-66httt1/issues/25) | [WBS 1.6.2] Tổng hợp kết quả đánh giá | WBS hiện hành không còn hạng mục `1.6`. Nội dung nằm trong `1.5.3` (#27) | PM xem xét đóng hoặc gộp vào #27; **không** tính thành gói mới |

Hai Issue này không được cộng vào effort ở Mục 2–3.

## 6. Việc cần xác nhận

- [x] Nhóm trưởng duyệt baseline PERT 328,5 giờ ngày 17/12/2026. Người R cập nhật PM nếu có căn cứ thực tế làm thay đổi O/M/P; việc PM duyệt baseline không ghi thay thành xác nhận cá nhân của R.
- [x] Nhóm trưởng duyệt tỷ lệ dự phòng 15% ngày 17/12/2026; tổng dự phòng 49,3 giờ.
- [ ] Dương Việt Anh xác nhận O/M/P và Basis of Estimates cho các gói R phụ trách: `1.1.4`, `1.3.3`, `1.3.4`, `1.4.1`, `1.4.4`, `1.4.5`, `1.4.7`. Hiện các dòng này ghi PM duyệt baseline; chưa coi đó là xác nhận cá nhân của R.
- [x] Issue #4 (mã WBS cũ) đã được xóa khỏi kho.
- [ ] PM quyết định đóng hoặc gộp Issue #25 vào #27.
- [x] Estimate và Start/Target Date đã được nhóm trưởng đối chiếu trên Project ngày 26/12/2026 (Task04, checklist S09).

| Phiên bản | Ngày | Nội dung | Người thực hiện |
|---|---|---|---|
| v0.1 | 09/12/2026 | Khung mẫu theo WBS cũ | Nguyễn Hải Nam |
| v0.2 | 10/12/2026 | Đồng bộ 26 gói WBS mới và RACI; ghép Issue; điền PERT (gói của Nam: tự ước lượng; gói khác: đề xuất); tổng hợp bottom-up và dự phòng; chỉ ra 2 Issue chênh lệch | Nguyễn Hải Nam |
| v0.3 | 14/12/2026 | Cập nhật effort họp 1.1.7 theo xác nhận của R; tính lại E, sigma, tổng và dự phòng; các R khác vẫn chờ xác nhận | Nguyễn Thị Thu Hoài / Nguyễn Hải Nam |
| v0.4 | 16/12/2026 | Bóc tách cơ sở O/M/P bottom-up cho `1.1.2` và `1.1.7`; ghi rõ giả định/điểm cần R xác nhận; cập nhật tổng sơ bộ | Nguyễn Thị Thu Hoài |
| v0.5 | 17/12/2026 | Nhóm trưởng duyệt baseline tổng PERT 328,5 giờ, dự phòng 15% và tổng kế hoạch 377,8 giờ; đồng bộ ghi chú trạng thái phê duyệt | Nguyễn Thị Thu Hoài |
| v0.6 | 30/12/2026 | Rà soát lại: thêm đối chiếu E với giờ thực tế của Nam (Mục 3.2); điền Start/Target Date theo Task04; cập nhật kết quả khảo sát, trạng thái #4/#25; sửa bảng 3.1 bị ngắt dòng. Không đổi O/M/P và tổng E | Nguyễn Hải Nam |
