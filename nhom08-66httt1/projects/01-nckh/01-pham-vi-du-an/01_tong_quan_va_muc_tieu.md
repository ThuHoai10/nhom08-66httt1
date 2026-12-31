# 01. Tổng quan và mục tiêu dự án

## 1. Thông tin đề tài

- **Tên đề tài:** Nghiên cứu và xây dựng nền tảng Web tích hợp AI hỗ trợ giáo viên phổ thông soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn
- **Học phần:** Quản lý dự án công nghệ thông tin (QLDACNTT)
- **Nhóm thực hiện:** nhom08-66httt1
- **Đối tượng sử dụng chính:** Giáo viên ở các trường phổ thông
- **Loại sản phẩm dự kiến:** Nền tảng Web ở mức prototype phục vụ minh họa và đánh giá trong phạm vi đồ án

## 2. Bối cảnh và bài toán thực tiễn

Giáo viên phổ thông cần chuẩn bị nhiều loại học liệu và hoạt động chuyên môn, trong đó có kế hoạch bài dạy, nội dung bài giảng và các hoạt động tổ chức dạy học. Việc chuẩn bị cần bám sát mục tiêu bài học, môn học, khối lớp, đối tượng học sinh và điều kiện triển khai. Giáo viên cũng cần rà soát, điều chỉnh tài liệu để bảo đảm phù hợp với thực tế lớp học.

Quá trình này có thể đòi hỏi giáo viên tham khảo nhiều nguồn, sắp xếp thông tin và biên soạn lại nội dung cho từng mục đích. Công cụ AI tạo sinh có thể hỗ trợ tạo bản nháp hoặc gợi ý nội dung, nhưng kết quả có thể thiếu chính xác, chưa phù hợp với chương trình hoặc chưa đáp ứng yêu cầu sư phạm nếu thiếu ngữ cảnh và sự kiểm tra của giáo viên. Vì vậy, AI cần đóng vai trò hỗ trợ; giáo viên vẫn là người xem xét, chỉnh sửa và quyết định sử dụng nội dung.

> **Vấn đề cần xác minh trong giai đoạn nghiên cứu:** Mức độ tốn thời gian, khó khăn thường gặp, loại tài liệu cần ưu tiên và mức độ sẵn sàng sử dụng AI của giáo viên. Nhóm sẽ thu thập ý kiến người dùng mục tiêu và tài liệu tham khảo trước khi chốt yêu cầu; các nhận định trong phần bối cảnh này chưa phải kết quả khảo sát.

Từ bối cảnh trên, dự án tập trung vào bài toán: **làm thế nào xây dựng một nền tảng Web có thể giúp giáo viên tạo bản nháp kế hoạch bài dạy, nội dung bài giảng và hoạt động chuyên môn nhanh hơn, đồng thời cho phép họ kiểm tra và chỉnh sửa nội dung AI đề xuất trước khi sử dụng.**

## 3. Tổng quan giải pháp

Nhóm dự kiến nghiên cứu và xây dựng một prototype nền tảng Web cho phép giáo viên cung cấp ngữ cảnh như môn học, khối lớp, chủ đề, mục tiêu bài học và thời lượng. Dựa trên thông tin đó, nền tảng hỗ trợ tạo hoặc gợi ý:

1. Khung kế hoạch bài dạy gồm mục tiêu, nội dung, tiến trình và hoạt động học tập.
2. Dàn ý hoặc nội dung bản nháp cho bài giảng.
3. Ý tưởng hoạt động chuyên môn phù hợp với chủ đề và mục tiêu do giáo viên cung cấp.

Người dùng có thể xem lại, chỉnh sửa và sử dụng hoặc loại bỏ nội dung được đề xuất. Prototype cần thể hiện rõ nội dung do AI tạo chỉ là bản nháp tham khảo; giáo viên chịu trách nhiệm kiểm tra tính chính xác, sự phù hợp với chương trình và quyết định sử dụng. Nhóm sẽ xác định cách tích hợp AI, phạm vi dữ liệu, công nghệ và mức độ hoàn thiện trong tài liệu tuyên bố phạm vi ở tệp số 2.

Trong phạm vi đề tài học phần, sản phẩm hướng đến việc nghiên cứu nhu cầu, lập hồ sơ quản lý dự án và xây dựng prototype để minh họa các luồng chính. Dự án chưa mặc định là hệ thống hoàn chỉnh đã được triển khai tại trường học hoặc được cơ quan giáo dục thẩm định.

