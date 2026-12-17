# 03. Đánh giá và cân bằng nguồn lực

- **Người phụ trách:** Dương Việt Anh (Tech Lead)
- **Căn cứ:** WBS/RACI Task01, PERT Task03 (`02_bang_uoc_luong_pert_wbs.md`) và capacity toàn kỳ đã xác nhận trong `01_co_cau_va_nang_luc_nguon_luc.md`.

> **Trạng thái:** Cập nhật ngày 17/12/2026 theo capacity đã xác nhận của các thành viên tại `01_co_cau_va_nang_luc_nguon_luc.md` (Dương Việt Anh cập nhật mức 28 giờ/tuần, tương ứng 126,0 giờ hiệu dụng; tổng Capacity toàn kỳ là 229,5 giờ). Các phương án hỗ trợ/leveling và mục tiêu điều phối chặng còn lại giữ theo nội dung đã duyệt; chưa có bảng tải sau leveling do chưa ghi phân công hỗ trợ cụ thể vào Issue/RACI.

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

Theo capacity toàn kỳ đã được các thành viên xác nhận tại file `01_co_cau_va_nang_luc_nguon_luc.md`, mỗi người có số giờ/tuần khác nhau; Focus Factor thống nhất là 0,75. Không dùng một mức 6 giờ/tuần chung cho toàn nhóm.

Capacity hiệu dụng toàn kỳ theo thành viên:

- Hoài: 6 giờ/tuần × 6 tuần × 0,75 = **27,0 giờ**.
- Nam: 30 giờ toàn kỳ × 0,75 = **22,5 giờ**.
- Việt Anh: 28 giờ/tuần × 6 tuần × 0,75 = **126,0 giờ**.
- Vân: 6 giờ/tuần × 6 tuần × 0,75 = **27,0 giờ**.
- Anh Vũ: 6 giờ/tuần × 6 tuần × 0,75 = **27,0 giờ**.
- **Tổng Capacity toàn kỳ: 229,5 giờ.**

### 2.2. Bảng Demand và Capacity

| Thành viên | Vai trò | Demand E (giờ) | Capacity toàn kỳ đã xác nhận (giờ) | Mức tải so với capacity |
|---|---|---:|---:|---:|
| Nguyễn Thị Thu Hoài | PM | 41,3 | 27,0 | 152,96% |
| Nguyễn Hải Nam | BA | 57,2 | 22,5 | 254,22% |
| Dương Việt Anh | Tech Lead | 87,5 | 126,0 | 69,44% |
| Nguyễn Cẩm Vân | QA/Risk | 40,5 | 27,0 | 150,00% |
| Nguyễn Lê Anh Vũ | Dev/Docs | 102,0 | 27,0 | 377,78% |
| **Tổng** | | **328,5** | **229,5** | **143,14%** |

Công thức tính mức sử dụng nguồn lực:

**Mức tải = Demand E / Capacity hiệu dụng toàn kỳ × 100%**

Ví dụ đối với Tech Lead:

87,5 / 126,0 × 100% = **69,44%**.

### 2.3. Nhận xét kết quả

Theo Demand còn lại khoảng 229,7 giờ trong 17 ngày lịch đến hạn 02/01/2027, nhóm cần bố trí bình quân **26–30 giờ/người/tuần trước Focus Factor** để hoàn thành phần còn lại và dự phòng khoảng 15%. Phép quy đổi chia đều 229,7 giờ (hoặc khoảng 264,2 giờ gồm dự phòng) cho 5 thành viên trong khoảng 17/7 tuần, sau đó tính Focus Factor 0,75: nhu cầu xấp xỉ 25,2–29,0 giờ/người/tuần. Nhóm trưởng đã duyệt đây là **mục tiêu kế hoạch cấp nhóm**; nó không thay đổi Capacity toàn kỳ đã xác nhận là 229,5 giờ và không tự tạo cam kết giờ cá nhân. PM điều phối việc hỗ trợ và theo dõi khả năng thực hiện theo mục tiêu này.

- Tổng nhu cầu PERT hiện tại là 328,5 giờ; tổng Capacity hiệu dụng toàn kỳ đã xác nhận là 229,5 giờ, chênh lệch thiếu 99,0 giờ.
- Tất cả thành viên trừ Tech Lead (69,44%) đều vượt 100% mức tải so với Capacity toàn kỳ đã xác nhận; Dev/Docs và BA có mức cao nhất.
- Đây là cảnh báo về độ vênh giữa Demand PERT 328,5 giờ và Capacity toàn kỳ 229,5 giờ đã xác nhận. Mức sử dụng chung là 143,14%; cần xem kết quả này là tín hiệu thiếu capacity tổng thể, không phải bằng chứng rằng nhóm đã cân bằng tải.

