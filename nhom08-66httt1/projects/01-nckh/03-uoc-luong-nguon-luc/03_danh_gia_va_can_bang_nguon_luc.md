# 03. Đánh giá và cân bằng nguồn lực

- **Người phụ trách:** Dương Việt Anh (Tech Lead)
- **Căn cứ:** WBS/RACI Task01, PERT Task03 (`02_bang_uoc_luong_pert_wbs.md`) và Capacity kế hoạch toàn kỳ trong `01_co_cau_va_nang_luc_nguon_luc.md`.

> **Trạng thái:** Báo cáo dùng quy ước **12 tuần kế hoạch (84 ngày)** để xấp xỉ 3 tháng; chưa gắn với ngày bắt đầu/kết thúc lịch cụ thể. Giờ rảnh/tuần lần lượt là Hoài 8h (**đã xác nhận 31/12/2026**), Nam 10h, Việt Anh 9,73h, Vân 8h và Anh Vũ 11,34h (4 thành viên còn lại vẫn là giả định kế hoạch chưa xác nhận theo lịch cá nhân). Với Focus Factor 0,75, Capacity kế hoạch là Hoài 72h (đã xác nhận), Nam 90h, Việt Anh 87,57h, Vân 72h và Anh Vũ 102,06h; tổng **423,63 giờ**. Demand PERT baseline là **328,5 giờ**. Bảng dưới đây là đánh giá trước khi có xác nhận Capacity của đủ 5 thành viên và trước khi áp dụng leveling.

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

Quỹ giờ khả dụng kế hoạch (Capacity) được tính theo công thức:

**Available Hours = Số tuần × Giờ rảnh mỗi tuần × Focus Factor**

Theo quy ước 12 tuần, Capacity kế hoạch từng người được tính bằng `Giờ rảnh/tuần × 12 tuần × Focus Factor 0,75`. Đây là phép tính theo kịch bản, không phải xác nhận lịch rảnh thực tế. Khi có ngày lịch cụ thể, PM phải thay 12 tuần bằng số tuần/ngày khả dụng của baseline Task04 và tính lại:

Capacity kế hoạch toàn kỳ theo giả định hiện tại:

- Hoài: **72 giờ**.
- Nam: **90 giờ**.
- Việt Anh: **87,57 giờ**.
- Vân: **72 giờ**.
- Anh Vũ: **102,06 giờ**.
- **Tổng Capacity kế hoạch toàn kỳ: 423,63 giờ.**

### 2.2. Bảng Demand và Capacity (trước cân bằng)

| Thành viên | Vai trò | Demand E (giờ) | Capacity kế hoạch (giờ) | Mức tải trước cân bằng |
|---|---|---:|---:|---:|
| Nguyễn Thị Thu Hoài | PM | 41,3 | 72 | 57,36% |
| Nguyễn Hải Nam | BA | 57,2 | 90 | 63,56% |
| Dương Việt Anh | Tech Lead | 87,5 | 87,57 | 99,92% |
| Nguyễn Cẩm Vân | QA/Risk | 40,5 | 72 | 56,25% |
| Nguyễn Lê Anh Vũ | Dev/Docs | 102,0 | 102,06 | 99,94% |
| **Tổng** | | **328,5** | **423,63** | **77,54%** |

Công thức tính mức sử dụng nguồn lực:

**Mức tải = Demand E / Capacity kế hoạch × 100%**

Ví dụ đối với Dev/Docs:

102,0 / 102,06 × 100% = **99,94%**.

### 2.3. Nhận xét kết quả trước cân bằng tải

- Tổng nhu cầu PERT hiện tại là **328,5 giờ**, thấp hơn tổng Capacity kế hoạch **423,63 giờ**.
- Theo các giả định trong bảng, không thành viên nào vượt Capacity; tuy nhiên Việt Anh và Anh Vũ đã sử dụng lần lượt **99,92%** và **99,94%**, còn Hoài **57,36%** và Vân **56,25%**.
- Tổng Capacity còn lại theo phân công R là **95,13 giờ**.
- Chênh lệch mức tải cao nhất–thấp nhất là **43,69 điểm phần trăm** (`99,94% − 56,25%`). Vì vậy, kết luận “không vượt Capacity” không đồng nghĩa “đã cân bằng tải”; chênh lệch này vượt ngưỡng khuyến nghị 20 điểm phần trăm trong hướng dẫn Task03.
- Đánh giá này dùng Demand và Capacity **toàn kỳ**; không thay thế phép tính theo từng Milestone. Demand còn lại ở phiên bản trước không được trộn vào baseline PERT toàn kỳ.

