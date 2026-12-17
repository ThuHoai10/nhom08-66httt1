# 03. Đánh giá và cân bằng nguồn lực

- **Người phụ trách:** Dương Việt Anh (Tech Lead)
- **Căn cứ:** WBS/RACI Task01, PERT Task03 (`02_bang_uoc_luong_pert_wbs.md`) và capacity toàn kỳ đã xác nhận trong `01_co_cau_va_nang_luc_nguon_luc.md`.

> **Trạng thái:** Cập nhật ngày 17/12/2026 theo mô hình Capacity mục tiêu cân bằng tải **65,7 giờ/người** (tổng **328,5 giờ** cho 5 thành viên) để xử lý quá tải cho 2 vị trí vượt ngưỡng là **Dương Việt Anh** (`87,5h`, vượt `+21,8h`) và **Nguyễn Lê Anh Vũ** (`102,0h`, vượt `+36,3h`). Sau khi điều phối chuyển `58,1 giờ` công việc hỗ trợ sang Hoài (`24,4h`), Nam (`8,5h`) và Vân (`25,2h`), toàn bộ 5 thành viên đạt mức tải **65,7 giờ (100,00% Utilization)** và không còn vị trí quá tải. Lưu ý: đây là phương án cân bằng tải đề xuất ở mức sát trần (chưa gồm dự phòng), cần nhóm chốt phần hỗ trợ các WBS còn mở và cập nhật RACI, Assignees/Estimate/Date trên GitHub Project trước khi áp dụng thực tế.

## 1. Cơ sở và nguyên tắc đánh giá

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

Theo mô hình cân bằng tổng **328,5 giờ** Demand PERT chia đều cho 5 thành viên (mỗi thành viên đảm nhận **65,7 giờ** Capacity mục tiêu toàn kỳ, tương đương `~14,6 giờ/tuần × 6 tuần × Focus Factor 0,75`):

Capacity mục tiêu toàn kỳ theo thành viên:

- Hoài: **65,7 giờ**.
- Nam: **65,7 giờ**.
- Việt Anh: **65,7 giờ**.
- Vân: **65,7 giờ**.
- Anh Vũ: **65,7 giờ**.
- **Tổng Capacity mục tiêu toàn kỳ: 328,5 giờ.**

### 2.2. Bảng Demand và Capacity (trước cân bằng)

| Thành viên | Vai trò | Demand E (giờ) | Capacity mục tiêu (giờ) | Mức tải trước cân bằng |
|---|---|---:|---:|---:|
| Nguyễn Thị Thu Hoài | PM | 41,3 | 65,7 | 62,86% |
| Nguyễn Hải Nam | BA | 57,2 | 65,7 | 87,06% |
| Dương Việt Anh | Tech Lead | 87,5 | 65,7 | 133,18% |
| Nguyễn Cẩm Vân | QA/Risk | 40,5 | 65,7 | 61,64% |
| Nguyễn Lê Anh Vũ | Dev/Docs | 102,0 | 65,7 | 155,25% |
| **Tổng** | | **328,5** | **328,5** | **100,00%** |

Công thức tính mức sử dụng nguồn lực:

**Mức tải = Demand E / Capacity mục tiêu × 100%**

Ví dụ đối với Tech Lead (trước cân bằng):

87,5 / 65,7 × 100% = **133,18%**.

### 2.3. Nhận xét kết quả

- Tổng nhu cầu PERT hiện tại là **328,5 giờ**, khớp với tổng Capacity mục tiêu **328,5 giờ** (`65,7 giờ/người`).
- Trước điều chỉnh, có **2 thành viên bị quá tải** vượt mức `65,7 giờ`: **Dev/Docs (Anh Vũ: 102,0 giờ, 155,25%)** và **Tech Lead (Việt Anh: 87,5 giờ, 133,18%)**; tổng phần vượt ngưỡng của 2 người là **58,1 giờ**.
- Ba thành viên còn lại (Hoài `41,3h`, Nam `57,2h`, Vân `40,5h`) đang dưới ngưỡng `65,7 giờ` với tổng quỹ giờ trống **58,1 giờ** (`24,4h + 8,5h + 25,2h`).
- Theo Demand còn lại khoảng 229,7 giờ trong 17 ngày lịch đến hạn 02/01/2027, nhóm vẫn theo dõi mục tiêu tăng cường **26–30 giờ/người/tuần trước Focus Factor** ở giai đoạn nước rút đã được nhóm trưởng duyệt và điều phối hỗ trợ theo lịch thực tế tại `01_co_cau_va_nang_luc_nguon_luc.md`.

