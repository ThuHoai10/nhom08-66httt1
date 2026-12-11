### 1.1. Mục đích đánh giá

Việc đánh giá Demand và Capacity nhằm xác định mức độ phù hợp giữa khối lượng công việc được giao và thời gian thực tế mà mỗi thành viên có thể dành cho dự án. Kết quả đánh giá là căn cứ để phát hiện tình trạng quá tải, phân bổ lại công việc và hạn chế ảnh hưởng đến tiến độ chung.

### 1.2. Căn cứ đánh giá

Việc đánh giá nguồn lực được thực hiện dựa trên các tài liệu:

- `01_co_cau_va_nang_luc_nguon_luc.md`: cung cấp thông tin về thành viên, năng lực và thời gian có thể tham gia dự án.
- `02_bang_uoc_luong_pert_wbs.md`: cung cấp thời gian ước lượng cho các công việc theo WBS.
- Lịch học, lịch thi và thời gian rảnh thực tế do từng thành viên xác nhận.

### 1.3. Nguyên tắc đánh giá

- Sử dụng Estimate (E) theo phương pháp PERT để xác định nhu cầu thời gian.
- Capacity phải dựa trên thời gian rảnh thực tế của từng thành viên.
- Không tự ý thay đổi người chịu trách nhiệm chính (R) trong RACI khi chưa được nhóm phê duyệt.
- Các số liệu chưa được xác nhận phải để trống hoặc ghi rõ trạng thái chờ xác nhận.
- Khi phát hiện quá tải, cần đề xuất phương án điều chỉnh và đánh giá ảnh hưởng đến tiến độ dự án.
 
## 2. Đánh giá nhu cầu và quỹ giờ khả dụng (Demand & Capacity)

### 2.1. Cơ sở tính toán

Nhu cầu nguồn lực (Demand) được xác định từ tổng thời gian ước lượng PERT của các gói WBS do từng thành viên chịu trách nhiệm (R).

Công thức PERT:

**E = (O + 4M + P) / 6**

Trong đó:
- O: Thời gian ước lượng lạc quan.
- M: Thời gian ước lượng có khả năng xảy ra nhất.
- P: Thời gian ước lượng bi quan.
- E: Thời gian ước lượng kỳ vọng.

Quỹ giờ khả dụng (Capacity) được tính theo công thức:

**Available Hours = Số tuần × Giờ rảnh mỗi tuần × Focus Factor**

Theo kịch bản minh họa tại file `01_co_cau_va_nang_luc_nguon_luc.md`, nhóm tạm sử dụng 10 tuần, 6 giờ rảnh mỗi tuần và Focus Factor = 0.75.

Capacity giả định của mỗi thành viên:

10 × 6 × 0.75 = **45 giờ/người**.

### 2.2. Bảng Demand và Capacity

| Thành viên | Vai trò | Demand E (giờ) | Capacity giả định (giờ) | Utilization |
|---|---|---:|---:|---:|
| Nguyễn Thị Thu Hoài | PM | 33.0 | 45 | 73.3% |
| Nguyễn Hải Nam | BA | 57.2 | 45 | 127.1% |
| Dương Việt Anh | Tech Lead | 87.5 | 45 | 194.4% |
| Nguyễn Cẩm Vân | QA/Risk | 40.5 | 45 | 90.0% |
| Nguyễn Lê Anh Vũ | Dev/Docs | 102.0 | 45 | 226.7% |
| **Tổng** | | **320.2** | **225** | **142.3%** |

Công thức tính mức sử dụng nguồn lực:

**Utilization = Demand E / Available Hours × 100%**

Ví dụ đối với Tech Lead:

87.5 / 45 × 100% = **194.4%**.

### 2.3. Nhận xét kết quả