**Lưu ý về cách hiểu:** Bảng dùng Capacity kế hoạch theo quy ước 12 tuần và phản ánh tải theo R **trước khi điều phối hỗ trợ**. Các con số chưa được xác nhận theo lịch cá nhân và chưa phải kết quả sau leveling. Baseline PERT đã được nhóm trưởng duyệt; R báo PM khi khối lượng thực tế làm thay đổi estimate.

### 2.4. Demand theo Milestone và dữ liệu còn thiếu để tính Capacity giai đoạn

Các Milestone dưới đây được ánh xạ theo WBS cấp 2. Demand theo R được cộng từ 26 dòng PERT chưa làm tròn; số hiển thị làm tròn hai chữ số. Task04 hiện dùng thời lượng dự án **3 tháng**; bảng Capacity toàn kỳ ở đây dùng quy ước 12 tuần. Khi có ngày bắt đầu/kết thúc mới của Task04, PM cần tính lại Capacity theo số ngày/tuần khả dụng chính xác. Chưa có lịch Start/Target Date và lịch khả dụng đã xác nhận cho từng thành viên ở từng Milestone, nên chưa thể tính Capacity giai đoạn hoặc kết luận tải theo Milestone.

| Milestone/WBS | Hoài (h) | Nam (h) | Việt Anh (h) | Vân (h) | Anh Vũ (h) | Demand (h) | Capacity theo giai đoạn |
|---|---:|---:|---:|---:|---:|---:|---|
| `1.1` Khởi tạo và quản lý phạm vi | 41,33 | 9,17 | 12,33 | 8,17 | 11,33 | 82,33 | Chưa tính: cần ngày Milestone và lịch khả dụng từng người |
| `1.2` Nghiên cứu và đặc tả yêu cầu | 0 | 40,67 | 0 | 0 | 0 | 40,67 | Chưa tính: cần ngày Milestone và lịch khả dụng từng người |
| `1.3` Phân tích và thiết kế giải pháp | 0 | 7,33 | 20,50 | 0 | 12,33 | 40,17 | Chưa tính: cần ngày Milestone và lịch khả dụng từng người |
| `1.4` Xây dựng prototype Web tích hợp AI | 0 | 0 | 54,67 | 0 | 55,33 | 110,00 | Chưa tính: cần ngày Milestone và lịch khả dụng từng người |
| `1.5` Kiểm thử, đánh giá và bàn giao | 0 | 0 | 0 | 32,33 | 23,00 | 55,33 | Chưa tính: cần ngày Milestone và lịch khả dụng từng người |
| **Tổng** | **41,33** | **57,17** | **87,50** | **40,50** | **102,00** | **328,50** | **423,63h chỉ là Capacity toàn kỳ theo giả định 12 tuần** |

Các tổng theo Milestone có thể lệch 0,1 giờ so với bảng tổng WBS cấp 2 do hiển thị làm tròn; phép cộng baseline dùng E chưa làm tròn. Để hoàn tất kiểm tra theo Milestone, PM cần dùng ngày bắt đầu/kết thúc thực tế của từng mốc và phân bổ Available Hours theo tuần của mỗi thành viên.

## 3. Phân tích tải công việc và điểm nghẽn nguồn lực (Resource Workload Analysis)

### 3.1. Phân tích tải công việc theo thành viên trước leveling

Dựa trên kết quả PERT và Capacity kế hoạch từng người, bảng sau so sánh tải theo người R:

| Thành viên | Demand (giờ) | Capacity kế hoạch (giờ) | Chênh lệch (Demand - Capacity) | Đánh giá |
|---|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài | 41,3 | 72 | -30,7 | Còn Capacity (dư 30,7h) |
| Nguyễn Hải Nam | 57,2 | 90 | -32,8 | Còn Capacity (dư 32,8h) |
| Dương Việt Anh | 87,5 | 87,57 | -0,07 | Còn Capacity (dư 0,07h) |
| Nguyễn Cẩm Vân | 40,5 | 72 | -31,5 | Còn Capacity (dư 31,5h) |
| Nguyễn Lê Anh Vũ | 102,0 | 102,06 | -0,06 | Còn Capacity (dư 0,06h) |

