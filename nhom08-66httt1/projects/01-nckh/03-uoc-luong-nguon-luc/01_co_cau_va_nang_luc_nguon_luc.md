# 01. Cơ cấu và năng lực nguồn lực

> **Trạng thái:** Cập nhật ngày 17/12/2026. Nhóm trưởng duyệt Capacity toàn kỳ 135,0 giờ hiệu dụng: Hoài 27,0h; Nam 22,5h; Việt Anh 31,5h; Vân 27,0h; Anh Vũ 27,0h. Hoài xác nhận mức trung bình 6 giờ/tuần, Focus Factor 0,75; PM duyệt phân bổ 15 giờ làm việc cho Hoài trong chặng còn lại (trước Focus Factor), tương ứng 11,25 giờ hiệu dụng. Mục tiêu 26–30 giờ/người/tuần ở file `03` là chỉ tiêu điều phối được nhóm trưởng duyệt cho nhu cầu chung, không phải capacity cá nhân đồng đều; PM theo dõi và phân công hỗ trợ theo lịch thực tế. Hoài và Nam đồng ý làm dự phòng; đầu việc hỗ trợ cụ thể được ghi vào Issue khi phân công. Nguyễn Hải Nam xác nhận 30 giờ rảnh toàn kỳ; Nguyễn Cẩm Vân xác nhận 6 giờ/tuần và Focus Factor 0,75; Dương Việt Anh xác nhận 7 giờ/tuần; Nguyễn Lê Anh Vũ xác nhận 6 giờ/tuần. Đối chiếu WBS với Task01 và ma trận Task02 tại [`02_bang_anh_xa_wbs_issues.md`](../02-github-projects/02_bang_anh_xa_wbs_issues.md).

## 1. Cơ cấu nguồn lực (RBS)

| RBS | Nguồn lực | Đơn vị cần ghi nhận | Cơ sở hiện tại / việc cần xác nhận |
|---|---|---|---|
| 1 | Nhân lực | Person-hours; kỹ năng 1–5; giờ khả dụng/tuần; Focus Factor | Baseline được nhóm trưởng duyệt ngày 17/12/2026: Capacity hiệu dụng 135,0 giờ cho 5 thành viên, Focus Factor 0,75; từng mức cá nhân được liệt kê tại Mục 2. Mục tiêu 26–30 giờ/người/tuần ở chặng còn lại là kế hoạch tăng cường cấp nhóm, không thay thế Capacity toàn kỳ. |
| 2 | Hạ tầng và thiết bị | Cấu hình CPU/RAM/GPU; giờ GPU; tháng thuê | Baseline được nhóm trưởng duyệt: dùng 5 laptop cá nhân, ưu tiên chạy demo local; VPS/cloud là phương án dự phòng theo dự toán file `05`. Cấu hình máy cụ thể được kiểm tra trước khi cài đặt/chạy demo. |
| 3 | Phần mềm, API và dữ liệu | Tài khoản; lượt gọi/token; dung lượng; giấy phép | Nhóm trưởng duyệt định hướng dùng Git/GitHub, công cụ mã nguồn mở, ưu tiên Free Tier/local và dữ liệu minh họa/ẩn danh. Khối lượng dữ liệu và nhà cung cấp/quota API là thông số triển khai cần chốt trong các WBS tương ứng; không đưa khóa API hoặc dữ liệu cá nhân học sinh lên repository. |
| 4 | Ngân sách và dự phòng | VNĐ; chi phí trực tiếp; dự phòng 10–20% | Nhóm trưởng duyệt phương án cơ sở 0 VNĐ và khoản dự phòng tối đa theo file `05`; đây là baseline ngân sách kế hoạch, không phải chứng từ chi phí hay báo giá dịch vụ. Chỉ phát sinh khoản chi sau khi đối chiếu giá thực tế và ghi nhận chi phí. |

### 1.1. Liên kết với Task02