**Lưu ý về cách hiểu:** Bảng trên dùng Capacity mục tiêu **65,7 giờ/người** (tổng `328,5 giờ`) để cân bằng tải toàn kỳ theo tổng Demand PERT hiện hành; tỷ lệ trên phản ánh tải theo phân công R trước khi điều phối hỗ trợ. Baseline PERT đã được nhóm trưởng duyệt; R báo PM khi khối lượng thực tế làm thay đổi estimate.

## 3. Phân tích tải công việc và điểm nghẽn nguồn lực (Resource Workload Analysis)

### 3.1. Phân tích tải công việc theo thành viên

Dựa trên kết quả PERT và Capacity mục tiêu `65,7 giờ/người`, bảng sau so sánh tải theo người R trước khi leveling:

| Thành viên | Demand (giờ) | Capacity mục tiêu (giờ) | Chênh lệch (Demand - Capacity) | Đánh giá |
|---|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài | 41,3 | 65,7 | -24,4 | Dưới ngưỡng (dư 24,4h) |
| Nguyễn Hải Nam | 57,2 | 65,7 | -8,5 | Dưới ngưỡng (dư 8,5h) |
| Dương Việt Anh | 87,5 | 65,7 | +21,8 | Quá tải (+21,8h) |
| Nguyễn Cẩm Vân | 40,5 | 65,7 | -25,2 | Dưới ngưỡng (dư 25,2h) |
| Nguyễn Lê Anh Vũ | 102,0 | 65,7 | +36,3 | Quá tải (+36,3h) |

Chênh lệch được tính theo công thức:

**Workload Gap = Demand - Capacity**

- Giá trị âm: Demand thấp hơn Capacity đã xác nhận.
- Giá trị dương: Demand vượt Capacity đã xác nhận.

### 3.2. Xác định các điểm nghẽn nguồn lực

Qua kết quả phân tích, nhóm nhận thấy một số vị trí có nguy cơ trở thành điểm nghẽn:

- **Tech Lead:** Đảm nhiệm nhiều công việc liên quan đến kiến trúc, thiết kế kỹ thuật, tích hợp hệ thống và xử lý các vấn đề kỹ thuật. Nếu phụ thuộc quá nhiều vào một thành viên, tiến độ phát triển có thể bị ảnh hưởng.
- **Dev/Docs:** Có Demand cao nhất trong nhóm. Các công việc phát triển giao diện, triển khai chức năng AI, kiểm thử tích hợp và tài liệu bàn giao có thể tạo áp lực lớn.
- **BA:** Phụ trách nghiên cứu, khảo sát và phân tích yêu cầu. Nếu các công việc này chậm hoàn thành, những giai đoạn thiết kế và phát triển tiếp theo có thể bị ảnh hưởng.
- **QA/Risk:** Đảm nhiệm kiểm thử và quản lý rủi ro. Nếu không đủ thời gian kiểm thử, chất lượng sản phẩm có thể bị ảnh hưởng.

### 3.3. Nhận định chung

Với tổng Demand `328,5 giờ` và Capacity mục tiêu `65,7 giờ/người`, có 2 vị trí bị quá tải là **Dev/Docs (`+36,3h`)** và **Tech Lead (`+21,8h`)**, với tổng mức vượt là **58,1 giờ**. Ba thành viên còn lại đang còn dư tổng cộng **58,1 giờ** (`Hoài 24,4h + Nam 8,5h + Vân 25,2h`).

Kết quả phân tích trước leveling phân bổ toàn bộ thời gian ước lượng của mỗi gói WBS cho người chịu trách nhiệm R. Nhóm trưởng đã duyệt nguyên tắc phân bổ hỗ trợ, giữ nguyên R cho tới khi có thay đổi được ghi nhận trong RACI và GitHub Projects. Phương án chuyển `58,1 giờ` từ 2 vị trí quá tải sang 3 thành viên còn dư capacity được trình bày cụ thể ở Mục 4.

## 4. Phương án cân bằng nguồn lực đã được duyệt (Resource Leveling)

### 4.1. Mục tiêu cân bằng nguồn lực

