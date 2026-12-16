<
thực hiện theo yêu cầu task03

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

Theo kịch bản lập kế hoạch tại file `01_co_cau_va_nang_luc_nguon_luc.md`, thời gian dự án là 6 tuần, mức rảnh trung bình giả định 6 giờ/tuần/người và Focus Factor = 0,75. Mức 6 giờ/tuần đã được xem là trung bình qua tuần thi và các ngày học; cần thay bằng số thực tế từng thành viên xác nhận.

Capacity kịch bản của mỗi thành viên:

6 × 6 × 0,75 = **27 giờ/người**.

Riêng Nguyễn Hải Nam đã xác nhận ngày 15/12/2026 tổng giờ rảnh cả dự án là 30 giờ: 30 × 0,75 = **22,5 giờ**.

### 2.2. Bảng Demand và Capacity

| Thành viên | Vai trò | Demand E (giờ) | Capacity kịch bản (giờ) | Utilization kịch bản |
|---|---|---:|---:|---:|
| Nguyễn Thị Thu Hoài | PM | 33,3 | 27 | 123,3% |
| Nguyễn Hải Nam | BA | 57,2 | 22,5 (đã xác nhận) | 254,2% |
| Dương Việt Anh | Tech Lead | 87,5 | 27 | 324,1% |
| Nguyễn Cẩm Vân | QA/Risk | 40,5 (PERT đã xác nhận) | 27 (đã xác nhận) | 150,0% |
| Nguyễn Lê Anh Vũ | Dev/Docs | 102,0 | 27 | 377,8% |
| **Tổng** | | **320,5** | **130,5** | **245,6%** |

Công thức tính mức sử dụng nguồn lực:

**Utilization = Demand E / Available Hours × 100%**

Ví dụ đối với Tech Lead:

87,5 / 27 × 100% = **324,1%**.

### 2.3. Nhận xét kết quả

- Tổng nhu cầu PERT hiện tại là 320,5 giờ; tổng Capacity theo kịch bản 6 tuần là 130,5 giờ, thiếu 190,0 giờ.
- Tất cả thành viên đều vượt 100% Utilization theo kịch bản này; Dev/Docs và Tech Lead có mức cao nhất.
- Đây là cảnh báo về độ vênh giữa ước lượng PERT và giờ rảnh giả định hoặc đã xác nhận. Dữ liệu PERT của Nguyễn Hải Nam và Nguyễn Cẩm Vân đã được xác nhận; ba thành viên còn lại vẫn cần xác nhận O/M/P hoặc số liệu ước lượng. Capacity của Cẩm Vân đã được xác nhận là 27 giờ cả giai đoạn; Capacity của ba thành viên còn lại vẫn là kịch bản.

**Lưu ý về độ tin cậy:** Các tỷ lệ trên chỉ là kết quả phân tích theo Capacity giả định, chưa phải số liệu thực tế đã được các thành viên xác nhận. PERT hiện phân bổ toàn bộ E của mỗi gói cho người giữ vai trò R, kể cả phần công việc có phối hợp, nên tải của từng người có thể đang được tính theo hướng thận trọng. Cần xác nhận lại giờ rảnh, Focus Factor và O/M/P trước khi chốt Resource Baseline.

## 3. Phân tích tải công việc và điểm nghẽn nguồn lực (Resource Workload Analysis)

### 3.1. Phân tích tải công việc theo thành viên

Dựa trên kết quả ước lượng PERT và Capacity giả định, tải công việc của các thành viên được đánh giá như sau:

| Thành viên | Demand (giờ) | Capacity kịch bản (giờ) | Chênh lệch (Demand - Capacity) | Đánh giá theo kịch bản |
|---|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài | 33,3 | 27 | +6,3 | Vượt capacity kịch bản |
| Nguyễn Hải Nam | 57,2 | 22,5 | +34,7 | Vượt capacity (capacity đã xác nhận) |
| Dương Việt Anh | 87,5 | 27 | +60,5 | Vượt capacity kịch bản cao |
| Nguyễn Cẩm Vân | 40,5 | 27 | +13,5 | PERT đã xác nhận; vượt capacity |
| Nguyễn Lê Anh Vũ | 102,0 | 27 | +75,0 | Vượt capacity kịch bản cao nhất |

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

Kết quả phân tích cho thấy Demand cao hơn Capacity theo kịch bản 6 tuần. Đặc biệt, Tech Lead và Dev/Docs có chênh lệch lớn nhất. So với kịch bản 10 tuần cũ, capacity giảm từ 45 xuống 27 giờ/người do lịch thời gian được cập nhật; số giờ rảnh trung bình 6 giờ/tuần vẫn cần từng người xác nhận.