Task01 có **26 gói WBS cấp cuối**. Ảnh Issue list do nhóm cung cấp cho Task03 hiện cho thấy **28 Issue: 26 Open và 2 Closed**. Hai Issue đã đóng là `#1 [WBS 1.1.1] Kiểm tra kho lưu trữ nhóm, danh sách thành viên và quy chuẩn Git` và `#2 [WBS 1.1.2] Chốt bối cảnh, mục tiêu SMART và các bên liên quan`. Đây là trạng thái sau giai đoạn Task02; không ghi ngược trạng thái Done vào báo cáo Task02.

Vì Task01 chỉ có 26 mã WBS nhưng Issue list có 28 Issue, hiện còn chênh **2 Issue cần đối chiếu** với 26 mã WBS (có thể là Issue trùng hoặc đầu việc bổ sung; chưa đủ căn cứ để kết luận). Không suy ra phạm vi WBS tăng lên 28. Vì vậy:

- Bảng PERT toàn kỳ vẫn bao phủ 26 gói. Khi lập kế hoạch từ ngày rà soát trở đi, tách riêng effort thực tế đã dùng cho gói hoàn thành, effort còn lại của gói đang làm và E đầy đủ của gói chưa bắt đầu. Nếu không có time log, ghi rõ số giờ hoàn thành là ước lượng hồi cứu, không trình bày như số đo thực tế.
- Đối chiếu tiêu đề và mã WBS của toàn bộ 28 Issue trước khi ghi link/ID; xác định rõ 2 Issue chênh lệch và không tính chúng thành gói WBS mới nếu chưa có phê duyệt thay đổi phạm vi.
- Dùng cột `R` trong RACI Task01 làm người chịu trách nhiệm dự kiến khi lập PERT. Chỉ coi đó là assignee trên Project sau khi kiểm tra trực tiếp.
- Sau khi nhóm xác nhận O/M/P và cân bằng nguồn lực, đồng bộ `Estimate` theo E và ngày mục tiêu lên các Issue tương ứng với 26 mã WBS; giữ lịch sử Done của `1.1.1` và `1.1.2`.
- Không suy ra effort hoặc mức hoàn thành từ số lượng Draft item/Issue; một gói có thể tốn nhiều giờ hơn gói khác.

### 1.2. Số gói WBS theo người R trong RACI

| Thành viên | Vai trò | Số gói WBS có tên ở cột R | Diễn giải |
|---|---|---:|---|
| Nguyễn Thị Thu Hoài | PM | 2 | Điều phối phạm vi và kế hoạch. |
| Nguyễn Hải Nam | BA | 6 | Nghiên cứu, khảo sát và đặc tả yêu cầu. |
| Dương Việt Anh | Tech Lead | 7 | Thiết kế kỹ thuật và các gói xây dựng/tích hợp. |
| Nguyễn Cẩm Vân | QA/Risk | 4 | RACI giao các gói kiểm thử và chất lượng. |
| Nguyễn Lê Anh Vũ | Dev/Docs | 7 | Repository, giao diện, một số gói AI và bàn giao. |
| **Tổng** |  | **26** | Đếm theo số gói WBS, không phải tổng giờ hay mức tải. |

Số gói khác nhau chưa chứng minh tải công việc mất cân bằng. Kết luận tải chỉ được đưa ra sau khi có E theo PERT và giờ khả dụng đã xác nhận; nếu một người vượt ngưỡng, nhóm điều chỉnh effort/phân công RACI cùng người phụ trách và cập nhật nhất quán ở Task02. Hai Issue chênh lệch phải được phân loại riêng, không cộng vào tải WBS cho tới khi xác định chúng là đầu việc in-scope được phê duyệt.

## 2. Thời gian và quỹ giờ khả dụng (Capacity)

**Khoảng thực hiện dự kiến:** 23/11/2026–02/01/2027. Nhóm trưởng xác nhận ngày kết thúc là năm 2027. Khoảng này dài **40 ngày trôi qua (5 tuần 5 ngày)**, được tính thành **6 tuần kế hoạch**.