Việc cân bằng nguồn lực nhằm:
- Giảm tình trạng quá tải tại các vị trí có Demand vượt Capacity.
- Hạn chế phụ thuộc vào một thành viên trong các công việc quan trọng.
- Sử dụng hiệu quả thời gian và năng lực của các thành viên.
- Đảm bảo chất lượng sản phẩm và tiến độ thực hiện dự án.

### 4.2. Các phương án được nhóm trưởng duyệt

| Vấn đề | Phương án đề xuất | Kết quả kỳ vọng |
|---|---|---|
| Tech Lead có Demand cao | Bố trí thành viên khác hỗ trợ rà soát tài liệu kỹ thuật, chuẩn bị kiểm thử và ghi nhận lỗi dưới sự hướng dẫn của Tech Lead. | Giảm công việc hỗ trợ và hạn chế phụ thuộc vào một người. |
| Dev/Docs có Demand cao nhất | Chia nhỏ các công việc tài liệu, chuẩn bị dữ liệu kiểm thử và cập nhật hướng dẫn để các thành viên khác có thể phối hợp. | Giảm áp lực công việc phụ trợ cho Dev/Docs. |
| BA có nguy cơ quá tải | PM hỗ trợ điều phối khảo sát, tổng hợp lịch họp và thu thập ý kiến. | Hỗ trợ BA hoàn thành công việc đúng kế hoạch. |
| QA/Risk cần đảm bảo thời gian kiểm thử | Dev hỗ trợ kiểm thử hồi quy; Tech Lead hỗ trợ phân tích lỗi kỹ thuật. QA vẫn giữ vai trò kiểm soát chất lượng. | Tăng khả năng phát hiện và xử lý lỗi. |
| Tăng cường hỗ trợ theo mục tiêu 26–30 giờ/người/tuần | PM điều phối phần tài liệu, kiểm thử, chuẩn bị dữ liệu và rà soát kỹ thuật cho thành viên phù hợp; giữ nguyên R chính nếu chưa cập nhật RACI. | Tăng khả năng hoàn thành phần Demand còn lại trong thời hạn kế hoạch. |

> Nhóm trưởng đã duyệt các hướng hỗ trợ trên làm phương án leveling ngày 17/12/2026. Việc phê duyệt phương án không có nghĩa các Assignee/RACI đã đổi hoặc tải sau leveling đã được xác nhận; các đầu việc hỗ trợ cụ thể cần được ghi vào Issue và Project khi phân công.

### 4.3. Nguyên tắc điều chỉnh và phân công

Việc cân bằng nguồn lực cần tuân thủ các nguyên tắc:

1. Không tự ý thay đổi người chịu trách nhiệm R trong ma trận RACI khi chưa có sự thống nhất của nhóm.
2. Ưu tiên phân chia các công việc hỗ trợ, tài liệu và kiểm thử có thể thực hiện độc lập.
3. Các công việc kỹ thuật quan trọng cần có người phối hợp rà soát để hạn chế rủi ro phụ thuộc vào một thành viên.
4. Mọi thay đổi về phân công phải được cập nhật đồng bộ trong RACI, PERT và GitHub Projects.
5. Không cắt giảm các hoạt động kiểm thử, bảo mật và đánh giá chất lượng AI chỉ để giảm thời gian thực hiện.

### 4.4. Theo dõi hiệu quả cân bằng nguồn lực

Sau khi nhóm thống nhất phương án điều chỉnh, cần:
- Cập nhật lại thời gian ước lượng cho các công việc có thay đổi.
- Theo dõi số giờ thực tế của từng thành viên.
- So sánh Demand và Capacity sau điều chỉnh.
- Kiểm tra tiến độ các công việc có nguy cơ trở thành điểm nghẽn.
- Đánh giá lại phương án nếu một thành viên tiếp tục vượt Capacity.

**Trạng thái:** Phương án hỗ trợ đã được nhóm trưởng duyệt. Dưới đây là phương án điều chỉnh cụ thể nhằm chuyển **58,1 giờ** từ 2 vị trí quá tải (**Dương Việt Anh** và **Nguyễn Lê Anh Vũ**) sang 3 thành viên còn quỹ giờ, đưa cả 5 thành viên về **65,7 giờ (100,00% Utilization)** và không còn vị trí quá tải. Khi triển khai thực tế, nhóm cần xác nhận các WBS còn mở, chốt phần hỗ trợ cụ thể và cập nhật Assignee, RACI, PERT và GitHub Project.

