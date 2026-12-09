# 05. Dự toán chi phí và hạ tầng

> **Người phụ trách:** Nguyễn Lê Anh Vũ (Dev/Docs). Đây là khung thu thập và tính toán; không có giá/API, cấu hình máy hay ngân sách nào được xem là đã xác nhận. Ghi nguồn báo giá/ngày tra cứu nếu dùng giá thị trường.

## 1. Phần cứng và hạ tầng tính toán

| Thành viên/thiết bị | CPU | RAM | GPU/VRAM | OS | Có thể dùng cho công việc nào? | Thiếu hụt/phương án |
|---|---|---:|---|---|---|---|
| Nguyễn Thị Thu Hoài |  |  |  |  |  |  |
| Nguyễn Hải Nam |  |  |  |  |  |  |
| Dương Việt Anh |  |  |  |  |  |  |
| Nguyễn Cẩm Vân |  |  |  |  |  |  |
| Nguyễn Lê Anh Vũ |  |  |  |  |  |  |
| Cloud/GPU/hosting/database |  |  |  |  | Số giờ GPU/tháng thuê/GB lưu trữ |  |

## 2. Phần mềm, API và dữ liệu

| Tài nguyên | Số lượng/định mức cần | Miễn phí/trả phí | Ước phí | Nguồn/điều khoản/ngày kiểm tra | Phương án thay thế |
|---|---:|---|---:|---|---|
| Git/GitHub/Project |  |  |  |  |  |
| IDE, runtime, database, thư viện |  |  |  |  |  |
| API AI (nhà cung cấp/model chưa chốt) | Calls: ___; input/output tokens: ___ |  |  |  | Mock/local/free tier nếu phù hợp |
| Dữ liệu nghiên cứu/demo | Dung lượng: ___ GB; nguồn/số bản ghi: ___ |  |  |  | Dữ liệu công khai/giả lập/ẩn danh |
| Công cụ khảo sát/thu thập |  |  |  |  |  |

Không đưa dữ liệu cá nhân học sinh hoặc khóa API lên GitHub. Kiểm tra quyền sử dụng dữ liệu và chính sách lưu trữ của dịch vụ trước khi nhập dữ liệu.

## 3. Dự toán chi phí

Tách riêng chi phí tiền mặt và giá trị nhân công giả định cho bài tập; shadow cost không đồng nghĩa với khoản nhóm phải trả.

| Khoản mục | Khối lượng | Đơn giá (VND) | Công thức | Thành tiền (VND) | Căn cứ/người xác nhận |
|---|---:|---:|---|---:|---|
| API/compute/hosting |  |  | Khối lượng × đơn giá |  |  |
| Khảo sát/in ấn/thu thập dữ liệu |  |  | Khối lượng × đơn giá |  |  |
| Tên miền/lưu trữ (nếu cần) |  |  | Khối lượng × đơn giá |  |  |
| Chi phí trực tiếp cơ sở |  |  | Tổng các chi phí trực tiếp |  |  |
| Dự phòng trực tiếp |  | 10%–20% | Chi phí trực tiếp × tỷ lệ được duyệt |  |  |
| **Tổng ngân sách tiền mặt** |  |  | Cơ sở + dự phòng |  |  |
| Nhân công quy đổi (giả định) | Tổng E: ___ giờ | ___ VND/giờ | Tổng E × đơn giá giả định |  | Chỉ phục vụ bài tập |
| Dự phòng nhân công |  | 10%–20% | Nhân công quy đổi × tỷ lệ được duyệt |  |  |
| **Tổng giá trị nguồn lực quy đổi** |  |  | Tiền mặt + nhân công quy đổi + dự phòng tương ứng |  |  |

## 4. Kiểm tra tính khả thi và rủi ro

| Rủi ro hạ tầng/dữ liệu/ngân sách | Khả năng/ảnh hưởng | Ngưỡng kích hoạt | Biện pháp giảm thiểu | Người theo dõi | Minh chứng |
|---|---|---|---|---|---|
| API hết hạn mức/gián đoạn |  |  |  |  |  |
| Chi phí vượt mức được duyệt |  |  |  |  |  |
| Thiết bị hoặc mạng không đáp ứng demo |  |  |  |  |  |
| Nguồn dữ liệu không phù hợp quyền sử dụng |  |  |  |  |  |
| Dữ liệu nhạy cảm bị gửi/lưu ngoài dự kiến |  |  |  |  |  |

## 5. Xác nhận trước khi chốt dự toán

- [ ] Thành viên cung cấp cấu hình thiết bị thực tế.
- [ ] Tech Lead xác nhận có cần GPU/hosting hay có thể demo local.
- [ ] Chọn nhà cung cấp API và giới hạn calls/tokens; tra cứu giá, ghi link và ngày.
- [ ] BA xác nhận nguồn dữ liệu hợp pháp, loại dữ liệu và dung lượng.
- [ ] PM/nhóm duyệt ngân sách tiền mặt và tỷ lệ contingency 10%–20%.
- [ ] Thay mọi giá trị chưa xác nhận bằng số có căn cứ trước khi nghiệm thu.