Nhóm trưởng cho biết tuần **21/12–27/12/2026** có thể bận vì thi giữa kỳ, nhưng vẫn có thể làm ít hơn; **thứ Tư và thứ Bảy** cũng là những ngày thường bận học, không phải ngày nghỉ hoàn toàn. Tạm áp dụng lịch này như ràng buộc chung của nhóm; từng thành viên có thể điều chỉnh nếu lịch cá nhân khác. Focus Factor **0,75** được chọn theo thống nhất với nhóm trưởng. Giờ rảnh 6 giờ/tuần/người được giữ từ giả định bản trước và xem là **mức trung bình trong cả giai đoạn**, đã tính đến việc có tuần/ngày bận hơn; đây chưa phải số giờ được từng thành viên xác nhận.

Công thức: `Capacity hiệu dụng = giờ có thể dành cho dự án × Focus Factor`. Focus Factor `0,75` nghĩa là dự kiến khoảng 75% quỹ giờ dành cho dự án trở thành thời gian tập trung hữu ích; phần còn lại dành cho gián đoạn, trao đổi và chuyển đổi giữa các việc.

Bảng dưới đây mô tả **capacity dự kiến cho toàn kỳ 23/11/2026–02/01/2027**, không phải capacity còn lại từ ngày rà soát. Tổng PERT hiện cập nhật là 328,5 giờ cũng là Demand toàn kỳ; chênh lệch với capacity toàn kỳ chỉ dùng để cảnh báo tính khả thi tổng thể. Không dùng trực tiếp hai tổng này để kết luận phần việc còn lại bị thiếu bao nhiêu giờ.

| Thành viên | Vai trò | Số tuần kế hoạch | Giờ/tuần | Focus Factor | Capacity kịch bản (giờ) | Ghi chú lịch |
|---|---|---:|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài | PM | 6 | 6 (trung bình, đã xác nhận) | 0,75 | 27,0 | Xác nhận mức trung bình 6 giờ/tuần; lịch thi làm giảm phần giờ dự án có thể cam kết ở chặng cuối |
| Nguyễn Hải Nam | BA | 6 | 5 (trung bình; **tổng 30 giờ cả dự án**, Nam xác nhận ngày 15/12/2026) | 0,75 | 22,5 | Bận thi tuần 14–20/12/2026; Capacity = 30 × 0,75 |
| Dương Việt Anh | Tech Lead | 6 | 28 (trung bình, đã xác nhận ngày 17/12/2026) | 0,75 | 126,0 | Thành viên xác nhận có thể dành trung bình 28 giờ/tuần cho dự án |
| Nguyễn Cẩm Vân | QA/Risk | 6 | 6 (trung bình, **đã xác nhận**) | 0,75 | 27,0 | Xác nhận ngày 15/12/2026; có thể giảm giờ trong tuần thi và các ngày học bận |
| Nguyễn Lê Anh Vũ | Dev/Docs | 6 | 6 (trung bình, đã xác nhận ngày 16/12/2026) | 0,75 | 27,0 | Thành viên đã xác nhận mức giờ và ưu tiên phiên dài cuối tuần/ngày trống lịch học |
| **Tổng kịch bản** |  |  |  |  | **229,5** | Hoài 27h + Nam 22,5h + Việt Anh 126,0h + Vân 27h + Anh Vũ 27h. |

Kế hoạch nên ưu tiên phiên làm việc dài vào các ngày ít vướng lịch học; không mặc định thứ Tư, thứ Bảy hoặc tuần 21–27/12 là không làm được. Nếu giờ rảnh thực tế trung bình thấp hơn 6 giờ/tuần trong giai đoạn thi, cập nhật Capacity bằng số giờ thấp hơn thay vì loại bỏ cả tuần.

Theo PERT hiện tại, Demand toàn kỳ là **328,5 giờ**; Capacity toàn kỳ đã thống nhất là **229,5 giờ**, gồm Hoài 27,0h + Nam 22,5h + Việt Anh 126,0h + Vân 27,0h + Anh Vũ 27,0h. Chênh lệch toàn kỳ là **99,0 giờ**. Đây là cảnh báo về khả năng thực hiện phạm vi trong capacity đã thống nhất; không đồng nghĩa toàn bộ effort còn lại vì một số WBS đã hoàn thành. Bảng dưới đây tách giờ đã dùng và Demand còn lại để theo dõi chặng đến 02/01/2027.

### 2.1. Dữ liệu cần có để tính capacity và Demand còn lại