### 4.5. Bảng cân bằng tải đề xuất (sau điều chỉnh)

| Thành viên | Demand hiện tại | Điều chỉnh đề xuất | Demand sau điều chỉnh | Capacity mục tiêu | Mức tải sau điều chỉnh | Trạng thái |
|---|---:|---|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài (PM) | 41,3h | Nhận 24,4h | 65,7h | 65,7h | 100,00% | Cân bằng |
| Nguyễn Hải Nam (BA) | 57,2h | Nhận 8,5h | 65,7h | 65,7h | 100,00% | Cân bằng |
| Dương Việt Anh (Tech Lead) | 87,5h | Chuyển 21,8h | 65,7h | 65,7h | 100,00% | Hết quá tải |
| Nguyễn Cẩm Vân (QA/Risk) | 40,5h | Nhận 25,2h | 65,7h | 65,7h | 100,00% | Cân bằng |
| Nguyễn Lê Anh Vũ (Dev/Docs) | 102,0h | Chuyển 36,3h | 65,7h | 65,7h | 100,00% | Hết quá tải |
| **Tổng** | **328,5h** | **Chuyển/Nhận 58,1h** | **328,5h** | **328,5h** | **100,00%** | **Không còn quá tải** |

**Phân bổ phần việc hỗ trợ theo kỹ năng (chỉ chuyển phần việc còn chưa làm, không chuyển ngược phần đã hoàn thành):**

- **Việt Anh → Nam (`8,5h`):** hỗ trợ nghiên cứu, so sánh và ghi tài liệu về kiến trúc/công nghệ ở các WBS `1.3.3–1.3.4` (`#15–#16`). Việt Anh vẫn giữ quyết định kỹ thuật.
- **Việt Anh → Vân (`13,3h`):** chuẩn bị kịch bản kiểm tra lỗi API, quota và chất lượng đầu ra AI ở `1.4.4–1.4.7` (`#20–#23`). Việt Anh vẫn phụ trách phần tích hợp.
- **Anh Vũ → Hoài (`24,4h`):** chuyển phần soạn báo cáo, slide, kịch bản demo và bàn giao ở `1.5.4` (`#28`), cùng phần rà tiêu chí chấp nhận giao diện.
- **Anh Vũ → Vân (`11,9h`):** chuyển phần chuẩn bị và lưu minh chứng kiểm tra giao diện, đầu ra AI, thao tác lưu/chỉnh sửa ở `1.4.2–1.4.6` (`#18–#22`). Vân kiểm tra chất lượng; Anh Vũ vẫn xử lý mã nguồn.

> **Lưu ý:** Phương án trên đưa mỗi người về **100,00% Utilization** theo tổng Capacity mục tiêu `328,5 giờ` (`65,7 giờ/người`). Đây là mức sát trần, chưa có phần dự phòng; khi triển khai thực tế cần đối chiếu trạng thái các WBS còn mở, chốt giờ hỗ trợ cụ thể và cập nhật RACI, Assignees/Estimate/Date trên GitHub Project.

### 4.6. Điều kiện áp dụng

Triển khai phương án theo mục tiêu kế hoạch đã duyệt; PM ghi nhận giờ khả dụng thực tế và điều chỉnh lịch/đầu việc nếu thành viên không đáp ứng được mức mục tiêu.

## 5. Theo dõi, kiểm soát và kết luận nguồn lực (Resource Monitoring & Control)

### 5.1. Theo dõi nguồn lực

Nhóm cần thường xuyên theo dõi tình hình sử dụng nguồn lực trong quá trình thực hiện dự án thông qua các tiêu chí:

- Số giờ làm việc thực tế của từng thành viên.
- Khối lượng công việc đã hoàn thành và còn lại.
- Tiến độ thực hiện so với kế hoạch ban đầu.
- Tình trạng quá tải hoặc thời gian chưa được sử dụng hết của từng thành viên.

### 5.2. Kiểm soát và điều chỉnh

Khi phát hiện công việc bị chậm tiến độ hoặc thành viên bị quá tải, nhóm cần:

- Xác định nguyên nhân gây ra tình trạng quá tải.
- Trao đổi với các thành viên liên quan để thống nhất phương án hỗ trợ.
- Điều chỉnh thứ tự ưu tiên công việc khi cần thiết.
- Cập nhật lại bảng phân công, ước lượng PERT và GitHub Projects nếu có thay đổi được nhóm thống nhất.