**Lưu ý về cách hiểu:** Các tỷ lệ so sánh dùng Capacity toàn kỳ đã được nhóm trưởng duyệt trong tệp `01`, sau khi áp dụng Focus Factor 0,75. Đây là tải theo baseline phân công R hiện hành, trước khi áp dụng các hoạt động hỗ trợ; PERT tính toàn bộ E cho người R kể cả gói có phối hợp nên tải cá nhân có thể đang được tính theo hướng thận trọng. Baseline PERT đã được nhóm trưởng duyệt; R báo PM khi khối lượng thực tế làm thay đổi estimate.

## 3. Phân tích tải công việc và điểm nghẽn nguồn lực (Resource Workload Analysis)

### 3.1. Phân tích tải công việc theo thành viên

Dựa trên kết quả PERT và Capacity hiệu dụng toàn kỳ đã xác nhận, bảng sau so sánh tải theo người R; đây chưa phải bảng sau khi leveling:

| Thành viên | Demand (giờ) | Capacity toàn kỳ (giờ) | Chênh lệch (Demand - Capacity) | Đánh giá |
|---|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài | 41,3 | 27,0 | +14,3 | Vượt capacity |
| Nguyễn Hải Nam | 57,2 | 22,5 | +34,7 | Vượt capacity |
| Dương Việt Anh | 87,5 | 126,0 | -38,5 | Trong capacity (dư 38,5h) |
| Nguyễn Cẩm Vân | 40,5 | 27,0 | +13,5 | Vượt capacity |
| Nguyễn Lê Anh Vũ | 102,0 | 27,0 | +75,0 | Vượt capacity |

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

Demand của cả 26 gói cao hơn Capacity toàn kỳ 229,5 giờ. Dev/Docs và BA có khoảng thiếu lớn nhất theo phân công R. Nhóm trưởng đã duyệt mục tiêu điều phối 26–30 giờ/người/tuần cho giai đoạn còn lại; PM theo dõi việc bố trí hỗ trợ và cập nhật năng lực thực tế trong quá trình thực hiện.

Kết quả phân tích phân bổ toàn bộ thời gian ước lượng của mỗi gói WBS cho người chịu trách nhiệm R. Nhóm trưởng đã duyệt nguyên tắc phân bổ hỗ trợ, giữ nguyên R cho tới khi có thay đổi được ghi nhận trong RACI và GitHub Projects.

Việc xác định điểm nghẽn là cơ sở cho phương án cân bằng nguồn lực ở phần tiếp theo. Báo cáo chưa đưa số liệu sau leveling vì các thay đổi hỗ trợ/Assignee chưa được ghi thành phân công cụ thể và cập nhật vào RACI, GitHub Projects.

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

**Trạng thái:** Phương án hỗ trợ đã được nhóm trưởng duyệt. Khi giao một đầu việc cụ thể hoặc thay đổi người R, cập nhật Assignee, RACI, PERT và Project để phản ánh phân công thực tế.

### 4.5. Điều kiện áp dụng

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

Qua đánh giá, tổng Demand PERT baseline được duyệt là 328,5 giờ và Capacity hiệu dụng toàn kỳ là 229,5 giờ (Hoài 27,0h + Nam 22,5h + Việt Anh 126,0h + Vân 27,0h + Anh Vũ 27,0h). Chênh lệch trước hỗ trợ là 99,0 giờ. Nhóm trưởng đã duyệt phương án leveling và mục tiêu tăng cường 26–30 giờ/người/tuần ở giai đoạn còn lại; PM tiếp tục phân công cụ thể và cập nhật số liệu sau hỗ trợ để theo dõi tiến độ.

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

Các kết quả trên là mục tiêu kỳ vọng, cần được xác nhận bằng số liệu thực tế trong quá trình thực hiện dự án. Chưa có bảng kết quả sau leveling; không ghi rằng tải đã được cân bằng.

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

- Tổng nhu cầu công việc: 328,5 giờ theo tổng PERT cập nhật.
- Capacity hiệu dụng toàn kỳ đã xác nhận: 229,5 giờ (Hoài 27,0h + Nam 22,5h + Việt Anh 126,0h + Vân 27,0h + Anh Vũ 27,0h).
- Chênh lệch giữa Demand toàn kỳ và Capacity đã xác nhận: 99,0 giờ.
- Một số vị trí có khối lượng công việc vượt quá năng lực dự kiến.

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
