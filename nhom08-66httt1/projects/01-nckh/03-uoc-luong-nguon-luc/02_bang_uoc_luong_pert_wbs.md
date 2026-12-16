# 02. Bảng ước lượng PERT theo WBS cấp 3

- **Người phụ trách tệp:** Nguyễn Hải Nam (BA)
- **Căn cứ WBS:** `01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md` (26 gói cấp cuối); **R/A:** `04_raci_va_kiem_soat_pham_vi.md`; **Issue:** GitHub Issues #1–#28
- **Phiên bản:** v0.3 – 14/12/2026

> **Trạng thái số liệu:** Các gói có R là Nguyễn Hải Nam do Nam tự ước lượng (cột "Người ước lượng") và **đã được Nam xác nhận giữ nguyên ngày 15/12/2026** (tổng E 57,2 giờ). Các gói còn lại là **đề xuất của BA** dựa trên khối lượng đầu ra trong từ điển WBS, và **chờ người R xác nhận hoặc sửa**. Theo hướng dẫn, mỗi người R chịu trách nhiệm số liệu gói của mình. Khi sửa O/M/P, cập nhật lại E, sigma và các dòng tổng ở Mục 3.

## 1. Hướng dẫn điền

- Ước lượng **person-hours** cho toàn bộ effort thực tế của gói, gồm người thực hiện và phần phối hợp/review; không đếm trùng giờ giữa các thành viên.
- Điền ba điểm: `O` (thuận lợi), `M` (khả dĩ nhất), `P` (có trở ngại), bảo đảm `O ≤ M ≤ P`.
- Áp dụng Bottom-Up cho từng gói WBS cấp 3: phân rã đầu việc thành các bước/đầu ra nhỏ, ước lượng person-hours từng bước rồi cộng lại thành O, M và P của gói. Cộng E của các gói lên WBS cấp 2 và toàn dự án.
- Với mỗi gói, giải trình riêng ba kịch bản: **O** cộng giờ các bước khi điều kiện thuận lợi; **M** cộng giờ theo cách làm thông thường, gồm rà soát và phối hợp dự kiến; **P** cộng thêm thời gian cho rủi ro cụ thể như liên hệ trễ, lỗi tích hợp hoặc vòng sửa. Không dùng một câu mô tả chung để thay cho căn cứ của cả ba số.
- Tính `E = (O + 4 × M + P) / 6`; `sigma = (P − O) / 6`. Ghi Basis of Estimates bằng khối lượng/đầu ra, giả định về giờ cho từng bước và rủi ro tạo ra chênh lệch O–M–P. Không có căn cứ cho một thành phần thì ghi **chờ R xác nhận/ước lượng**, không suy diễn giờ.
- Không cộng cùng một person-hour vào nhiều gói: phân biệt người viết mã sửa lỗi với người chạy lại test; phân biệt phần họp với phần chuẩn bị/theo dõi; ghi rõ ở dòng nào nhận effort của từng việc ẩn trong Mục 4.
- Gói đã hoàn thành (`1.1.1`, `1.1.2`) và gói đã có đầu ra được ghi **PERT hồi cứu**: ước lượng lại dựa trên đầu ra thực tế, vì nhóm không có nhật ký giờ (time log).
- Mỗi mã WBS cấp 3 ghép với đúng một GitHub Issue (đã đối chiếu tiêu đề `[WBS x.x.x]` ngày 10/12/2026).

> **Mức hoàn thiện cơ sở hiện tại:** Bảng đã nêu đầu ra/khối lượng và một số rủi ro cho 26 gói, nhưng phần lớn dòng chưa tách giờ thành phần để chứng minh riêng O/M/P. Các giờ đang ghi là số sơ bộ của BA hoặc R đã xác nhận một phần, chưa phải baseline cuối. Mỗi R cần bổ sung phép phân rã công việc và xác nhận hoặc sửa ba điểm trước khi dùng làm cam kết.

