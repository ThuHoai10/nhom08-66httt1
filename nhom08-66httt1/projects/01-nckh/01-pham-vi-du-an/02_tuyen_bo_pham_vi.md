# 02. Tuyên bố phạm vi dự án

**Tên dự án:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn.

**Người phụ trách:** Nguyễn Hải Nam – Thành viên (BA)

> **Trạng thái:** Đây là baseline phạm vi dự kiến để lập kế hoạch TASK01; các mục tiêu sản phẩm, công nghệ và tiêu chí cần được nhóm xác nhận theo nguồn lực và lịch học phần. Nội dung mô tả prototype là kế hoạch, không khẳng định sản phẩm đã được triển khai.

## 1. Mô tả phạm vi

Dự án thực hiện trọn vòng đời một dự án CNTT ở quy mô học phần: nghiên cứu nhu cầu của giáo viên phổ thông, phân tích yêu cầu, lập hồ sơ quản lý dự án, thiết kế và xây dựng **prototype nền tảng Web tích hợp AI**, kiểm tra và đánh giá kết quả, sau đó tổng kết bằng báo cáo và buổi demo.

Prototype cho phép giáo viên nhập ngữ cảnh (môn học, khối lớp, chủ đề, mục tiêu bài học, thời lượng) và nhận **bản nháp** do AI gợi ý cho ba nhóm nội dung:

1. Kế hoạch bài dạy (mục tiêu, nội dung, tiến trình, hoạt động học tập).
2. Dàn ý / nội dung bài giảng.
3. Ý tưởng hoạt động chuyên môn.

Giáo viên xem lại, chỉnh sửa, lưu hoặc loại bỏ bản nháp. Nội dung AI tạo ra luôn được ghi rõ là tài liệu tham khảo; giáo viên chịu trách nhiệm kiểm tra và quyết định sử dụng.

**Mức độ cam kết:** nhóm cam kết bàn giao một prototype chạy được trên môi trường cục bộ (local) hoặc môi trường demo, dùng dữ liệu minh họa, phục vụ trình bày và đánh giá trong học phần. Nhóm **không** cam kết một hệ thống hoàn chỉnh, vận hành thực tế tại trường học.

## 2. Sản phẩm bàn giao và tiêu chí nghiệm thu

| Mã | Sản phẩm bàn giao (Deliverable) | Mô tả | Tiêu chí nghiệm thu (Acceptance Criteria) |
|---|---|---|---|
| D1 | Hồ sơ xác định phạm vi | Bộ tài liệu Task 01 trong `projects/01-nckh/01-pham-vi-du-an/`: tổng quan và mục tiêu, tuyên bố phạm vi, WBS và từ điển WBS, ma trận RACI, quy trình kiểm soát thay đổi phạm vi; `danhsachnhom.md` đầy đủ. | Có đủ 5 tệp đúng đường dẫn; không còn nội dung giữ chỗ `[...]`; WBS có 3 cấp và 26 gói cuối, mỗi gói có mô tả/đầu ra kiểm tra được; RACI ánh xạ đủ 5 thành viên, mỗi gói có ít nhất một R và đúng một A; 100% thành viên có ít nhất 1 commit `[task01]` hợp lệ trên nhánh `nhom08-66httt1`. |
| D2 | Hồ sơ nghiên cứu và yêu cầu | Tổng hợp tài liệu tham khảo, kết quả phỏng vấn/khảo sát giáo viên, danh sách yêu cầu chức năng và phi chức năng có mức ưu tiên. | Tối thiểu 5 tài liệu tham khảo có ghi nguồn; ý kiến của tối thiểu 3 giáo viên phổ thông (hoặc phương án thay thế được giảng viên chấp thuận, có ghi rõ giới hạn); mỗi yêu cầu có mã, mô tả và mức ưu tiên. |
| D3 | Hồ sơ quản lý dự án | Kế hoạch tiến độ, phân công, sổ đăng ký rủi ro, biên bản họp/báo cáo tiến độ, lưu trong `docs/`. | Tài liệu đặt đúng thư mục `docs/01_project_charter/`, `docs/02_ke_hoach/`, `docs/03_giam_sat_rui_ro/`; kế hoạch tiến độ khớp với WBS; được nhóm trưởng rà soát trước khi nộp. |
| D4 | Tài liệu thiết kế | Sơ đồ chức năng, luồng sử dụng, thiết kế giao diện (wireframe/mockup) và kiến trúc tổng thể. | Thể hiện đủ 3 luồng nghiệp vụ chính; kiến trúc nêu rõ frontend, backend, cơ sở dữ liệu và điểm tích hợp AI; được Tech Lead xác nhận trước khi lập trình. |
| D5 | Prototype nền tảng Web tích hợp AI | Mã nguồn trong `src/` (frontend, backend, database) với 3 luồng: soạn kế hoạch bài dạy, soạn nội dung bài giảng, gợi ý hoạt động chuyên môn. | Chạy được theo hướng dẫn trong README; với mỗi luồng: nhập ngữ cảnh → nhận bản nháp AI → xem, chỉnh sửa và lưu/loại bỏ được; giao diện có ghi chú "nội dung AI chỉ mang tính tham khảo"; không commit API key, mật khẩu, tệp `.env`. |
| D6 | Tài liệu kiểm tra và đánh giá | Bộ tình huống kiểm tra, kết quả kiểm tra, danh sách lỗi/giới hạn của gợi ý AI và đề xuất cải tiến. | Tối thiểu 10 tình huống kiểm tra, mỗi tình huống có đầu vào, kết quả mong đợi, kết quả thực tế và kết luận đạt/chưa đạt; các lỗi nghiêm trọng đã được xử lý hoặc ghi nhận rõ lý do chưa xử lý. |
| D7 | Báo cáo tổng kết, hướng dẫn và demo | Báo cáo đồ án (`docs/baocao_doan.pdf`), slide trình bày, hướng dẫn cài đặt/chạy prototype. | Báo cáo trình bày đủ quá trình, kết quả, giới hạn và công nghệ sử dụng; demo trực tiếp được 3 luồng chính; nộp đúng hạn giảng viên công bố. |