Tuy nhiên, đây mới là kết quả phân tích sơ bộ dựa trên việc phân bổ toàn bộ thời gian ước lượng của mỗi gói WBS cho người chịu trách nhiệm R. Trước khi đưa ra quyết định điều chỉnh, nhóm cần xác nhận lại thời gian thực tế, mức độ tham gia của các thành viên phối hợp và phạm vi công việc theo RACI.

Việc xác định điểm nghẽn là cơ sở để đề xuất phương án cân bằng nguồn lực ở phần tiếp theo. Chưa có số liệu sau leveling vì nhóm chưa chốt giờ khả dụng thực tế hoặc thay đổi phân công RACI.

## 4. Đề xuất phương án cân bằng nguồn lực (Resource Leveling)

### 4.1. Mục tiêu cân bằng nguồn lực

Việc cân bằng nguồn lực nhằm:
- Giảm tình trạng quá tải tại các vị trí có Demand vượt Capacity.
- Hạn chế phụ thuộc vào một thành viên trong các công việc quan trọng.
- Sử dụng hiệu quả thời gian và năng lực của các thành viên.
- Đảm bảo chất lượng sản phẩm và tiến độ thực hiện dự án.

### 4.2. Các phương án đề xuất

| Vấn đề | Phương án đề xuất | Kết quả kỳ vọng |
|---|---|---|
| Tech Lead có Demand cao | Bố trí thành viên khác hỗ trợ rà soát tài liệu kỹ thuật, chuẩn bị kiểm thử và ghi nhận lỗi dưới sự hướng dẫn của Tech Lead. | Giảm công việc hỗ trợ và hạn chế phụ thuộc vào một người. |
| Dev/Docs có Demand cao nhất | Chia nhỏ các công việc tài liệu, chuẩn bị dữ liệu kiểm thử và cập nhật hướng dẫn để các thành viên khác có thể phối hợp. | Giảm áp lực công việc phụ trợ cho Dev/Docs. |
| BA có nguy cơ quá tải | PM hỗ trợ điều phối khảo sát, tổng hợp lịch họp và thu thập ý kiến. | Hỗ trợ BA hoàn thành công việc đúng kế hoạch. |
| QA/Risk cần đảm bảo thời gian kiểm thử | Dev hỗ trợ kiểm thử hồi quy; Tech Lead hỗ trợ phân tích lỗi kỹ thuật. QA vẫn giữ vai trò kiểm soát chất lượng. | Tăng khả năng phát hiện và xử lý lỗi. |
| Một số thành viên còn Capacity theo kịch bản | Xem xét giao thêm các nhiệm vụ hỗ trợ phù hợp với kỹ năng và thời gian thực tế sau khi nhóm thống nhất. | Tận dụng tốt hơn nguồn lực hiện có. |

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

**Lưu ý:** Các nội dung trên là phương án đề xuất, chưa phải quyết định phân công chính thức. Việc điều chỉnh chỉ được thực hiện sau khi các thành viên thống nhất.

### 4.5. Điều kiện áp dụng

Các phương án cân bằng nguồn lực chỉ được triển khai sau khi các thành viên thống nhất về thời gian, năng lực và phạm vi công việc được điều chỉnh.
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

### 5.3. Các vấn đề cần xác nhận

Một số thông tin cần được nhóm tiếp tục xác nhận để hoàn thiện kế hoạch nguồn lực:

- Thời gian rảnh thực tế của từng thành viên.
- Năng lực và mức độ phù hợp của từng thành viên với công việc được giao.
- Số giờ thực tế cần thiết để hoàn thành từng gói công việc.
- Sự thống nhất giữa danh sách công việc trong WBS và GitHub Projects.

### 5.4. Kết luận

Qua đánh giá, tổng nhu cầu PERT là 320,5 giờ, trong khi Capacity theo kịch bản hiện tại là 130,5 giờ (4 người × 27 giờ theo giả định 6 tuần × 6 giờ/tuần × 0,75, cộng 22,5 giờ Nam đã xác nhận). Chênh lệch là 190,0 giờ. Kết quả chỉ phản ánh kịch bản, chưa phải dự báo cuối cùng vì giờ rảnh thực tế và PERT của các R chưa được xác nhận đầy đủ.

Nhóm cần xác nhận lại quỹ giờ thực tế, xem xét phương án cân bằng nguồn lực và thường xuyên theo dõi tiến độ để đảm bảo dự án được thực hiện hiệu quả.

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

- Tổng nhu cầu công việc: 320,5 giờ theo tổng PERT cập nhật.
- Quỹ giờ khả dụng theo kịch bản: 130,5 giờ (27 giờ/người × 4 người + 22,5 giờ của Nam đã xác nhận).
- Phần thiếu hụt theo kịch bản: 190,0 giờ.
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