## 2. Bảng PERT cho toàn bộ WBS cấp 3

| WBS | Công việc | R (RACI) | A | O (giờ) | M (giờ) | P (giờ) | E (giờ) | sigma | Basis of Estimates / rủi ro | Người ước lượng | GitHub Issue |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|
| `1.1.1` | Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài | 2 | 3 | 5 | 3,2 | 0,5 | Hồi cứu: đã Done. Fork/nhánh, `danhsachnhom.md`, quy ước commit. Rủi ro thấp. | Đề xuất – chờ Anh Vũ xác nhận | [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) |
| `1.1.2` | Chốt bối cảnh, mục tiêu SMART và các bên liên quan | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | 6 | 8 | 12 | 8,3 | 1,0 | **PERT hồi cứu, chưa có time log.** O=6h: đọc đề tài/lập dàn ý 1h + viết bối cảnh/vấn đề 2h + lập 3 mục tiêu SMART 1h + xác định 6 stakeholder 1h + ghép và soát tệp 1h. M=8h: O 6h + 2h rà tính nhất quán giữa vấn đề–mục tiêu–đối tượng và thực hiện 2 lượt chỉnh sửa thông thường (1h/lượt). P=12h: M 8h + tối đa 4h viết lại mục tiêu/đối tượng nếu khảo sát hoặc phạm vi đề tài làm thay đổi giả định. Cơ sở khối lượng: tệp `01_tong_quan_va_muc_tieu.md` có 7 mục, 3 mục tiêu SMART, 6 stakeholder, 2 lượt sửa; không quy đổi thành “kinh nghiệm chuyên sâu”, vì nhóm mới có kỹ năng cơ bản. | Đề xuất hồi cứu – chờ Hoài xác nhận | [#2](https://github.com/ThuHoai10/nhom08-66httt1/issues/2) |
| `1.1.3` | Lập tuyên bố phạm vi ba luồng AI và tiêu chí nghiệm thu | Nguyễn Hải Nam | Nguyễn Thị Thu Hoài | 6 | 9 | 13 | 9,2 | 1,2 | Hồi cứu: `02_tuyen_bo_pham_vi.md` gồm 7 deliverable có tiêu chí, In/Out-Scope, giả định, ràng buộc, bảng truy vết; tính cả phần PM rà soát và chỉnh sửa. | Nguyễn Hải Nam ước lượng | [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6) |
| `1.1.4` | Phân rã WBS ba cấp và lập từ điển cho 26 gói công việc | Dương Việt Anh | Dương Việt Anh | 8 | 12 | 18 | 12,3 | 1,7 | 26 gói, mỗi gói có mô tả/đầu ra/deliverable; đã phải phân rã lại 1 lần (rủi ro làm lại). | Đề xuất – chờ Việt Anh xác nhận | [#5](https://github.com/ThuHoai10/nhom08-66httt1/issues/5) |
| `1.1.5` | Lập RACI cho 26 gói và quy tắc kiểm soát phạm vi | Nguyễn Cẩm Vân | Nguyễn Thị Thu Hoài | 5 | 8 | 12 | 8,2 | 1,2 | Ma trận 26 dòng × 5 người + bảng RACI cho quy trình CR; cần đồng bộ khi WBS đổi. | Đề xuất – chờ Cẩm Vân xác nhận | [#3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3) |
| `1.1.6` | Thiết lập quy trình Change Request và sổ theo dõi thay đổi | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài | 5 | 8 | 12 | 8,2 | 1,2 | Quy trình 8 bước, biểu mẫu CR, sổ theo dõi. | Đề xuất – chờ Anh Vũ xác nhận | [#7](https://github.com/ThuHoai10/nhom08-66httt1/issues/7) |
| `1.1.7` | Lập kế hoạch mốc, phân công, rủi ro và backlog dự án | Nguyễn Thị Thu Hoài | Nguyễn Thị Thu Hoài | 28 | 32 | 42 | 33,0 | 2,3 | **PERT bottom-up, còn chờ Hoài xác nhận các giả định họp.** O=28h: 20h họp của cả nhóm (8 buổi × 0,5h × 5 người; nếu Hoài dự đủ thì phần thời gian cá nhân của Hoài là 4h) + 2h lập/soát 5 milestone (24 phút/mốc) + 3h rà 26 gói backlog (khoảng 7 phút/gói) + 2h ghi 5 rủi ro (khoảng 24 phút/rủi ro) + 1h tổng hợp quyết định/phân công. M=32h: 20h họp nhóm + 3h cho 5 milestone (36 phút/mốc) + 5h rà 26 gói (khoảng 12 phút/gói) + 3h cho 5 rủi ro (36 phút/rủi ro) + 1h tổng hợp. P=42h: M 32h + 5h effort nhóm cho 2 buổi xử lý rủi ro bổ sung (2 × 0,5h × 5 người; phần cá nhân của Hoài là 1h nếu dự cả hai) + 5h cập nhật lại kế hoạch/backlog/risk log sau thay đổi. Giả định kỹ năng: sinh viên năm 3, code và công cụ quản lý ở mức cơ bản, chưa quen quy trình chuyên nghiệp; phần chênh không dựa vào năng suất chuyên gia. Cần xác nhận 8 buổi đã gồm họp rủi ro chưa; nếu đã gồm thì bỏ 5h effort họp bổ sung và tính lại P. Các số person-hours họp là effort cả nhóm, không đồng nghĩa toàn bộ số đó do riêng Hoài thực hiện. | Đề xuất bottom-up – chờ Hoài xác nhận | [#8](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) |
| `1.2.1` | Tổng hợp tài liệu nghiên cứu và giải pháp AI hỗ trợ giáo viên | Nguyễn Hải Nam | Nguyễn Hải Nam | 6 | 9 | 14 | 9,3 | 1,3 | Hồi cứu: `04_tong_hop_tai_lieu_nghien_cuu.md` – 9 nguồn (3 nhóm), mỗi nguồn có nội dung và giới hạn; khoảng 1 giờ/nguồn gồm tìm, đọc, ghi chú. | Nguyễn Hải Nam ước lượng | [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9) |
| `1.2.2` | Khảo sát nhu cầu và khó khăn của giáo viên phổ thông | Nguyễn Hải Nam | Nguyễn Hải Nam | 8 | 12 | 20 | 12,7 | 2,0 | Công cụ (19 câu hỏi, kịch bản phỏng vấn) đã có: khoảng 4 giờ. Còn lại: liên hệ, thu thập 3–5 giáo viên × khoảng 1 giờ, tổng hợp và ẩn danh. **P cao** vì rủi ro không tiếp cận được giáo viên. | Nguyễn Hải Nam ước lượng | [#10](https://github.com/ThuHoai10/nhom08-66httt1/issues/10) |
| `1.2.3` | Đặc tả yêu cầu chức năng và phi chức năng có truy vết | Nguyễn Hải Nam | Nguyễn Hải Nam | 8 | 12 | 18 | 12,3 | 1,7 | Hồi cứu: `01_dac_ta_yeu_cau.md` – 42 yêu cầu có mã, nguồn, ưu tiên, tiêu chí kiểm tra; cộng 1 buổi nhóm rà soát ưu tiên (C: 4 người). | Nguyễn Hải Nam ước lượng | [#11](https://github.com/ThuHoai10/nhom08-66httt1/issues/11) |
| `1.2.4` | Chốt yêu cầu đầu vào, đầu ra và ranh giới dữ liệu giáo viên | Nguyễn Hải Nam | Nguyễn Hải Nam | 4 | 6 | 10 | 6,3 | 1,0 | Hồi cứu: `02_dau_vao_dau_ra_va_ranh_gioi_du_lieu.md` – 12 trường đầu vào, 3 cấu trúc đầu ra, 7 thao tác, bảng ranh giới dữ liệu. | Nguyễn Hải Nam ước lượng | [#12](https://github.com/ThuHoai10/nhom08-66httt1/issues/12) |
| `1.3.1` | Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động | Nguyễn Hải Nam | Dương Việt Anh | 5 | 7 | 11 | 7,3 | 1,0 | Hồi cứu: `03_luong_giao_vien_ba_luong.md` – 4 sơ đồ Mermaid, 6 nhánh lỗi; cộng thời gian Tech Lead (A) duyệt. | Nguyễn Hải Nam ước lượng | [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) |
| `1.3.2` | Thiết kế wireframe responsive cho màn hình nhập và kết quả AI | Nguyễn Lê Anh Vũ | Dương Việt Anh | 8 | 12 | 18 | 12,3 | 1,7 | Khoảng 6–8 màn hình/trạng thái (form 3 luồng, chờ, lỗi, kết quả, danh sách bản nháp). | Đề xuất – chờ Anh Vũ xác nhận | [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) |
| `1.3.3` | Lập sơ đồ chức năng và mô hình dữ liệu/luồng xử lý | Dương Việt Anh | Dương Việt Anh | 6 | 10 | 15 | 10,2 | 1,5 | Sơ đồ chức năng, ERD khoảng 3 bảng (người dùng, bản nháp, ngữ cảnh), luồng xử lý gọi AI. | Đề xuất – chờ Việt Anh xác nhận | [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) |
| `1.3.4` | Đề xuất và xác nhận kiến trúc Web, tích hợp AI và công nghệ | Dương Việt Anh | Dương Việt Anh | 6 | 10 | 16 | 10,3 | 1,7 | So sánh phương án, chọn nhà cung cấp AI, thử API; rủi ro phải đổi công nghệ. | Đề xuất – chờ Việt Anh xác nhận | [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) |
| `1.4.1` | Dựng khung ứng dụng theo stack đã được nhóm xác nhận | Dương Việt Anh | Dương Việt Anh | 8 | 12 | 20 | 12,7 | 2,0 | Khởi tạo frontend + backend + CSDL, cấu hình `.env`, README chạy local; rủi ro môi trường khác nhau giữa các máy. | Đề xuất – chờ Việt Anh xác nhận | [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) |
| `1.4.2` | Xây dựng giao diện nhập ngữ cảnh và hiển thị bản nháp | Nguyễn Lê Anh Vũ | Dương Việt Anh | 14 | 20 | 32 | 21,0 | 3,0 | 3 form theo luồng, kiểm tra dữ liệu, trạng thái chờ/lỗi, vùng soạn thảo; **gói lớn nhất phần giao diện**. | Đề xuất – chờ Anh Vũ xác nhận | [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) |
| `1.4.3` | Tạo bản nháp kế hoạch bài dạy từ ngữ cảnh giáo viên | Nguyễn Lê Anh Vũ | Dương Việt Anh | 10 | 15 | 24 | 15,7 | 2,3 | Prompt mẫu + API + kiểm tra đủ phần (FR-KHBD); luồng đầu tiên nên tốn nhiều hơn 2 luồng sau. | Đề xuất – chờ Anh Vũ xác nhận | [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) |
| `1.4.4` | Tạo dàn ý hoặc nội dung bản nháp bài giảng | Dương Việt Anh | Dương Việt Anh | 8 | 12 | 20 | 12,7 | 2,0 | Tái sử dụng khung luồng 1; thêm lựa chọn mức chi tiết. | Đề xuất – chờ Việt Anh xác nhận | [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) |
| `1.4.5` | Tạo gợi ý hoạt động chuyên môn theo chủ đề và mục tiêu | Dương Việt Anh | Dương Việt Anh | 8 | 12 | 20 | 12,7 | 2,0 | Tái sử dụng khung luồng 1; thêm số gợi ý và cấu trúc 6 thành phần. | Đề xuất – chờ Việt Anh xác nhận | [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) |
| `1.4.6` | Tích hợp thao tác xem, chỉnh sửa, lưu hoặc loại bỏ bản nháp | Nguyễn Lê Anh Vũ | Dương Việt Anh | 12 | 18 | 28 | 18,7 | 2,7 | CRUD bản nháp, đăng nhập demo, phân quyền theo tài khoản (NFR-SEC-05), xác nhận rời trang. | Đề xuất – chờ Anh Vũ xác nhận | [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) |
| `1.4.7` | Tích hợp dịch vụ AI an toàn và xử lý lỗi/giới hạn API | Dương Việt Anh | Dương Việt Anh | 10 | 16 | 26 | 16,7 | 2,7 | Xử lý timeout/hạn mức/khóa sai, giới hạn lượt gọi, bảo vệ khóa API; gồm việc ẩn **tích hợp hệ thống**. | Đề xuất – chờ Việt Anh xác nhận | [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) |
| `1.5.1` | Lập bộ kiểm thử cho ba luồng và các ca lỗi chính | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 6 | 9 | 14 | 9,3 | 1,3 | Tối thiểu 10 ca (3 luồng × thành công + E1–E4), lấy tiêu chí kiểm tra từ đặc tả. | Đề xuất – chờ Cẩm Vân xác nhận | [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) |
| `1.5.2` | Thực thi kiểm thử chức năng và lưu kết quả có minh chứng | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 8 | 12 | 20 | 12,7 | 2,0 | Chạy ≥10 ca + 1–2 vòng hồi quy sau sửa lỗi; chụp minh chứng. | Đề xuất – chờ Cẩm Vân xác nhận | [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) |
| `1.5.3` | Đánh giá chất lượng, giới hạn AI và tổng hợp cải tiến | Nguyễn Cẩm Vân | Nguyễn Cẩm Vân | 6 | 10 | 16 | 10,3 | 1,7 | Chấm đầu ra AI theo tiêu chí, có thể xin phản hồi giáo viên đã khảo sát. | Đề xuất – chờ Cẩm Vân xác nhận | [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) |
| `1.5.4` | Hoàn thiện báo cáo, hướng dẫn, demo và bàn giao | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài | 16 | 22 | 34 | 23,0 | 3,0 | Báo cáo PDF, slide, hướng dẫn chạy, 1–2 lần diễn tập demo (việc ẩn); nhiều người tham gia. | Đề xuất – chờ Anh Vũ xác nhận | [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) |

### 2.1. Cảnh báo các gói có độ bất định cao

Để ưu tiên rà soát, tạm gắn cờ gói có `sigma ≥ 2,0 giờ` hoặc khoảng `P − O ≥ 12 giờ`. Đây là ngưỡng sàng lọc đề xuất cho nhóm, không phải tiêu chuẩn thống kê bắt buộc; các R rà lại khi xác nhận O/M/P.

| WBS / Issue | sigma / P−O | Lý do cần theo dõi | Hành động giảm rủi ro đề xuất |
|---|---:|---|---|
| `1.1.7` / #8 | 2,3 / 14 giờ | 20h họp đã xác nhận; phần việc kế hoạch/backlog/rủi ro và số buổi xử lý rủi ro bổ sung còn cần R xác nhận | Đối chiếu lịch sử họp, tránh tính trùng phiên rà yêu cầu ở `1.2.3`; cập nhật O/M/P nếu 8 buổi đã gồm họp rủi ro. |
| `1.2.2` / #10 | 2,0 / 12 giờ | Khó tiếp cận giáo viên khảo sát | Liên hệ sớm; chuẩn bị phương án thay thế và xin GVHD chấp thuận nếu thiếu mẫu. |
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
| Tổng E | 328,5 giờ | Cộng E chưa làm tròn của 26 gói; từng dòng hiển thị 1 chữ số thập phân; tăng 8,0h do bóc tách thêm đầu ra ở `1.1.7` |
| Dự phòng rủi ro **15%** (đề xuất, chờ nhóm thống nhất trong khoảng 10–20%) | 49,3 giờ | 328,5 × 15% |
| **Tổng effort gồm dự phòng** | **377,8 giờ** | 328,5 + 49,3 |
| Khoảng tin cậy ~95% của tổng E (E ± 2·sigma) | 309,5 – 347,5 giờ | sigma tổng = 9,5 |

**Nhận xét:** Tổng hiện tính từ O/M/P là 328,5 giờ trước dự phòng, theo đề xuất cập nhật cho `1.1.7`; đây chưa phải baseline vì Hoài cần xác nhận giả định về số buổi họp và các giờ hồi cứu. File `05` đang cần đồng bộ sau khi nhóm chốt; tổng theo thành viên/hạng mục làm tròn riêng có thể lệch 0,1 giờ so với tổng tính từ số chưa làm tròn. Effort từng gói vẫn là đề xuất cho tới khi người R xác nhận.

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

> Demand này dùng tổng E đã làm tròn theo từng thành viên; capacity mới trong tệp `01` là kịch bản 27 giờ/người trong 6 tuần, chưa được từng người xác nhận. Tệp `03_danh_gia_va_can_bang_nguon_luc.md` cần đồng bộ và không coi phân bổ/leveling là quyết định chính thức cho tới khi nhóm xác nhận.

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

> Start/Target Date chưa điền: chưa có lịch học phần và milestone được xác nhận, nên **không tự điền ngày giả định**. Estimate chỉ cập nhật lên Project sau khi người R xác nhận O/M/P.

| WBS | Issue | Estimate E (giờ) | Start Date | Target Date | Đã đối chiếu Issue ID? | Đã cập nhật Estimate lên Project? |
|---|---|---:|---|---|:-:|:-:|
| `1.1.1` | [#1](https://github.com/ThuHoai10/nhom08-66httt1/issues/1) | 3,2 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.1.2` | [#2](https://github.com/ThuHoai10/nhom08-66httt1/issues/2) | 8,3 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.1.3` | [#6](https://github.com/ThuHoai10/nhom08-66httt1/issues/6) | 9,2 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.1.4` | [#5](https://github.com/ThuHoai10/nhom08-66httt1/issues/5) | 12,3 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.1.5` | [#3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3) | 8,2 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.1.6` | [#7](https://github.com/ThuHoai10/nhom08-66httt1/issues/7) | 8,2 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.1.7` | [#8](https://github.com/ThuHoai10/nhom08-66httt1/issues/8) | 33,0 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.2.1` | [#9](https://github.com/ThuHoai10/nhom08-66httt1/issues/9) | 9,3 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.2.2` | [#10](https://github.com/ThuHoai10/nhom08-66httt1/issues/10) | 12,7 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.2.3` | [#11](https://github.com/ThuHoai10/nhom08-66httt1/issues/11) | 12,3 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.2.4` | [#12](https://github.com/ThuHoai10/nhom08-66httt1/issues/12) | 6,3 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.3.1` | [#13](https://github.com/ThuHoai10/nhom08-66httt1/issues/13) | 7,3 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.3.2` | [#14](https://github.com/ThuHoai10/nhom08-66httt1/issues/14) | 12,3 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.3.3` | [#15](https://github.com/ThuHoai10/nhom08-66httt1/issues/15) | 10,2 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.3.4` | [#16](https://github.com/ThuHoai10/nhom08-66httt1/issues/16) | 10,3 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.4.1` | [#17](https://github.com/ThuHoai10/nhom08-66httt1/issues/17) | 12,7 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.4.2` | [#18](https://github.com/ThuHoai10/nhom08-66httt1/issues/18) | 21,0 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.4.3` | [#19](https://github.com/ThuHoai10/nhom08-66httt1/issues/19) | 15,7 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.4.4` | [#20](https://github.com/ThuHoai10/nhom08-66httt1/issues/20) | 12,7 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.4.5` | [#21](https://github.com/ThuHoai10/nhom08-66httt1/issues/21) | 12,7 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.4.6` | [#22](https://github.com/ThuHoai10/nhom08-66httt1/issues/22) | 18,7 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.4.7` | [#23](https://github.com/ThuHoai10/nhom08-66httt1/issues/23) | 16,7 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.5.1` | [#24](https://github.com/ThuHoai10/nhom08-66httt1/issues/24) | 9,3 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.5.2` | [#26](https://github.com/ThuHoai10/nhom08-66httt1/issues/26) | 12,7 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.5.3` | [#27](https://github.com/ThuHoai10/nhom08-66httt1/issues/27) | 10,3 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |
| `1.5.4` | [#28](https://github.com/ThuHoai10/nhom08-66httt1/issues/28) | 23,0 | Chờ đối chiếu | Chờ đối chiếu | [x] | [ ] |

### 5.1. Hai Issue chênh lệch so với 26 gói WBS

Đối chiếu 28 Issue với 26 mã WBS cho thấy 2 Issue mang mã của **WBS phiên bản cũ**, không khớp từ điển WBS hiện hành:

| Issue | Tiêu đề | Lý do chênh | Đề xuất |
|---|---|---|---|
| [#4](https://github.com/ThuHoai10/nhom08-66httt1/issues/4) | [WBS 1.1.3] Theo dõi tiến độ và quản lý dự án | Mã `1.1.3` hiện là "Lập tuyên bố phạm vi…" (#6). Việc theo dõi tiến độ nay nằm trong `1.1.7` (#8) | PM xem xét đóng hoặc gộp vào #8; **không** tính thành gói mới |
| [#25](https://github.com/ThuHoai10/nhom08-66httt1/issues/25) | [WBS 1.6.2] Tổng hợp kết quả đánh giá | WBS hiện hành không còn hạng mục `1.6`. Nội dung nằm trong `1.5.3` (#27) | PM xem xét đóng hoặc gộp vào #27; **không** tính thành gói mới |

Hai Issue này không được cộng vào effort ở Mục 2–3.

## 6. Việc cần xác nhận

- [ ] Mỗi người R rà soát dòng của mình ở Mục 2: giữ, hoặc sửa O/M/P và cập nhật cột "Người ước lượng".
- [ ] Nhóm thống nhất tỷ lệ dự phòng (đề xuất 15%).
- [ ] PM quyết định xử lý Issue #4 và #25.
- [ ] Sau khi chốt: cập nhật Estimate lên GitHub Projects và đối chiếu lại tệp `03`, `05`.

| Phiên bản | Ngày | Nội dung | Người thực hiện |
|---|---|---|---|
| v0.1 | 09/12/2026 | Khung mẫu theo WBS cũ | Nguyễn Hải Nam |
| v0.2 | 10/12/2026 | Đồng bộ 26 gói WBS mới và RACI; ghép Issue; điền PERT (gói của Nam: tự ước lượng; gói khác: đề xuất); tổng hợp bottom-up và dự phòng; chỉ ra 2 Issue chênh lệch | Nguyễn Hải Nam |
| v0.3 | 14/12/2026 | Cập nhật effort họp 1.1.7 theo xác nhận của R; tính lại E, sigma, tổng và dự phòng; các R khác vẫn chờ xác nhận | Nguyễn Thị Thu Hoài / Nguyễn Hải Nam |
| v0.4 | 16/12/2026 | Bóc tách cơ sở O/M/P bottom-up cho `1.1.2` và `1.1.7`; ghi rõ giả định/điểm cần R xác nhận; cập nhật tổng sơ bộ | Nguyễn Thị Thu Hoài |