## 3. Trong phạm vi (In-Scope)

**Nghiên cứu và phân tích**
- Tìm hiểu tài liệu về soạn kế hoạch bài dạy, các công cụ hỗ trợ giáo viên và ứng dụng AI tạo sinh trong giáo dục.
- Phỏng vấn ngắn hoặc khảo sát bằng bảng hỏi một nhóm nhỏ giáo viên phổ thông về khó khăn, nhu cầu và mức độ sẵn sàng sử dụng AI.
- Phân tích và ưu tiên yêu cầu chức năng, phi chức năng cho prototype.

**Chức năng prototype**
- Nhập ngữ cảnh soạn bài: môn học, khối lớp, chủ đề/bài học, mục tiêu, thời lượng, ghi chú về đối tượng học sinh.
- AI gợi ý bản nháp kế hoạch bài dạy theo cấu trúc mục tiêu – nội dung – tiến trình – hoạt động.
- AI gợi ý dàn ý/nội dung bài giảng.
- AI gợi ý ý tưởng hoạt động chuyên môn theo chủ đề và mục tiêu.
- Xem, chỉnh sửa, lưu, xem lại và xóa bản nháp; tạo lại gợi ý khi chưa phù hợp.
- Đăng nhập đơn giản để tách dữ liệu của từng tài khoản giáo viên demo.
- Hiển thị cảnh báo rằng nội dung do AI tạo cần được giáo viên kiểm tra.

**Tích hợp AI**
- Gọi API của **một** nhà cung cấp mô hình AI do nhóm thống nhất, thông qua backend; khóa API cấu hình ở môi trường cục bộ.
- Thiết kế mẫu câu lệnh (prompt) cho từng loại nội dung, có đưa ngữ cảnh giáo viên nhập vào.

**Quản lý dự án, kiểm tra và tài liệu**
- Lập và cập nhật các tài liệu quản lý dự án D1, D3; quản lý thay đổi phạm vi theo `05_kiem_soat_thay_doi_pham_vi.md`.
- Kiểm tra chức năng và đánh giá chất lượng đầu ra AI theo bộ tình huống của nhóm (D6).
- Viết báo cáo, hướng dẫn chạy và chuẩn bị demo (D7).

## 4. Ngoài phạm vi (Out-of-Scope)

