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

## 4. Mục tiêu SMART

> Các chỉ số dưới đây là **mục tiêu kế hoạch đề xuất** để nhóm có cơ sở lập phạm vi và WBS. Nhóm cần xác nhận khả năng tiếp cận giáo viên, thời gian học phần và nguồn lực trước khi chốt các chỉ số này. Thời hạn cụ thể được tính theo lịch và hạn nộp do giảng viên công bố.

| Mục tiêu | Cụ thể (Specific) | Đo lường (Measurable) | Khả thi (Achievable) | Liên quan (Relevant) | Thời hạn (Time-bound) |
|---|---|---|---|---|---|
| **1. Xác định nhu cầu và yêu cầu người dùng** | Tìm hiểu cách giáo viên chuẩn bị kế hoạch bài dạy, bài giảng và hoạt động chuyên môn; xác định người dùng, khó khăn, nhu cầu và yêu cầu ưu tiên cho prototype. | Tổng hợp tối thiểu 5 tài liệu tham khảo phù hợp và ý kiến của tối thiểu 3 giáo viên phổ thông; lập danh sách yêu cầu chức năng và phi chức năng có mức ưu tiên. Nếu không tiếp cận đủ giáo viên, nhóm ghi rõ giới hạn và phương pháp thay thế được giảng viên chấp thuận. | Chia việc tìm tài liệu, chuẩn bị câu hỏi và tổng hợp kết quả cho 5 thành viên; sử dụng phỏng vấn ngắn hoặc bảng hỏi phù hợp điều kiện tiếp cận. | Bảo đảm giải pháp xuất phát từ nhu cầu thực tế thay vì chỉ dựa trên giả định của nhóm. | Hoàn thành trước khi nhóm chốt tuyên bố phạm vi và thiết kế prototype. |
| **2. Xây dựng prototype nền tảng Web tích hợp AI** | Xây dựng luồng Web minh họa việc nhập ngữ cảnh và nhận gợi ý cho kế hoạch bài dạy, bài giảng và hoạt động chuyên môn, kèm khả năng xem và chỉnh sửa bản nháp. | Prototype thể hiện được tối thiểu 3 luồng nghiệp vụ chính nêu trên; mỗi luồng có đầu vào, kết quả đầu ra và bước để giáo viên xem xét/chỉnh sửa. | Giới hạn ở prototype phù hợp năng lực, thời gian và công nghệ của nhóm; có thể dùng dữ liệu minh họa và dịch vụ AI phù hợp nếu được nhóm thống nhất. | Trực tiếp hiện thực hóa mục tiêu hỗ trợ giáo viên bằng nền tảng Web và AI. | Hoàn thành bản demo trước hạn nghiệm thu/nộp đồ án theo lịch học phần. |
| **3. Kiểm tra prototype và hoàn thiện hồ sơ dự án** | Đánh giá các luồng chính, ghi nhận vấn đề và hoàn thiện tài liệu quản lý dự án cùng báo cáo. | Kiểm tra tối thiểu 10 tình huống đầu vào/đầu ra; ghi nhận kết quả đạt/chưa đạt và vấn đề phát hiện; hoàn thành các tài liệu và báo cáo được yêu cầu trong phạm vi đã duyệt. | Nhóm phân công kiểm tra chéo giữa các thành viên; dùng bộ tình huống kiểm tra do nhóm xây dựng và phản hồi người dùng nếu có thể tiếp cận. | Giúp nhóm phát hiện lỗi, giới hạn của gợi ý AI và chứng minh kết quả dự án bằng hồ sơ, tiêu chí rõ ràng. | Hoàn thành sau khi có prototype và trước hạn nộp cuối cùng của học phần. |

## 5. Sản phẩm cốt lõi dự kiến

1. **Hồ sơ nghiên cứu và xác định yêu cầu:** tổng hợp bối cảnh, bài toán, nhóm người dùng, nhu cầu và yêu cầu ưu tiên; nguồn tham khảo và kết quả thu thập ý kiến được ghi rõ.
2. **Hồ sơ quản lý dự án:** Project Charter/tổng quan và mục tiêu, tuyên bố phạm vi, WBS, từ điển WBS, ma trận RACI, quy trình kiểm soát phạm vi và thay đổi; các kế hoạch khác theo yêu cầu học phần.
3. **Prototype nền tảng Web tích hợp AI:** minh họa các luồng hỗ trợ tạo bản nháp kế hoạch bài dạy, bài giảng và hoạt động chuyên môn; cho phép giáo viên xem và chỉnh sửa nội dung được đề xuất.
4. **Tài liệu kiểm tra và đánh giá:** bộ tình huống kiểm tra, kết quả, vấn đề/giới hạn đã ghi nhận và đề xuất cải tiến.
5. **Báo cáo tổng kết và hướng dẫn demo:** mô tả quá trình thực hiện, kết quả, giới hạn, công nghệ sử dụng và cách xem hoặc chạy prototype (nếu có).

Danh sách trên là sản phẩm dự kiến; tiêu chí nghiệm thu chính thức và nội dung trong/ngoài phạm vi sẽ được xác định tại `02_tuyen_bo_pham_vi.md`.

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