- Tổng nhu cầu ước lượng của dự án là 320.2 giờ, trong khi tổng Capacity giả định của 5 thành viên là 225 giờ.
- Chênh lệch giữa Demand và Capacity là 95.2 giờ. Điều này cho thấy nguồn lực theo kịch bản giả định hiện chưa đáp ứng được toàn bộ khối lượng công việc.
- Nguyễn Thị Thu Hoài có Utilization 73.3%, thấp hơn Capacity giả định.
- Nguyễn Cẩm Vân có Utilization 90.0%, gần mức sử dụng tối đa theo kịch bản.
- Nguyễn Hải Nam có Utilization 127.1%, vượt Capacity giả định.
- Dương Việt Anh có Utilization 194.4%, cho thấy nhu cầu công việc được giao theo RACI cao hơn đáng kể so với quỹ giờ giả định.
- Nguyễn Lê Anh Vũ có Utilization 226.7%, là mức cao nhất trong nhóm theo số liệu hiện tại.

**Lưu ý về độ tin cậy:** Các tỷ lệ trên chỉ là kết quả phân tích theo Capacity giả định, chưa phải số liệu thực tế đã được các thành viên xác nhận. PERT hiện phân bổ toàn bộ E của mỗi gói cho người giữ vai trò R, kể cả phần công việc có phối hợp, nên tải của từng người có thể đang được tính theo hướng thận trọng. Cần xác nhận lại giờ rảnh, Focus Factor và O/M/P trước khi chốt Resource Baseline.

## 3. Phân tích tải công việc và điểm nghẽn nguồn lực (Resource Workload Analysis)

### 3.1. Phân tích tải công việc theo thành viên

Dựa trên kết quả ước lượng PERT và Capacity giả định, tải công việc của các thành viên được đánh giá như sau:

| Thành viên | Demand (giờ) | Capacity (giờ) | Chênh lệch (Demand - Capacity) | Đánh giá |
|---|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài | 33.0 | 45 | -12.0 | Còn khả năng hỗ trợ |
| Nguyễn Hải Nam | 57.2 | 45 | +12.2 | Có nguy cơ quá tải |
| Dương Việt Anh | 87.5 | 45 | +42.5 | Quá tải cao |
| Nguyễn Cẩm Vân | 40.5 | 45 | -4.5 | Gần mức Capacity |
| Nguyễn Lê Anh Vũ | 102.0 | 45 | +57.0 | Quá tải cao nhất |

Chênh lệch được tính theo công thức:

**Workload Gap = Demand - Capacity**

- Giá trị âm: Demand thấp hơn Capacity giả định.
- Giá trị dương: Demand vượt Capacity giả định.

### 3.2. Xác định các điểm nghẽn nguồn lực

Qua kết quả phân tích, nhóm nhận thấy một số vị trí có nguy cơ trở thành điểm nghẽn:

- **Tech Lead:** Đảm nhiệm nhiều công việc liên quan đến kiến trúc, thiết kế kỹ thuật, tích hợp hệ thống và xử lý các vấn đề kỹ thuật. Nếu phụ thuộc quá nhiều vào một thành viên, tiến độ phát triển có thể bị ảnh hưởng.
- **Dev/Docs:** Có Demand cao nhất trong nhóm. Các công việc phát triển giao diện, triển khai chức năng AI, kiểm thử tích hợp và tài liệu bàn giao có thể tạo áp lực lớn.
- **BA:** Phụ trách nghiên cứu, khảo sát và phân tích yêu cầu. Nếu các công việc này chậm hoàn thành, những giai đoạn thiết kế và phát triển tiếp theo có thể bị ảnh hưởng.
- **QA/Risk:** Đảm nhiệm kiểm thử và quản lý rủi ro. Nếu không đủ thời gian kiểm thử, chất lượng sản phẩm có thể bị ảnh hưởng.

### 3.3. Nhận định chung

Kết quả phân tích cho thấy Demand chưa cân đối với Capacity giả định của nhóm. Đặc biệt, các vị trí Tech Lead và Dev/Docs có mức Demand vượt đáng kể quỹ giờ khả dụng.

Tuy nhiên, đây mới là kết quả phân tích sơ bộ dựa trên việc phân bổ toàn bộ thời gian ước lượng của mỗi gói WBS cho người chịu trách nhiệm R. Trước khi đưa ra quyết định điều chỉnh, nhóm cần xác nhận lại thời gian thực tế, mức độ tham gia của các thành viên phối hợp và phạm vi công việc theo RACI.

Việc xác định điểm nghẽn là cơ sở để đề xuất phương án cân bằng nguồn lực ở phần tiếp theo.