- Triển khai chính thức, thương mại hóa hoặc vận hành diện rộng tại trường học/sở giáo dục; cam kết thời gian hoạt động liên tục (uptime) và hỗ trợ người dùng thật.
- Huấn luyện (train) hoặc tinh chỉnh (fine-tune) mô hình AI riêng; xây dựng kho dữ liệu chương trình giáo dục đầy đủ để AI tra cứu.
- Thẩm định chuyên môn sư phạm hoặc bảo đảm nội dung AI tạo ra đúng hoàn toàn với chương trình giáo dục phổ thông.
- Tích hợp với hệ thống quản lý trường học, sổ điểm điện tử, hệ thống quản lý học tập (LMS) hoặc tài khoản của Bộ/Sở giáo dục.
- Thu thập, lưu trữ hoặc xử lý dữ liệu cá nhân của học sinh.
- Ứng dụng di động (Android/iOS) riêng; chỉ hỗ trợ trình duyệt Web trên máy tính. Từ "responsive" ở gói `1.3.2` được hiểu là giao diện co giãn theo các độ rộng màn hình máy tính từ 1280px (`NFR-USE-01`), không cam kết tối ưu cho điện thoại.
- Chức năng cộng tác thời gian thực (nhiều giáo viên cùng sửa), chia sẻ cộng đồng, chấm điểm hay quản lý lớp học.
- Xuất bản bài giảng dạng slide/video hoàn chỉnh; tạo hình ảnh, âm thanh bằng AI.
- Phân quyền nhiều vai trò phức tạp (quản trị trường, tổ trưởng, hiệu trưởng...), thanh toán, gói dịch vụ trả phí.
- Kiểm thử hiệu năng tải lớn và kiểm thử bảo mật chuyên sâu (pentest).

Mọi yêu cầu thuộc danh sách trên chỉ được đưa vào dự án thông qua quy trình yêu cầu thay đổi (Change Request) đã được phê duyệt.

## 5. Giả định (Assumptions)

- Nhóm tiếp cận được tối thiểu 3 giáo viên phổ thông (qua người quen, trường cũ hoặc giảng viên giới thiệu) để phỏng vấn/khảo sát và góp ý prototype. *Cập nhật 15/12/2026: phần khảo sát đã có trả lời của 3 giáo viên (`05_khao_sat_giao_vien.md`); phần góp ý prototype vẫn là giả định.*
- Có ít nhất một dịch vụ AI có API dùng được bằng gói miễn phí hoặc chi phí thấp, đủ cho phát triển và demo; dịch vụ ổn định trong thời gian học phần.
- Các mẫu nội dung (môn học, chủ đề, ví dụ kế hoạch bài dạy) dùng để demo là dữ liệu minh họa do nhóm tự xây dựng hoặc lấy từ nguồn công khai, được phép sử dụng.
- 5 thành viên duy trì tham gia đầy đủ đến hết học phần; mức thời gian lập kế hoạch là 8–11,34 giờ rảnh/tuần tùy người theo Task03 (`01_co_cau_va_nang_luc_nguon_luc.md`, thay cho mức 6–8 giờ/tuần ước lượng ban đầu). Đây là giả định kế hoạch, chưa được cả nhóm xác nhận.
- Các thành viên có máy tính cá nhân cài được Node.js, Python, PostgreSQL và có tài khoản GitHub.
- Giảng viên chấp nhận sản phẩm ở mức prototype minh họa, không yêu cầu triển khai thực tế.
- Bộ công nghệ trong `danhsachnhom.md` (React + TypeScript + Vite, FastAPI, PostgreSQL) hiện là phương án đề xuất; Tech Lead và nhóm cần xác nhận phiên bản/công nghệ trước khi triển khai. Không xem công nghệ đề xuất là cam kết nếu chưa được thống nhất.

## 6. Ràng buộc (Constraints)