Với gói đã hoàn thành, ghi giờ thực tế nếu có time log; nếu không có, nhóm R đưa ra số hồi cứu và ghi rõ đó là ước lượng. Với gói đang thực hiện, ghi phần effort còn lại do R đánh giá; với gói chưa bắt đầu, dùng E PERT hiện hành cho đến khi R xác nhận. Giờ khả dụng còn lại do mỗi thành viên tự xác nhận cho khoảng 16/12/2026–02/01/2027; áp dụng Focus Factor sau đó.

| Thành viên | Trạng thái WBS/Issue đã làm đến 16/12 | Giờ đã dùng cho phần hoàn thành/đã làm (h; thực tế hoặc hồi cứu) | Demand còn lại (h; từ WBS chưa xong) | Giờ có thể dành từ 16/12 đến 02/01 (trước Focus Factor) | Capacity còn lại hiệu dụng (× 0,75) | Nguồn xác nhận/ngày |
|---|---|---:|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài | `1.1.1` (#1), `1.1.2` (#2), `1.1.7` (#8) Done; không có WBS đang làm | `1.1.1`: 8h; `1.1.2`: 12h; `1.1.7`: 18h; **tổng 38h**. Mốc 2 ngày là khoảng thời gian rảnh, không phải phép quy đổi effort | **0 giờ theo các WBS R của Hoài** (các gói đã làm đều Done) | **15,0** | **11,3** | Trạng thái theo ảnh Project và xác nhận của nhóm trưởng; effort từng WBS do nhóm trưởng xác nhận ngày 16/12 |
| Nguyễn Hải Nam | `1.1.3` (#6), `1.2.1` (#9), `1.2.2` (#10), `1.2.4` (#12) Done; `1.2.3` (#11) đã có sản phẩm, chờ nhóm xác nhận ưu tiên; `1.3.1` (#13) In Review chờ Tech Lead duyệt | **24h** (hồi cứu) = `1.1.3`: 4h; `1.2.1`: 4h; `1.2.2`: 6h; `1.2.3`: 5h; `1.2.4`: 2h; `1.3.1`: 3h. Thấp hơn E PERT 57,2h vì có dùng AI hỗ trợ soạn thảo tài liệu | **2,0h** = 1h `1.2.3` (ghi xác nhận ưu tiên, nâng v1.0) + 1h `1.3.1` (sửa theo góp ý duyệt nếu có) | **6,0** (= 30h tổng rảnh − 24h đã dùng) | **4,5** | Nguyễn Hải Nam xác nhận ngày 17/12/2026; Utilization còn lại ≈ 44%, khoảng 2,5h dư có thể dùng cho vai trò dự phòng chạy kiểm thử hồi quy |
| Dương Việt Anh | `1.1.4` (#5) Done; 6 gói còn lại (`1.3.3` #15, `1.3.4` #16, `1.4.1` #17, `1.4.4` #20, `1.4.5` #21, `1.4.7` #23) chưa bắt đầu | **12,3h** (ước lượng hồi cứu theo E PERT của `1.1.4`) | **75,2h** (= tổng E 87,5h trừ E 12,3h của `1.1.4`) | **70,0** (28 giờ/tuần × 2,5 tuần) | **52,5** (70,0 × 0,75) | Dương Việt Anh xác nhận ngày 17/12/2026 (mức 28h/tuần cho 16/12–02/01; Utilization còn lại ≈ 143,2%) |
| Nguyễn Cẩm Vân | `1.1.5` (#3) Done; các WBS R khác chưa hiện trạng thái trong ảnh | **8,2h** (hồi cứu theo E PERT của `1.1.5`) | **32,3h** = tổng E 40,5h trừ E 8,2h của `1.1.5`; tạm tính các gói khác chưa bắt đầu | **15,0** | **11,3** (15,0 × 0,75) | Nguyễn Cẩm Vân xác nhận 6 giờ/tuần và Focus Factor 0,75 ngày 17/12/2026 |
| Nguyễn Lê Anh Vũ | `1.1.6` (#7) Done *(cùng chị Thu Hoài)*; 5 gói còn lại (`1.3.2`, `1.4.2`, `1.4.3`, `1.4.6`, `1.5.4`) chưa bắt đầu *(`1.1.1` #1 đã Done — phần riêng chị Thu Hoài)* | **4h** (hồi cứu phần Anh Vũ tham gia `1.1.6`; `1.1.1` thuộc riêng Hoài, không tính cho Anh Vũ) | **90,6h** (= tổng E 7 gói cũ 102,0h trừ E 3,2h `1.1.1` và E 8,2h `1.1.6`; cộng trực tiếp 5 gói chưa làm là 90,7h) | **15,0** | **11,3** | Anh Vũ xác nhận ngày 17/12/2026 (mức 6h/tuần còn lại 16/12–02/01; Utilization còn lại ≈ 802%) |
| **Tổng** | **10 WBS Done; Nam: `1.2.3` chờ xác nhận ưu tiên, `1.3.1` In Review; các gói còn lại chưa xác định trạng thái từ ảnh** | **86,5h** (Hoài 38h, Nam 24h, Việt Anh 12,3h, Vân 8,2h, Anh Vũ 4h [phần tham gia `1.1.6`]; phần lớn là ước lượng hồi cứu) | **200,1h tạm tính** (Nam 2,0h đã xác nhận + Việt Anh 75,2h + Vân 32,3h + Anh Vũ 90,6h), giả định các gói không xuất hiện trong ảnh chưa bắt đầu | **121,0** (Hoài 15,0; Nam 6,0; Việt Anh 70,0; Vân 15,0; Anh Vũ 15,0) | **90,9** (Hoài 11,3; Nam 4,5; Việt Anh 52,5; Vân 11,3; Anh Vũ 11,3) | Ảnh Project, thông tin nhóm trưởng ngày 16/12, xác nhận của Nam, Việt Anh, Vân và Anh Vũ ngày 17/12; phải đối chiếu phần còn lại của Board trước khi chốt tổng |

Khi có số liệu, tính `Utilization còn lại = Demand còn lại / Capacity còn lại hiệu dụng × 100%`. Gói đang In Progress phải dùng effort còn lại do R đánh giá, không lấy nguyên E toàn gói nếu một phần việc đã thực hiện. Kết quả này là đầu vào cho bảng trước/sau cân bằng trong file `03_danh_gia_va_can_bang_nguon_luc.md`.

> 107 giờ là tổng quỹ rảnh cá nhân Hoài báo có thể dùng cho công việc khác trong chặng cuối, không phải toàn bộ thời gian dành cho dự án. Nhóm trưởng duyệt phân bổ 15 giờ dự án cho Hoài trong 18 ngày còn lại; Capacity hiệu dụng = 15 × 0,75 = 11,25 giờ. Đây là kế hoạch được duyệt, không phải giờ thực tế đã làm. Giờ đã dùng và Demand còn lại được theo dõi qua Issue/time log khi triển khai.

Khi rà tải, ưu tiên xem xét chuyển phần hỗ trợ có thể tách riêng—chuẩn bị tài liệu, dữ liệu kiểm thử, chạy hồi quy, tổng hợp báo cáo/slide—cho thành viên còn capacity và phù hợp kỹ năng. Nhóm trưởng đồng ý hỗ trợ dự phòng; phạm vi hỗ trợ cần được nhóm chốt theo đầu việc và kỹ năng, không tự đổi RACI/Assignee. Nếu chuyển trách nhiệm chính, nhóm phải thống nhất và cập nhật đồng bộ RACI, PERT, Issue/Assignee. Các gói kiến trúc và tích hợp kỹ thuật cần giữ người có chuyên môn làm R; có thể bố trí người dự phòng pair work cho phần phù hợp để giảm phụ thuộc.

## 3. Ma trận kỹ năng (thang 1–5)

Thang tham chiếu: 1 = mới làm quen; 2 = cần hướng dẫn; 3 = làm việc độc lập ở mức cơ bản; 4 = thành thạo; 5 = có thể hướng dẫn người khác. Theo yêu cầu nhóm trưởng, điểm dưới đây là **ước lượng ban đầu theo vai trò được phân công**, không phải kết quả tự đánh giá hoặc minh chứng kinh nghiệm cá nhân. Task03 checklist yêu cầu lập Skill Matrix và nêu Skill Gap/SPOF; không yêu cầu đính kèm bài tập/dự án cá nhân. Nhóm có thể điều chỉnh điểm nếu thành viên thấy mô tả vai trò chưa phản ánh đúng năng lực.

| Thành viên | PM/điều phối | BA/nghiên cứu | Kiến trúc/backend | Frontend | AI/prompt | QA/rủi ro | Tài liệu/demo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nguyễn Thị Thu Hoài (PM) | 3 | 2 | 1 | 1 | 1 | 2 | 3 |
| Nguyễn Hải Nam (BA) ✔ | 2 | 3 | 1 | 1 | 2 | 2 | 3 |
| Dương Việt Anh (Tech Lead) | 2 | 2 | 3 | 2 | 2 | 2 | 2 |
| Nguyễn Cẩm Vân (QA/Risk) | 2 | 2 | 1 | 1 | 2 | 3 | 2 |
| Nguyễn Lê Anh Vũ (Dev/Docs) ✔ | 2 | 2 | 2 | 3 | 2 | 2 | 3 |

Điểm được suy ra từ vai trò để hoàn thiện bản ước lượng; nhóm không gán hoặc bịa minh chứng bài tập/dự án. Nếu giảng viên yêu cầu self-assessment, từng thành viên cần tự xác nhận điểm của mình trước khi dùng ma trận làm baseline. ✔ = thành viên đã tự xác nhận giữ nguyên điểm (Nguyễn Hải Nam, 15/12/2026; Nguyễn Lê Anh Vũ, 17/12/2026).

### Khoảng trống kỹ năng và điểm nghẽn cần theo dõi

| Skill Gap / SPOF dự kiến | WBS liên quan | Người dự phòng đề xuất | Hành động hỗ trợ/đào tạo |
|---|---|---|---|
| Kiến trúc và tích hợp AI tập trung ở Tech Lead; kỹ năng AI/prompt chưa có người được chấm trên mức cơ bản | `1.3.3`–`1.3.4`, `1.4.1`, `1.4.4`–`1.4.5`, `1.4.7` | Nguyễn Lê Anh Vũ phối hợp Dương Việt Anh | Pair review kiến trúc/API; ghi hướng dẫn chạy, xử lý timeout/quota; Vũ thực hành theo checklist trước khi nhận phần tích hợp độc lập. |
| Frontend, thao tác bản nháp và một số luồng AI tập trung ở Dev/Docs | `1.3.2`, `1.4.2`–`1.4.3`, `1.4.6`, `1.5.4` | Dương Việt Anh | Chia sẻ cấu trúc giao diện và quy trình build; Tech Lead review PR/tài liệu chạy để có thể hỗ trợ khi Vũ bận. |
| Khảo sát, truy vết và đặc tả yêu cầu tập trung ở BA | `1.2.1`–`1.2.4`, `1.3.1` | Nguyễn Thị Thu Hoài; Nguyễn Cẩm Vân hỗ trợ rà câu hỏi/dữ liệu | Dùng biểu mẫu chung để ghi nguồn, kết quả và giới hạn; PM hỗ trợ điều phối lịch, QA rà ẩn danh và tiêu chí thu thập. |
| Kiểm thử và đánh giá chất lượng tập trung ở QA/Risk | `1.5.1`–`1.5.3` | Nguyễn Hải Nam (**đã đồng ý**, 15/12/2026) và Nguyễn Lê Anh Vũ (**đã đồng ý**, 17/12/2026) | QA hướng dẫn cách chạy test case; BA/Dev chạy hồi quy theo checklist, Vân giữ quyền tổng hợp và kết luận QA. |
| Điều phối và quyết định quản lý tập trung ở PM | `1.1.2`, `1.1.7` và các quyết định phạm vi | Nguyễn Hải Nam hỗ trợ ghi biên bản/trạng thái (**đã đồng ý**, 15/12/2026) | Duy trì log quyết định, mốc và người thay thế khi PM bận; vấn đề phạm vi vẫn theo thẩm quyền RACI/Task01. |

Các người dự phòng và hoạt động trên là **đề xuất theo vai trò**, không tự đổi RACI hoặc giao việc chính thức. Nhóm trưởng cần xin ý kiến người liên quan trước khi áp dụng; cập nhật RACI, PERT và Project nếu nhóm thống nhất đổi phân công.

## 4. Công việc phối hợp và nguồn lực phi nhân lực

Các việc phối hợp cần được tính vào effort của gói tương ứng, tránh bỏ sót hoặc đếm hai lần: họp/điều phối trong `1.1.7`; thu thập tài liệu và khảo sát trong `1.2.1`–`1.2.2`; tích hợp trong `1.4.6`–`1.4.7`; chuẩn bị dữ liệu test, chạy kiểm thử và sửa lỗi trong `1.5.1`–`1.5.3`; báo cáo, hướng dẫn, slide/demo trong `1.5.4`. Người ước lượng ghi rõ phần phối hợp đã tính trong Basis of Estimates ở file PERT.

| Nhóm nguồn lực | Baseline/đề xuất hiện có | Việc cần xác nhận |
|---|---|---|
| Thiết bị / compute | Baseline nhóm trưởng duyệt: 5 laptop cá nhân, ưu tiên local; không mặc định cần GPU rời hoặc cloud. | Kiểm tra tương thích stack trên máy dùng để demo; dùng phương án VPS nếu local/Free Tier không đáp ứng. Đây là kiểm tra triển khai, không còn là mục chờ phê duyệt kế hoạch. |
| Phần mềm / API | Baseline nhóm trưởng duyệt: công cụ mã nguồn mở/Free Tier, API AI trong giới hạn dự toán file `05`; phương án trả phí là dự phòng. | Tech Lead chốt nhà cung cấp, quota và phiên bản ở WBS `1.3.4`, rồi kiểm tra hạn mức/điều khoản trước khi sử dụng; không commit khóa API. |
| Dữ liệu | Baseline nhóm trưởng duyệt: dữ liệu minh họa hoặc ẩn danh; không dùng dữ liệu cá nhân học sinh. | BA ghi nguồn, quyền sử dụng, quy mô thực tế và các bước làm sạch khi khảo sát/chuẩn bị dữ liệu; không ghi dữ liệu chưa thu thập thành kết quả. |
| Ngân sách | Nhóm trưởng duyệt phương án cơ sở 0 VNĐ cùng khoản dự phòng trong file `05`. | Trước khi phát sinh chi phí, đối chiếu giá/quota tại thời điểm mua và ghi lại khoản chi thực tế; sự phê duyệt baseline không đồng nghĩa đã mua dịch vụ. |

## 5. Việc cần xác nhận để hoàn thiện baseline

- Từng thành viên xác nhận số giờ rảnh trung bình thực tế mỗi tuần; riêng tuần 21–27/12 và các ngày thứ Tư/thứ Bảy chỉ giảm giờ khả dụng theo lịch cá nhân, không tính bằng 0 mặc định.
- Focus Factor `0.75` là giá trị nhóm trưởng đã chọn cho kịch bản; chỉ đổi nếu dữ liệu thực tế của nhóm cho thấy cần điều chỉnh trong khoảng `0.70–0.80`.
- Ma trận kỹ năng hiện là ước lượng theo vai trò; nếu giảng viên yêu cầu tự đánh giá, từng thành viên xác nhận hoặc đề nghị chỉnh điểm. Nhóm thống nhất các backup đề xuất trước khi dùng làm phân công.
- Người có tên ở cột R lập O/M/P và Basis of Estimates cho các WBS được giao trong file PERT; nhóm kiểm tra công việc ẩn và tránh đếm trùng effort.
- Đối chiếu 26 mã với mục công việc Task02; điền link/ID và assignee thực tế sau khi xác minh Project. Báo cáo Task02 hiện chưa xác nhận những trường này.
- Sau cân bằng tải, cập nhật E và ngày đã thống nhất lên Project; kiểm tra lại Capacity, Utilization và chênh lệch giữa các thành viên trước khi nộp.
- Xác nhận khả năng chạy trên laptop, phương án API/dữ liệu và mức chi tối đa; không đưa secret hoặc dữ liệu cá nhân nhạy cảm lên GitHub.