## 4. Mục tiêu dự án (SMART)

> **Trạng thái đã chốt (PM xác nhận 31/12/2026):** Các mục tiêu `OBJ-01` đến `OBJ-04` là mục tiêu chính thức của dự án; kết quả khảo sát và kiểm thử thực tế được ghi nhận tại các hồ sơ Task 02–04. Mốc bảo vệ cuối kỳ học phần dự kiến trong vòng 2 tuần sau Tết Dương 2027 (theo Milestone `M_FINAL`).

| Mã | Mục tiêu cụ thể (Specific / Relevant) | Chỉ số đo lường (Measurable) | Cách thực hiện và minh chứng (Achievable) | Thời hạn (Time-bound) |
|---|---|---|---|---|
| **OBJ-01** | Hoàn thiện hồ sơ xác định phạm vi dự án theo yêu cầu TASK01. | Có đủ 5 tài liệu `01`–`05`; WBS có 26 gói cấp cuối với mô tả/đầu ra kiểm tra được; RACI có đúng một A và ít nhất một R cho từng gói; mỗi thành viên có ít nhất 1 commit hợp lệ gắn `[task01]` trên nhánh nhóm. | Chia phần việc theo `danhsachnhom.md`; dùng từ điển WBS để kiểm tra đầu ra từng gói; rà soát chéo mục tiêu, phạm vi, deliverables, RACI và quy trình thay đổi. Minh chứng là các tệp trong thư mục dự án và lịch sử Git. | Trước hạn nộp TASK01 do giảng viên công bố. |
| **OBJ-02** | Xác định nhu cầu và yêu cầu ưu tiên của giáo viên phổ thông đối với việc soạn học liệu có AI hỗ trợ. | Tổng hợp tối thiểu 5 tài liệu tham khảo và ý kiến tối thiểu 3 giáo viên; lập danh sách yêu cầu chức năng/phi chức năng có mức ưu tiên. | Thành viên phụ trách thu thập nguồn, phỏng vấn ngắn hoặc bảng hỏi; lưu nguồn và phương pháp. Nếu không tiếp cận đủ người dùng, ghi rõ giới hạn và phương án thay thế được giảng viên chấp thuận. | Trước khi chốt yêu cầu và thiết kế prototype. |
| **OBJ-03** | Xây dựng prototype Web minh họa ba luồng hỗ trợ giáo viên tạo bản nháp. | Có 3 luồng: kế hoạch bài dạy, nội dung bài giảng và hoạt động chuyên môn; mỗi luồng có đầu vào, kết quả gợi ý và bước để giáo viên xem xét/chỉnh sửa. | Giới hạn giải pháp theo thời gian, nhân lực và công nghệ được nhóm xác nhận; có thể dùng dữ liệu minh họa. Minh chứng dự kiến là bản demo và hướng dẫn sử dụng. | Trước mốc demo/nghiệm thu cuối kỳ theo lịch học phần. |
| **OBJ-04** | Đánh giá prototype và hoàn thiện hồ sơ bàn giao. | Kiểm tra tối thiểu 10 tình huống; ghi đầu vào, kết quả mong đợi, kết quả thực tế và kết luận đạt/chưa đạt; tổng hợp giới hạn và đề xuất cải tiến. | QA/Risk điều phối kiểm thử, các thành viên rà soát chéo kết quả; lưu bộ test, báo cáo và tài liệu hướng dẫn/demo. | Sau khi có prototype và trước hạn nộp cuối kỳ. |

## 5. Sản phẩm cốt lõi dự kiến

Danh mục dưới đây là đầu ra dự kiến của dự án; mã và tiêu chí nghiệm thu chi tiết được quy định tại `02_tuyen_bo_pham_vi.md`.