- **Thời gian:** Dự án thực hiện trong khuôn khổ một học kỳ của học phần QLDACNTT; các mốc nộp từng nhiệm vụ và hạn nộp đồ án cuối kỳ theo lịch giảng viên công bố. Không gia hạn ngoài lịch học phần. Lịch kế hoạch hiện hành ở Task04 là 23/12/2026–23/03/2027, dự báo xong 18/03/2027; hạn nộp hồ sơ và bảo vệ vẫn theo thông báo của giảng viên.
- **Nhân lực:** Nhóm gồm 5 thành viên (1 PM, 1 BA, 1 Tech Lead, 1 QA/Risk, 1 Dev/Docs); phân công theo tài liệu `danhsachnhom.md`. Thành viên đồng thời học các học phần khác nên thời gian dành cho dự án có hạn.
- **Công nghệ:** Frontend dự kiến React + TypeScript + Vite; backend dự kiến Python 3.12+ với FastAPI; cơ sở dữ liệu dự kiến PostgreSQL 16+; AI dự kiến tích hợp qua API bên ngoài. Các lựa chọn và phiên bản phải được Tech Lead/nhóm xác nhận trước khi triển khai. Quản lý mã nguồn bằng Git/GitHub trên nhánh `nhom08-66httt1` của kho Fork. Không commit API key, mật khẩu, tệp `.env` và tệp rác; chỉ thao tác trong thư mục `nhom08-66httt1/`.
- **Ngân sách:** Không có ngân sách chính thức; ưu tiên công cụ miễn phí, gói miễn phí của dịch vụ AI. Chi phí phát sinh (nếu có) phải được cả nhóm thống nhất trước.
- **Dữ liệu và pháp lý:** Không thu thập dữ liệu cá nhân học sinh; thông tin giáo viên tham gia khảo sát chỉ dùng cho mục đích học tập và được ẩn danh khi báo cáo. Tuân thủ điều khoản sử dụng của nhà cung cấp AI.
- **Chất lượng:** Chất lượng gợi ý phụ thuộc vào mô hình AI bên ngoài; nhóm chỉ kiểm soát được thông qua thiết kế prompt và bước kiểm tra, chỉnh sửa của giáo viên.


## 7. Truy vết mục tiêu, sản phẩm bàn giao và WBS

Bảng dưới đây nối mục tiêu SMART tại `01`, sản phẩm bàn giao tại Mục 2 và các gói công việc tại `03`. Mã WBS được dùng để lập kế hoạch; tiêu chí ở cột cuối là điều kiện nghiệm thu dự kiến, không phải tuyên bố đã hoàn thành.

| Mục tiêu (`01`) | Deliverable | Gói WBS liên quan (`03`) | Điều kiện nghiệm thu trọng tâm |
|---|---|---|---|
| **OBJ-01** | **D1 – Hồ sơ xác định phạm vi** | `1.1.1`–`1.1.6` | Đủ 5 tài liệu Task01; mục tiêu, scope, WBS, RACI và CR nhất quán; mã gói có đầu ra kiểm tra được. |
| **OBJ-02** | **D2 – Hồ sơ nghiên cứu và yêu cầu** | `1.2.1`–`1.2.4` | Có nguồn, phương pháp/giới hạn khảo sát và yêu cầu có mã, truy vết, mức ưu tiên do nhóm xác nhận. |
| **OBJ-03** | **D4 – Tài liệu thiết kế; D5 – Prototype** | `1.3.1`–`1.3.4`, `1.4.1`–`1.4.7` | Ba luồng có đầu vào/đầu ra; prototype cho phép giáo viên rà soát/chỉnh sửa; kiến trúc và công nghệ được ghi đúng trạng thái xác nhận. |
| **OBJ-04** | **D6 – Kiểm tra/đánh giá; D7 – Báo cáo/hướng dẫn/demo** | `1.5.1`–`1.5.4` | Tối thiểu 10 tình huống có kết quả thực tế; giới hạn AI và minh chứng được nêu; báo cáo/demo khớp sản phẩm. |
| **OBJ-01, OBJ-04** | **D3 – Hồ sơ quản lý dự án** | `1.1.7`, `1.5.4` | Kế hoạch, mốc, phân công và rủi ro khớp WBS; chỉ điền ngày/ước lượng sau khi nhóm xác nhận. |

**Thứ tự ưu tiên thực hiện:** trước hết hoàn thiện hồ sơ TASK01 và xác minh nhu cầu/yêu cầu; tiếp theo thiết kế và xây dựng ba luồng cốt lõi; sau đó kiểm thử, tổng hợp giới hạn và bàn giao. Mọi phần mở rộng ngoài phạm vi đã duyệt cần có Change Request trước khi đưa vào kế hoạch.