### 5.3. Theo dõi và cập nhật khi triển khai

Baseline PERT, Capacity và phương án hỗ trợ đã được nhóm trưởng duyệt. Trong triển khai, PM theo dõi và cập nhật các dữ liệu vận hành sau:

- Thời gian rảnh thực tế của từng thành viên.
- Năng lực và mức độ phù hợp của từng thành viên với công việc được giao.
- Số giờ thực tế cần thiết để hoàn thành từng gói công việc.
- Sự thống nhất giữa danh sách công việc trong WBS và GitHub Projects.

### 5.4. Kết luận

Qua đánh giá, tổng Demand PERT baseline được duyệt là **328,5 giờ**. Theo mô hình Capacity mục tiêu **65,7 giờ/người** (tổng **328,5 giờ**), trước điều chỉnh có 2 thành viên bị quá tải là **Dương Việt Anh** (`87,5h`, vượt `+21,8h`) và **Nguyễn Lê Anh Vũ** (`102,0h`, vượt `+36,3h`). Sau khi áp dụng phương án chuyển **58,1 giờ** công việc hỗ trợ sang Hoài (`24,4h`), Nam (`8,5h`) và Vân (`25,2h`), cả 5 thành viên đạt mức **65,7 giờ (100,00% Utilization)** và không còn vị trí nào bị quá tải.

PM theo dõi giờ thực tế và mức độ hỗ trợ so với phương án đã duyệt; nếu capacity thực tế không đạt mục tiêu, báo nhóm trưởng để điều chỉnh lịch hoặc phạm vi và cập nhật các tài liệu liên quan.

## 6. Tiêu chí đánh giá hiệu quả cân bằng nguồn lực (Resource Leveling Evaluation)

### 6.1. Các tiêu chí đánh giá

Hiệu quả của phương án cân bằng nguồn lực được đánh giá dựa trên các tiêu chí sau:

- **Mức độ cân bằng khối lượng công việc:** Khối lượng công việc được phân bổ phù hợp hơn với quỹ giờ khả dụng của từng thành viên.
- **Tiến độ thực hiện:** Các công việc được hoàn thành theo kế hoạch đã thống nhất.
- **Mức độ sử dụng nguồn lực:** Hạn chế tình trạng một số thành viên quá tải trong khi thành viên khác còn nhiều thời gian trống.
- **Chất lượng sản phẩm:** Việc điều chỉnh phân công không làm giảm chất lượng kiểm thử, tài liệu và sản phẩm AI.
- **Khả năng phối hợp:** Các thành viên nắm rõ nhiệm vụ, trách nhiệm và thời hạn hoàn thành.

### 6.2. Cách đánh giá

Nhóm thực hiện đánh giá bằng cách:

1. So sánh số giờ thực tế với số giờ ước lượng ban đầu theo PERT.
2. Đối chiếu khối lượng công việc đã hoàn thành với kế hoạch trên GitHub Projects.
3. Ghi nhận các công việc bị chậm, phát sinh hoặc cần hỗ trợ.
4. Lấy ý kiến thành viên về mức độ phù hợp của việc phân công.
5. Cập nhật phương án cân bằng nguồn lực nếu kết quả thực tế chưa đáp ứng kế hoạch.

### 6.3. Kết quả kỳ vọng

Sau khi áp dụng phương án cân bằng nguồn lực, nhóm kỳ vọng:

- Khối lượng công việc giữa các thành viên được phân bổ hợp lý hơn.
- Giảm nguy cơ quá tải tại các vị trí có nhu cầu công việc cao.
- Tận dụng tốt hơn quỹ giờ khả dụng của nhóm.
- Cải thiện khả năng phối hợp và kiểm soát tiến độ.
- Đảm bảo chất lượng đầu ra của dự án.

Các kết quả trên được xây dựng trên bảng cân bằng đề xuất ở Mục 4.5 (`65,7 giờ/người`, `100,00% Utilization` sát trần chưa gồm dự phòng) và cần được xác nhận bằng số liệu thực tế sau khi chốt phân công hỗ trợ, RACI và GitHub Project.

## 7. Rủi ro và biện pháp ứng phó trong quản lý nguồn lực (Resource Management Risks)

### 7.1. Các rủi ro có thể xảy ra

