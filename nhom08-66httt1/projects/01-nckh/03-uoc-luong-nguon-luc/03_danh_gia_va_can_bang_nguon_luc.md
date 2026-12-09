# 03. Đánh giá và cân bằng nguồn lực

> Số liệu dựa trên PERT dự thảo ở `02_bang_uoc_luong_pert_wbs.md` và capacity giả định ở `01_co_cau_va_nang_luc_nguon_luc.md`. Phân bổ sau cân bằng là **phương án đề xuất**, cần thành viên và GVHD xác nhận nếu làm thay đổi trách nhiệm RACI; không coi là quyết định đã phê duyệt.

## 1. Demand so với Capacity trước cân bằng tải

Để lộ tải tập trung, phép tính trước điều chỉnh tạm giao toàn bộ E của mỗi gói cho người `R`; các gói có nhiều `R` chia đều. Capacity tạm tính 45 giờ/người.

| Thành viên | Demand theo R hiện tại (giờ) | Capacity (giờ) | Utilization | Trạng thái |
|---|---:|---:|---:|---|
| Thu Hoài | 12.33 | 45 | 27.4% | Dư tải |
| Hải Nam | 38.67 | 45 | 85.9% | Tối ưu |
| Việt Anh | 22.17 | 45 | 49.3% | Dư tải |
| Cẩm Vân | 15.25 | 45 | 33.9% | Dư tải |
| Anh Vũ | 88.25 | 45 | 196.1% | Quá tải |

**Tổng E:** `176.67` giờ; **Capacity nhóm:** `225` giờ. Tải trước cân bằng chênh `168.7` điểm phần trăm giữa cao nhất và thấp nhất; Anh Vũ quá tải do RACI Task01 giao nhiều gói xây dựng/tài liệu. Cần Resource Leveling trước khi chốt lịch.

## 2. Phương án cân bằng tải đề xuất theo milestone

Phân bổ dưới đây giữ vai trò đầu mối chuyên môn, đồng thời đưa giờ phối hợp, rà soát, dữ liệu, QA và tài liệu vào đúng người hỗ trợ. Mỗi hàng cộng về E của milestone. Đây là phương án tính tải; PM cần lập CR để cập nhật RACI nếu vai trò `R` thay đổi.

| Milestone WBS | Thu Hoài | Hải Nam | Việt Anh | Cẩm Vân | Anh Vũ | Tổng E |
|---|---:|---:|---:|---:|---:|---:|
| `1.1` – Khởi tạo và quản lý dự án | 3.00 | 3.00 | 2.00 | 2.00 | 3.33 | 13.33 |
| `1.2` – Nghiên cứu và xác định yêu cầu | 2.00 | 10.00 | 3.00 | 4.00 | 4.33 | 23.33 |
| `1.3` – Phân tích và thiết kế hệ thống | 2.00 | 5.00 | 6.00 | 4.00 | 5.83 | 22.83 |
| `1.4` – Xây dựng nền tảng Web tích hợp AI | 10.00 | 10.00 | 17.00 | 15.00 | 10.67 | 62.67 |
| `1.5` – Kiểm thử và đánh giá | 3.00 | 3.00 | 5.00 | 10.00 | 4.67 | 25.67 |
| `1.6` – Hoàn thiện và bàn giao dự án | 12.00 | 4.00 | 4.00 | 1.00 | 7.83 | 28.83 |

| **Demand sau cân bằng (giờ)** | 32.00 | 35.00 | 37.00 | 36.00 | 36.67 | **176.67** |
| **Capacity giả định (giờ)** | 45 | 45 | 45 | 45 | 45 | 225 |
| **Utilization sau cân bằng** | 71.1% | 77.8% | 82.2% | 80.0% | 81.5% | **78.5%** |

**Cơ sở chia tải theo milestone:** WBS 1.1 ưu tiên điều phối của PM và lập kế hoạch của BA; 1.2 do BA dẫn dắt, các vai trò khác hỗ trợ khảo sát/rà soát; 1.3 Tech Lead dẫn kiến trúc, Dev/Docs thiết kế giao diện; 1.4 Tech Lead và Dev/Docs ghép cặp kỹ thuật, BA rà soát yêu cầu/prompt, QA tham gia tiêu chí chất lượng, PM theo dõi tiến độ; 1.5 QA dẫn kiểm thử, Dev/Docs và Tech Lead xử lý test/bug; 1.6 chia việc báo cáo, rà soát và demo giữa cả nhóm. Số giờ hỗ trợ được tính trong E của các gói, không cộng thêm ngoài tổng.

