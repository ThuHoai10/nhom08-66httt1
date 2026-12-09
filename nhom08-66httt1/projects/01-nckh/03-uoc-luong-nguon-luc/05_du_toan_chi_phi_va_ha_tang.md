# 05. Dự toán chi phí và hạ tầng

> **Trạng thái:** Dự toán sơ bộ phục vụ bài tập lập kế hoạch, chưa phải cam kết chi tiền. Giá API/hosting thực tế phụ thuộc nhà cung cấp và lựa chọn cuối cùng; mọi chi phí trả phí cần được nhóm duyệt trước.

## 1. Hạ tầng và thiết bị

| Hạng mục | Số lượng/định mức dự kiến | Chi phí cơ sở | Ghi chú / điểm cần xác nhận |
|---|---:|---:|---|
| Laptop cá nhân | 5 máy hiện có | 0 VND chi phí tăng thêm | Ghi CPU/RAM/OS từng máy sau khi thành viên cung cấp; chưa có cấu hình xác minh. |
| GPU cục bộ | 0 giờ dự kiến | 0 VND | Không train/fine-tune mô hình; prototype gọi API AI. |
| Colab/Kaggle/VPS/DB hosting | 0 tháng trong baseline | 0 VND | Demo local trước; chỉ thuê hosting sau khi được nhóm duyệt và có ngân sách. |
| Internet | Kết nối hiện có | 0 VND chi phí tăng thêm | Kiểm tra ổn định trước demo; không có số liệu băng thông. |
| Thiết bị khảo sát/đo lường | Không yêu cầu | 0 VND | Bảng hỏi online; không thu thập dữ liệu học sinh. |

## 2. Phần mềm, API và dữ liệu

| Tài nguyên | Định lượng sơ bộ | Chi phí cơ sở | Kiểm soát |
|---|---:|---:|---|
| Git/GitHub, IDE, Node.js, Python, PostgreSQL, thư viện mã nguồn mở | 5 tài khoản cá nhân/công cụ miễn phí | 0 VND | Kiểm tra điều khoản và không commit khóa bí mật. |
| AI API | Tối đa đề xuất 300 lượt gọi demo/test; khoảng 0.75M tokens gộp làm giả định lập dự toán | Dự trữ tối đa 200,000 VND | Nhà cung cấp/model chưa chọn; trần chi tiêu phải được nhóm xác nhận; có thể thay bằng mock response nếu không có ngân sách. |
| Dữ liệu tham khảo | ≥5 tài liệu công khai; ≥3 phản hồi giáo viên mục tiêu; 10 test scenarios | 0 VND | Ghi nguồn, ẩn danh phản hồi; dùng dữ liệu giả lập, không dùng dữ liệu nhạy cảm. |
| Lưu trữ | Kho Git cho tài liệu/mã; không lưu CV hay dữ liệu học sinh | 0 VND | Không đưa dữ liệu cá nhân/API key vào GitHub. |

## 3. Dự toán chi phí và dự phòng

| Khoản | Cơ sở tính | Dự toán |
|---|---|---:|
| Chi phí trực tiếp cơ sở | API 200,000; hosting, phần mềm, khảo sát và thiết bị 0 theo phương án local/free | **200,000 VND** |
| Dự phòng trực tiếp | 15% × 200,000 VND, làm tròn | **30,000 VND** |
| **Trần chi tiền đề xuất** | Cơ sở + dự phòng; chỉ dùng sau khi nhóm đồng ý | **230,000 VND** |
| Giá trị nhân công giả định (shadow cost) | `176.67` giờ × 20,000 VND/giờ *(đơn giá giả định cho bài tập, không phải lương/chi trả)* | **3,533,333 VND** |
| Dự phòng nhân công | 15% × shadow cost | **530,000 VND** |
| **Tổng giá trị nguồn lực quy đổi** | Nhân công + dự phòng nhân công + chi phí trực tiếp và dự phòng trực tiếp | **4,293,333 VND** |

Dự phòng nguồn lực tổng thể theo PERT là `26.50` giờ (`15%` của E), tách khỏi 26 gói công việc. Dự toán không khẳng định nhóm đã chi các khoản này. Nếu API vượt trần, dừng gọi dịch vụ trả phí và xin duyệt hoặc chuyển sang mock/free tier.

## 4. Rủi ro hạ tầng, dữ liệu và ngân sách

| Rủi ro | Ảnh hưởng | Phương án dự phòng |
|---|---|---|
| API miễn phí giới hạn hoặc gián đoạn | Không demo được sinh nội dung trực tiếp | Chuẩn bị bản kết quả mẫu có nhãn minh họa; retry có giới hạn; dùng nhà cung cấp khác chỉ sau khi được duyệt. |
| Prompt gửi nhầm dữ liệu nhạy cảm | Rủi ro riêng tư | Chỉ dùng bài học/dữ liệu giả; không gửi dữ liệu cá nhân học sinh; khóa API để trong môi trường local. |
| Thiết bị không đồng nhất | Khó chạy môi trường | Dùng hướng dẫn cài đặt, cấu hình tối thiểu và demo trên máy đã kiểm tra; không cần GPU. |
| Chi phí API phát sinh | Vượt ngân sách sinh viên | Giới hạn lượt gọi, theo dõi chi tiêu, trần 200,000 VND đề xuất; không tự mua gói trả phí. |

## 5. Việc nhóm cần xác nhận

- [ ] 5 thành viên ghi CPU/RAM/OS và xác nhận laptop có thể chạy công cụ dự kiến.
- [ ] Nhóm xác nhận có cần demo hosting hay chỉ chạy local.
- [ ] Tech Lead chọn API/mô hình hoặc mock mode; PM xác nhận trần chi 200,000 VND.
- [ ] Thành viên thống nhất đơn giá shadow cost 20,000 VND/giờ hoặc thay bằng đơn giá bài tập được GVHD hướng dẫn.
- [ ] Kiểm tra lại mọi giá/giới hạn với nhà cung cấp trước khi phát sinh chi phí.