| Rủi ro | Ảnh hưởng đến dự án |
|---|---|
| Thành viên không đủ thời gian tham gia | Công việc bị chậm tiến độ. |
| Ước lượng thời gian chưa chính xác | Khối lượng công việc thực tế vượt kế hoạch. |
| Phân công công việc chưa hợp lý | Một số thành viên bị quá tải. |
| Thành viên thiếu kinh nghiệm ở một số nhiệm vụ | Thời gian thực hiện kéo dài, chất lượng chưa đảm bảo. |
| Công việc phát sinh ngoài kế hoạch | Tăng nhu cầu nhân lực và thời gian. |

### 7.2. Biện pháp ứng phó

- **Thiếu thời gian:** Trao đổi sớm trong nhóm để điều chỉnh thứ tự ưu tiên và thời hạn công việc.
- **Ước lượng chưa chính xác:** Cập nhật lại số giờ dự kiến dựa trên kết quả thực hiện thực tế.
- **Phân công chưa hợp lý:** Xem xét chia sẻ hoặc điều chỉnh nhiệm vụ khi các thành viên thống nhất.
- **Thiếu kinh nghiệm:** Tổ chức trao đổi, hướng dẫn và hỗ trợ giữa các thành viên.
- **Phát sinh công việc:** Đánh giá mức độ cần thiết, bổ sung vào WBS và cập nhật kế hoạch nếu được nhóm phê duyệt.

### 7.3. Nguyên tắc xử lý rủi ro

Nhóm cần chủ động phát hiện rủi ro, trao đổi khi có vấn đề và ghi nhận các thay đổi trong GitHub Projects. Những thay đổi liên quan đến trách nhiệm chính, thời gian và phạm vi công việc phải được các thành viên liên quan thống nhất trước khi thực hiện.

### 7.4. Kết luận

Việc nhận diện và có phương án ứng phó với rủi ro nguồn lực giúp nhóm hạn chế tình trạng chậm tiến độ, quá tải và giảm chất lượng sản phẩm. Nhóm cần theo dõi thường xuyên để kịp thời điều chỉnh kế hoạch phù hợp với tình hình thực tế.

## 8. Tổng kết và tài liệu tham chiếu (Summary & References)

### 8.1. Tổng kết đánh giá nguồn lực

Qua quá trình đánh giá, nhóm đã xác định được nhu cầu nhân lực, quỹ giờ khả dụng, tình trạng phân bổ công việc và các điểm nghẽn nguồn lực của dự án.

Kết quả ước lượng ban đầu cho thấy:

- Tổng nhu cầu công việc: **328,5 giờ** theo tổng PERT cập nhật.
- Capacity mục tiêu cân bằng tải toàn kỳ: **328,5 giờ** (`65,7 giờ/người × 5 thành viên`).
- Trước điều chỉnh: 2 vị trí quá tải là **Tech Lead (`87,5h`, `+21,8h`)** và **Dev/Docs (`102,0h`, `+36,3h`)**; 3 thành viên còn lại dưới ngưỡng (`Hoài 41,3h`, `Nam 57,2h`, `Vân 40,5h`).
- Sau điều chỉnh theo phương án chuyển `58,1 giờ` hỗ trợ (Mục 4.5): cả 5 thành viên đều ở mức **65,7 giờ (`100,00% Utilization`)**, không còn vị trí quá tải.

Vì vậy, nhóm cần tiếp tục xác nhận thời gian thực tế của từng thành viên và thống nhất phương án cân bằng nguồn lực trước khi triển khai.

### 8.2. Các nội dung cần tiếp tục hoàn thiện

- Xác nhận quỹ giờ khả dụng của từng thành viên.
- Rà soát lại ước lượng PERT khi có số liệu thực tế.
- Thống nhất việc điều chỉnh phân công giữa các thành viên.
- Đồng bộ WBS, RACI và GitHub Projects.
- Theo dõi tiến độ và cập nhật số giờ thực tế trong quá trình thực hiện.

### 8.3. Tài liệu tham chiếu

1. Tài liệu Task01 – Phạm vi dự án và cấu trúc phân rã công việc (WBS).
2. Tài liệu Task02 – Bảng ước lượng PERT theo WBS.
3. Báo cáo ánh xạ WBS với GitHub Projects.
4. Bảng phân công trách nhiệm RACI của nhóm.
5. GitHub Projects – Theo dõi công việc và tiến độ dự án.

Các tài liệu trên được sử dụng làm căn cứ đối chiếu và cập nhật trong quá trình quản lý nguồn lực.