Chênh lệch sử dụng cao nhất–thấp nhất sau cân bằng: `11.1` điểm phần trăm (mục tiêu khuyến nghị ≤20). Không ai vượt 100% trong kịch bản cơ sở. Dự phòng `26.50` giờ (15%) tách riêng; nếu sử dụng hết, PM phải cập nhật Capacity/Target Date và phân công trước khi tiếp tục.

### Điều chỉnh cần phê duyệt

- Ghép cặp Việt Anh–Anh Vũ ở backend/tích hợp/AI để giảm tải đơn điểm cho Anh Vũ; giữ Tech Lead chịu trách nhiệm kỹ thuật.
- Thu Hoài và Hải Nam nhận thêm phối hợp, xác minh yêu cầu, rà soát tài liệu; Cẩm Vân tham gia review chất lượng nội dung AI và test ngay từ thiết kế.
- Nếu các hỗ trợ này chuyển người trực tiếp thực hiện so với RACI hiện hành, mở CR cập nhật `04_raci_va_kiem_soat_pham_vi.md` trước khi coi tải sau cân bằng là baseline.

## 3. Skill Gap và Single Point of Failure

| Khoảng trống/điểm nghẽn | Tác động | Giảm thiểu và người dự phòng |
|---|---|---|
| Mức năng lực API AI/prompt chưa tự chấm | Chậm các gói `1.4.2`–`1.4.5`, đầu ra thiếu phù hợp | Tech Lead + Dev/Docs ghép cặp; QA xây rubric; đo năng lực trước khi chốt. |
| Dev/Docs tập trung giao diện, prompt và demo | Nghẽn luồng `1.4.1`, `1.4.3`–`1.4.5`, `1.6.3`–`1.6.4` | Resource leveling nêu trên; Tech Lead backup frontend/integration, PM backup tài liệu. |
| QA/Risk là đầu mối chính của test | Trì hoãn nghiệm thu nếu vắng mặt | Dev/Docs chạy test theo checklist; Tech Lead phân tích bug; QA review kết quả. |
| BA là đầu mối khảo sát/đặc tả | Chậm xác minh user needs | PM hỗ trợ điều phối, phân công thêm người ghi/tổng hợp phản hồi. |

## 4. Khả thi theo nhóm nguồn lực phi nhân lực

- **Dữ liệu:** kế hoạch sử dụng tài liệu công khai có trích nguồn, dữ liệu minh họa/ẩn danh; tiếp cận ít nhất 3 giáo viên là giả định cần xác nhận. Không dùng dữ liệu cá nhân học sinh.
- **Phần cứng/Cloud:** laptop cá nhân và demo local là cơ sở; cấu hình thực tế chưa thu thập. Nếu chọn API bên ngoài, không cần huấn luyện mô hình hoặc GPU riêng.
- **Phần mềm/API/ngân sách:** công cụ mã nguồn mở và gói miễn phí được ưu tiên; hạn mức tiền API được khóa bằng xác nhận của nhóm tại tệp `05`.

## 5. Theo dõi mốc và cập nhật GitHub Projects

| WBS cấp 2 | Tuần tương đối dự thảo | Điều kiện trước khi chốt ngày lịch |
|---|---|---|
| 1.1 | W1–W2 | Xác nhận ngày khởi động và lịch nhóm. |
| 1.2 | W2–W4 | Chốt khả năng tiếp cận giáo viên/nguồn nghiên cứu. |
| 1.3 | W4–W5 | Rà soát yêu cầu và kiến trúc. |
| 1.4 | W5–W8 | Chốt phạm vi prototype, API và phân công sau CR. |
| 1.5 | W8–W9 | Chốt test data và tiêu chí QA. |
| 1.6 | W9–W10 | Chừa thời gian sửa lỗi và rehearsal trước hạn nộp. |

Chưa có thư mục Task02/GitHub Project export trong workspace nên không thể xác minh Issue IDs, lịch ngày, Estimate hiện tại hoặc ghi ngược Estimate/Start Date/Target Date lên GitHub. Khi có dữ liệu Task02, đối chiếu từng mã WBS 1–1 với Issue, nhập E, chuyển tuần tương đối thành ngày lịch, rồi ghi minh chứng cập nhật tại checklist C13.