1. **D1 – Hồ sơ xác định phạm vi:** bộ 5 tài liệu TASK01 và thông tin nhóm.
2. **D2 – Hồ sơ nghiên cứu và yêu cầu:** tài liệu tham khảo, kết quả tìm hiểu nhu cầu và danh sách yêu cầu ưu tiên.
3. **D3 – Hồ sơ quản lý dự án:** kế hoạch, phân công, tiến độ, rủi ro và biên bản/báo cáo theo yêu cầu học phần.
4. **D4 – Tài liệu thiết kế:** sơ đồ chức năng, luồng sử dụng, giao diện và kiến trúc dự kiến.
5. **D5 – Prototype nền tảng Web tích hợp AI:** minh họa ba luồng tạo bản nháp cho kế hoạch bài dạy, bài giảng và hoạt động chuyên môn; giáo viên xem và chỉnh sửa nội dung gợi ý.
6. **D6 – Tài liệu kiểm tra và đánh giá:** tình huống kiểm tra, kết quả, giới hạn AI và đề xuất cải tiến.
7. **D7 – Báo cáo, hướng dẫn và demo:** báo cáo tổng kết, hướng dẫn sử dụng/chạy prototype nếu có và nội dung trình bày.

## 6. Các bên liên quan chính (Stakeholders)

| Bên liên quan | Vai trò / mối quan tâm | Mức độ ảnh hưởng | Cách thức phối hợp |
|---|---|---|---|
| Giáo viên phổ thông | Người dùng mục tiêu; quan tâm tính hữu ích, dễ sử dụng, phù hợp môn học/khối lớp và khả năng chỉnh sửa nội dung AI gợi ý. | Cao đối với yêu cầu và đánh giá tính phù hợp của giải pháp. | Phỏng vấn/bảng hỏi nếu tiếp cận được; góp ý prototype và tình huống sử dụng. |
| Học sinh phổ thông | Đối tượng gián tiếp chịu ảnh hưởng bởi học liệu và hoạt động do giáo viên chuẩn bị. | Gián tiếp; chất lượng và sự phù hợp của nội dung có thể ảnh hưởng trải nghiệm học tập. | Xem xét nhu cầu và quyền lợi của học sinh khi phân tích yêu cầu; không mặc định thu thập dữ liệu cá nhân học sinh. |
| Nhóm dự án (5 thành viên) | Tổ chức nghiên cứu, quản lý phạm vi, lập kế hoạch, xây dựng prototype, kiểm tra và hoàn thiện hồ sơ. | Cao; trực tiếp quyết định và thực hiện công việc trong phạm vi được giao. | Phân công theo `danhsachnhom.md`, cập nhật tiến độ, rà soát chéo tài liệu và quản lý thay đổi. |
| Giảng viên hướng dẫn | Định hướng học thuật, làm rõ yêu cầu học phần, góp ý và đánh giá kết quả. | Cao; xác nhận yêu cầu và nghiệm thu theo quy định học phần. | Xin hướng dẫn tại các mốc cần chốt đề tài, phạm vi, sản phẩm và tiêu chí nghiệm thu. |
| Trường học / tổ chuyên môn | Bối cảnh triển khai tiềm năng; quan tâm sự phù hợp với kế hoạch chuyên môn, điều kiện sử dụng và quy trình hiện có. | Trung bình đến cao tùy khả năng tham gia và phạm vi thử nghiệm. | Thu thập yêu cầu hoặc phản hồi thông qua giáo viên/đại diện nếu được cho phép. |
| Nhà cung cấp dịch vụ AI (nếu sử dụng) | Cung cấp mô hình hoặc API; có thể đặt giới hạn về chi phí, dữ liệu, quyền truy cập và điều khoản sử dụng. | Trung bình; ảnh hưởng lựa chọn kỹ thuật và khả năng demo. | Nhóm kiểm tra tài liệu dịch vụ, giới hạn sử dụng và không đưa khóa API/thông tin bí mật vào kho mã nguồn. |

## 7. Nguyên tắc và giới hạn cần lưu ý

- AI tạo nội dung tham khảo; không thay thế chuyên môn, trách nhiệm biên soạn và quyết định của giáo viên.
- Nội dung do AI đề xuất cần được giáo viên kiểm tra về độ chính xác, tính phù hợp với chương trình, môn học, khối lớp và bối cảnh lớp học.
- Không coi các chỉ số SMART đề xuất hoặc nhận định về khó khăn của giáo viên là kết quả thực tế trước khi nhóm thu thập và ghi nhận bằng chứng.
- Prototype phục vụ mục tiêu học tập và minh họa trong phạm vi được duyệt; không cam kết triển khai diện rộng, tích hợp với hệ thống trường học hoặc đáp ứng mọi yêu cầu chuyên môn nếu các nội dung đó chưa được xác nhận trong tuyên bố phạm vi.