Chênh lệch được tính theo công thức:

**Workload Gap = Demand - Capacity kế hoạch**

- Giá trị âm: Demand thấp hơn Capacity kế hoạch theo giả định hiện tại.
- Giá trị dương: Demand vượt Capacity kế hoạch theo giả định hiện tại.

### 3.2. Xác định các điểm nghẽn nguồn lực

Qua kết quả phân tích, nhóm nhận thấy một số vị trí có nguy cơ trở thành điểm nghẽn:

- **Tech Lead:** Đảm nhiệm nhiều công việc liên quan đến kiến trúc, thiết kế kỹ thuật, tích hợp hệ thống và xử lý các vấn đề kỹ thuật. Nếu phụ thuộc quá nhiều vào một thành viên, tiến độ phát triển có thể bị ảnh hưởng.
- **Dev/Docs:** Có Demand cao nhất trong nhóm. Các công việc phát triển giao diện, triển khai chức năng AI, kiểm thử tích hợp và tài liệu bàn giao có thể tạo áp lực lớn.
- **BA:** Phụ trách nghiên cứu, khảo sát và phân tích yêu cầu. Nếu các công việc này chậm hoàn thành, những giai đoạn thiết kế và phát triển tiếp theo có thể bị ảnh hưởng.
- **QA/Risk:** Đảm nhiệm kiểm thử và quản lý rủi ro. Nếu không đủ thời gian kiểm thử, chất lượng sản phẩm có thể bị ảnh hưởng.

### 3.3. Nhận định chung

Với Demand `328,5 giờ` và Capacity kế hoạch `423,63 giờ`, tổng nhóm còn `95,13 giờ` trước khi tính dự phòng. Theo phân công hiện tại, Việt Anh chỉ còn `0,07 giờ` và Anh Vũ `0,06 giờ`, trong khi Hoài còn `30,7 giờ`, Nam `32,8 giờ`, Vân `31,5 giờ`. Đây là dấu hiệu phân bổ chưa đều, dù tổng Capacity nhóm lớn hơn Demand.

Baseline ban đầu phân bổ toàn bộ E cho R. Nhóm đã thống nhất phần hỗ trợ cụ thể tại mục 4.6; RACI về trách nhiệm chính vẫn giữ nguyên. Mức tải toàn kỳ theo phân công mới cân bằng trên kịch bản 12 tuần, nhưng chưa có phép tính Capacity theo từng Milestone và chưa đồng bộ người hỗ trợ lên GitHub Project.

## 4. Phân công hỗ trợ đã được nhóm thống nhất và kết quả Resource Leveling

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
| Theo dõi Capacity theo khoảng 3 tháng (12 tuần) | PM xác nhận giờ rảnh thực tế từng thành viên và cập nhật Capacity nếu lịch thay đổi. | Giữ tải dưới Capacity; chỉ chuyển công việc sau khi nhóm thống nhất. |

> Các hướng hỗ trợ được nhóm trưởng duyệt ngày 17/12/2026; phương án Task04 sau đó phân công cụ thể **64,55 giờ qua 12 WBS** như mục 4.6. R vẫn chịu trách nhiệm chính; các phần hỗ trợ được chia từ E hiện có, không làm tăng tổng PERT.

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

**Trạng thái hiện tại:** Cột Demand baseline ghi tải trước leveling; cột sau điều chỉnh dùng phương án Task04 gồm 64,55h hỗ trợ qua 12 WBS. Tổng Demand không đổi ở 328,5h. Capacity 12 tuần vẫn là giả định lập kế hoạch; không đại diện cho giờ thực tế đã xác nhận.

### 4.5. Baseline tải trước leveling và dữ liệu cần chốt

| Thành viên | Demand baseline | Capacity kế hoạch* | Mức tải trước leveling | Demand theo phân công đã thống nhất | Mức tải kế hoạch |
|---|---:|---:|---:|---:|---:|
| Nguyễn Thị Thu Hoài (PM) | 41,3h | 72h | 57,36% | 64,65h | 89,79% |
| Nguyễn Hải Nam (BA) | 57,2h | 90h | 63,56% | 57,2h | 63,56% |
| Dương Việt Anh (Tech Lead) | 87,5h | 87,57h | 99,92% | 56,05h | 64,00% |
| Nguyễn Cẩm Vân (QA/Risk) | 40,5h | 72h | 56,25% | 61,1h | 84,86% |
| Nguyễn Lê Anh Vũ (Dev/Docs) | 102,0h | 102,06h | 99,94% | 89,5h | 87,69% |
| **Tổng** | **328,5h** | **423,63h** | **77,54%** | **328,5h** | **77,54%** |

\* Capacity kế hoạch theo quy ước 12 tuần, chưa được xác nhận theo lịch cá nhân. Phân công hỗ trợ đã thống nhất; cần đồng bộ người hỗ trợ trên Issue/Project và bổ sung lịch theo Milestone để hoàn tất đánh giá theo giai đoạn.

> **Lưu ý:** Trước khi áp dụng phân công hỗ trợ, Việt Anh và Anh Vũ gần chạm Capacity kế hoạch, còn Hoài và Vân dưới 60%. Phân công đã thống nhất ở mục 4.6 đưa tải toàn kỳ về gần nhau; cần kiểm tra lại khi có giờ thực tế và lịch Milestone.

### 4.6. Phân công hỗ trợ đã thống nhất theo Capacity 12 tuần

Bảng dưới đây ghi phần effort đã được nhóm thống nhất chia lại trong E hiện tại; tổng PERT vẫn là 328,5h và R không đổi. Dự phòng 49,3h vẫn là quỹ nhóm, chưa phân bổ cho cá nhân. Phân công này đưa tải theo Capacity 12 tuần về khoảng 77,5%; lịch khả dụng từng người và tải theo Milestone cần được tính riêng khi ngày tháng được đồng bộ.

| WBS / Issue | R giữ trách nhiệm | Thành viên hỗ trợ | Giờ effort chuyển | Phần việc hỗ trợ đã thống nhất |
|---|---|---|---:|---|
| `1.3.3` / #15 | Dương Việt Anh | Nguyễn Cẩm Vân | 6,0h | Rà checklist truy vết yêu cầu/mô hình dữ liệu và tính nhất quán nghiệp vụ; Tech Lead chốt thiết kế kỹ thuật. |
| `1.3.4` / #16 | Dương Việt Anh | Nguyễn Lê Anh Vũ | 6,6h | Thu thập/so sánh thông tin stack và API theo tiêu chí đã thống nhất; Tech Lead thực hiện spike và quyết định kiến trúc. |
| `1.4.7` / #23 | Dương Việt Anh | Nguyễn Cẩm Vân | 7,0h | Chuẩn bị và chạy ca kiểm tra timeout, khóa sai, quota/fallback; Tech Lead giữ phần tích hợp và sửa mã. |
| `1.5.4` / #28 | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài | 14,5h | PM tổng hợp/soát báo cáo, chuẩn bị phần slide và điều phối diễn tập; Dev/Docs giữ phần hướng dẫn chạy, tích hợp nội dung và demo. |
| `1.3.2` / #14 | Nguyễn Lê Anh Vũ | Nguyễn Cẩm Vân | 3,3h | Rà checklist trạng thái, validation và khả năng kiểm thử wireframe; Dev/Docs giữ thiết kế. |
| `1.4.3` / #19 | Nguyễn Lê Anh Vũ | Nguyễn Cẩm Vân | 2,0h | Chuẩn bị checklist chấm cấu trúc/đầu ra mẫu; Dev/Docs giữ prompt và tích hợp. |
| `1.4.6` / #22 | Nguyễn Lê Anh Vũ | Nguyễn Cẩm Vân | 3,0h | Chuẩn bị ca kiểm tra thao tác lưu/sửa/xóa và bằng chứng; Dev/Docs giữ triển khai CRUD. |
| `1.4.2` / #18 | Nguyễn Lê Anh Vũ | Nguyễn Cẩm Vân | 3,3h | Rà validation và testability của giao diện; Vũ giữ triển khai UI. |
| `1.4.4` / #20 | Dương Việt Anh | Nguyễn Cẩm Vân | 6,0h | Rà chất lượng/nội dung theo tiêu chí nghiệp vụ; Việt Anh tích hợp và nghiệm thu đầu ra. |
| `1.4.5` / #21 | Dương Việt Anh | Nguyễn Thị Thu Hoài | 5,85h | Lập khung hoạt động và truy vết mục tiêu; Việt Anh chốt logic gợi ý. |
| `1.5.2` / #26 | Nguyễn Cẩm Vân | Nguyễn Lê Anh Vũ | 4,0h | Chuẩn bị/lưu minh chứng chạy test; Vân giữ thực thi và kết luận test. |
| `1.5.3` / #27 | Nguyễn Cẩm Vân | Nguyễn Lê Anh Vũ | 3,0h | Tổng hợp lỗi và giới hạn AI; Vân đánh giá chất lượng và chốt cải tiến. |
| **Tổng effort chuyển** |  |  | **64,55h** | **Được chuyển giữa thành viên; tổng E dự án vẫn 328,5h.** |

| Thành viên | Demand trước (h) | Thay đổi (h) | Demand sau phân công (h) | Capacity kế hoạch (h) | Mức tải kế hoạch |
|---|---:|---:|---:|---:|---:|
| Nguyễn Thị Thu Hoài | 41,3 | +23,35 | 64,65 | 72 | 89,79% |
| Nguyễn Hải Nam | 57,2 | 0 | 57,2 | 90 | 63,56% |
| Dương Việt Anh | 87,5 | −31,45 | 56,05 | 87,57 | 64,00% |
| Nguyễn Cẩm Vân | 40,5 | +20,6 | 61,1 | 72 | 84,86% |
| Nguyễn Lê Anh Vũ | 102,0 | −12,5 | 89,5 | 102,06 | 87,69% |
| **Tổng** | **328,5** | **0** | **328,5** | **423,63** | **77,54%** |

Phân công lập lịch Task04 giảm ba xung đột tải trong các cửa sổ quan trọng; tải toàn kỳ theo giả định 12 tuần nằm trong Capacity, chênh lệch lớn nhất còn **26,23 điểm phần trăm**. Đây là lịch theo cửa sổ 90 ngày, không đổi tổng PERT và không đồng nghĩa với xác nhận giờ thực tế đã làm. R vẫn chịu trách nhiệm nghiệm thu.

### 4.7. Điều kiện áp dụng

PM ghi nhận giờ khả dụng thực tế và điều chỉnh lịch/đầu việc nếu một thành viên không đáp ứng được Capacity; mọi thay đổi phân công phải được nhóm thống nhất.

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

Qua đánh giá, tổng Demand PERT baseline được duyệt là **328,5 giờ**; dự phòng 15% là **49,3 giờ**, tổng kế hoạch gồm dự phòng **377,8 giờ**. Capacity nhóm **423,63 giờ** là kịch bản 12 tuần. Phương án Task04 phân công **64,55 giờ hỗ trợ qua 12 WBS**, không tăng tổng E; Demand theo thành viên sau phân công lần lượt là Hoài 64,65h, Nam 57,2h, Việt Anh 56,05h, Vân 61,1h và Vũ 89,5h. Mức sử dụng tổng thể là **77,54%**, cao nhất 89,79%; tải theo từng Milestone cần tiếp tục theo dõi.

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

Các kết quả trên được xây dựng trên Capacity kế hoạch khoảng 3 tháng (12 tuần). Cần xác nhận giờ rảnh thực tế từng thành viên trước khi chốt Capacity, RACI và GitHub Project.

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

- Tổng Demand PERT: **328,5 giờ**; dự phòng riêng **49,3 giờ**; tổng kế hoạch gồm dự phòng **377,8 giờ**.
- Capacity kế hoạch theo quy ước 12 tuần: **423,63 giờ**, chưa được xác nhận đầy đủ theo lịch từng thành viên.
- Tải trước leveling từ **56,25% đến 99,94%**, chênh **43,69 điểm phần trăm**. Theo phương án Task04, tải kế hoạch sau phân công nằm trong **63,56–89,79%**, chênh **26,23 điểm phần trăm**; không còn cân bằng hoàn toàn nhưng không vượt Capacity kế hoạch cá nhân.
- Capacity còn lại so với Demand PERT là **95,13 giờ**; sau khi dành dự phòng 49,3 giờ, phần chênh của toàn nhóm là **45,83 giờ**, chưa phân bổ theo người.
- Demand sau phân công hỗ trợ là **328,5 giờ**; **64,55 giờ** được chia từ Effort hiện có, không làm tăng tổng E. Capacity theo từng Milestone chưa tính vì lịch giờ rảnh theo giai đoạn chưa được nhập.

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
