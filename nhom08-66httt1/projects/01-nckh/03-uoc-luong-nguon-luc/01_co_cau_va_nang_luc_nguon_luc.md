# 01. Cơ cấu và năng lực nguồn lực

> **Trạng thái:** Cập nhật ngày 16/12/2026 để tách năng lực toàn kỳ khỏi năng lực còn lại đến **02/01/2027**. Nhóm trưởng xác nhận ngày kết thúc, mức 6 giờ/tuần và Focus Factor 0,75. Từ tối đa 107 giờ rảnh cá nhân trong chặng cuối, kế hoạch dành 15 giờ cho dự án (Capacity hiệu dụng 11,25 giờ), phân bổ 5h (16–20/12), 4h (21–27/12), 6h (28/12–02/01) để giảm tải tuần thi. Nhóm trưởng đồng ý hỗ trợ dự phòng, phạm vi cụ thể chờ nhóm thống nhất. Nguyễn Hải Nam xác nhận ngày 15/12 tổng 30 giờ rảnh toàn kỳ, bận thi tuần 14–20/12 và đồng ý làm người dự phòng. Nguyễn Cẩm Vân xác nhận ngày 15/12 mức trung bình 6 giờ/tuần và Focus Factor 0,75 tại [Issue #3](https://github.com/ThuHoai10/nhom08-66httt1/issues/3#issuecomment-7740081388); giờ còn lại của Nam và Vân chưa được xác nhận riêng. Giờ rảnh của Việt Anh và Anh Vũ vẫn là giả định. Đối chiếu WBS với Task01 và ma trận Task02 tại [`02_bang_anh_xa_wbs_issues.md`](../02-github-projects/02_bang_anh_xa_wbs_issues.md).

## 1. Cơ cấu nguồn lực (RBS)

| RBS | Nguồn lực | Đơn vị cần ghi nhận | Cơ sở hiện tại / việc cần xác nhận |
|---|---|---|---|
| 1 | Nhân lực | Person-hours; kỹ năng 1–5; giờ khả dụng/tuần; Focus Factor | 5 thành viên theo `danhsachnhom.md`; kế hoạch tạm dùng 6 giờ/tuần/người và Focus Factor 0,75. Phải thay bằng số giờ từng người xác nhận trước khi chốt baseline. |
| 2 | Hạ tầng và thiết bị | Cấu hình CPU/RAM/GPU; giờ GPU; tháng thuê | Phương án đề xuất là dùng laptop cá nhân và chạy demo local; chưa có thông số máy từng thành viên. Chỉ tính GPU/cloud/VPS nếu nhóm chọn phương án cần dùng. |
| 3 | Phần mềm, API và dữ liệu | Tài khoản; lượt gọi/token; dung lượng; giấy phép | Dùng Git/GitHub và công cụ phát triển dự kiến trong `danhsachnhom.md`; nhà cung cấp API AI và nguồn dữ liệu chưa được nhóm chốt. Chỉ dùng dữ liệu minh họa/ẩn danh; không đưa khóa API hoặc dữ liệu cá nhân học sinh lên repository. |
| 4 | Ngân sách và dự phòng | VNĐ; chi phí trực tiếp; dự phòng 10–20% | Kịch bản cơ sở ưu tiên công cụ miễn phí và demo local; khoản chi trả phí chỉ phát sinh khi nhóm thống nhất. Đối chiếu dự toán và dự phòng trong `05_du_toan_chi_phi_va_ha_tang.md`. |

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
| Dương Việt Anh | Tech Lead | 6 | 6 (trung bình, giả định) | 0,75 | 27,0 | Lịch bận chung tạm áp dụng; xác nhận theo lịch cá nhân |
| Nguyễn Cẩm Vân | QA/Risk | 6 | 6 (trung bình, **đã xác nhận**) | 0,75 | 27,0 | Xác nhận ngày 15/12/2026; có thể giảm giờ trong tuần thi và các ngày học bận |
| Nguyễn Lê Anh Vũ | Dev/Docs | 6 | 6 (trung bình, giả định) | 0,75 | 27,0 | Lịch bận chung tạm áp dụng; xác nhận theo lịch cá nhân |
| **Tổng kịch bản** |  |  |  |  | **130,5** | 3 người theo giả định 27 giờ + Vân 27 giờ theo mức trung bình đã xác nhận + Nam 22,5 giờ đã xác nhận. Có thể thấp hơn nếu tuần thi làm giảm giờ rảnh thực tế. |

Kế hoạch nên ưu tiên phiên làm việc dài vào các ngày ít vướng lịch học; không mặc định thứ Tư, thứ Bảy hoặc tuần 21–27/12 là không làm được. Nếu giờ rảnh thực tế trung bình thấp hơn 6 giờ/tuần trong giai đoạn thi, cập nhật Capacity bằng số giờ thấp hơn thay vì loại bỏ cả tuần.

Theo PERT hiện tại, Demand toàn kỳ là **328,5 giờ**; capacity toàn kỳ theo kịch bản là **130,5 giờ**, gồm 3 giả định × 27 giờ, Vân 27 giờ theo mức trung bình đã xác nhận và Nam 22,5 giờ đã xác nhận từ 30 giờ rảnh toàn kỳ. Chênh lệch 198,0 giờ là cảnh báo cho toàn kỳ, nhưng chưa cho biết khối lượng còn lại tại ngày rà soát vì một số WBS đã hoàn thành hoặc đang làm. Ngày 16/12 còn 18 ngày tính cả hai đầu mốc đến 02/01/2027; cần cập nhật bảng dưới đây bằng trạng thái Issue, giờ đã dùng và khả năng tham gia còn lại trước khi đánh giá tải cho chặng cuối.

### 2.1. Dữ liệu cần có để tính capacity và Demand còn lại

Với gói đã hoàn thành, ghi giờ thực tế nếu có time log; nếu không có, nhóm R đưa ra số hồi cứu và ghi rõ đó là ước lượng. Với gói đang thực hiện, ghi phần effort còn lại do R đánh giá; với gói chưa bắt đầu, dùng E PERT hiện hành cho đến khi R xác nhận. Giờ khả dụng còn lại do mỗi thành viên tự xác nhận cho khoảng 16/12/2026–02/01/2027; áp dụng Focus Factor sau đó.

| Thành viên | Trạng thái WBS/Issue đã làm đến 16/12 | Giờ đã dùng cho phần hoàn thành/đã làm (h; thực tế hoặc hồi cứu) | Demand còn lại (h; từ WBS chưa xong) | Giờ có thể dành từ 16/12 đến 02/01 (trước Focus Factor) | Capacity còn lại hiệu dụng (× 0,75) | Nguồn xác nhận/ngày |
|---|---|---:|---:|---:|---:|---|
| Nguyễn Thị Thu Hoài | `1.1.1` (#1), `1.1.2` (#2), `1.1.7` (#8) Done; không có WBS đang làm | `1.1.1`: 8h; `1.1.2`: 12h; `1.1.7`: 18h; **tổng 38h**. Mốc 2 ngày là khoảng thời gian rảnh, không phải phép quy đổi effort | **0 giờ theo các WBS R của Hoài** (các gói đã làm đều Done) | **15,0** | **11,3** | Trạng thái theo ảnh Project và xác nhận của nhóm trưởng; effort từng WBS do nhóm trưởng xác nhận ngày 16/12 |
| Nguyễn Hải Nam | `1.1.3` (#6), `1.2.1` (#9), `1.2.4` (#12) Done; `1.2.2` (#10) In Progress; các WBS R khác chưa hiện trạng thái trong ảnh | Giờ đã dùng chưa cung cấp; `1.2.2` còn **12h** | **31,6h** = 12h còn lại `1.2.2` + 12,3h `1.2.3` + 7,3h `1.3.1` (chưa bắt đầu, dùng E PERT) | Chờ xác nhận; 30 giờ là tổng rảnh toàn kỳ, chưa phải số giờ còn lại | Chờ xác nhận | Ảnh Project và nhóm trưởng xác nhận 12h còn lại `1.2.2` ngày 16/12; trạng thái các gói Nam khác cần đối chiếu |
| Dương Việt Anh | `1.1.4` (#5) Done; các WBS R khác chưa hiện trạng thái trong ảnh | Giờ đã dùng chưa cung cấp | **75,2h** = tổng E 87,5h trừ E 12,3h của `1.1.4`; tạm tính các gói khác chưa bắt đầu | Chờ xác nhận | Chờ xác nhận | Ảnh Project cho `1.1.4`; E lấy từ bảng PERT, trạng thái các gói khác chờ đối chiếu |
| Nguyễn Cẩm Vân | `1.1.5` (#3) Done; các WBS R khác chưa hiện trạng thái trong ảnh | Giờ đã dùng chưa cung cấp | **32,3h** = tổng E 40,5h trừ E 8,2h của `1.1.5`; tạm tính các gói khác chưa bắt đầu | Chờ xác nhận | Chờ xác nhận | Ảnh Project cho `1.1.5`; E lấy từ bảng PERT, trạng thái các gói khác chờ đối chiếu |
| Nguyễn Lê Anh Vũ | `1.1.1` (#1) và `1.1.6` (#7) Done; các WBS R khác chưa hiện trạng thái trong ảnh | `1.1.1`: 8h theo nhóm trưởng; giờ đã dùng `1.1.6` chưa cung cấp | **90,6h** = tổng E 102h trừ E 3,2h `1.1.1` và E 8,2h `1.1.6`; tạm tính các gói khác chưa bắt đầu | Chờ xác nhận | Chờ xác nhận | Ảnh Project cho #1/#7, nhóm trưởng cung cấp 8h cho `1.1.1`; trạng thái các gói khác chờ đối chiếu |
| **Tổng** | **9 WBS Done, 1 In Progress (Nam #10); các gói còn lại chưa xác định trạng thái từ ảnh** | **Chưa đủ giờ thực tế/hồi cứu để cộng tổng** | **229,7h tạm tính**, chỉ cho các WBS chưa Done đã nêu và giả định các gói không xuất hiện trong ảnh chưa bắt đầu | **Chưa đủ dữ liệu** | **Chưa đủ dữ liệu** | Ảnh Project và thông tin nhóm trưởng ngày 16/12; phải đối chiếu phần còn lại của Board trước khi chốt tổng |

Khi có số liệu, tính `Utilization còn lại = Demand còn lại / Capacity còn lại hiệu dụng × 100%`. Gói đang In Progress phải dùng effort còn lại do R đánh giá, không lấy nguyên E toàn gói nếu một phần việc đã thực hiện. Kết quả này là đầu vào cho bảng trước/sau cân bằng trong file `03_danh_gia_va_can_bang_nguon_luc.md`.

> 107 giờ là tổng quỹ rảnh cá nhân mà Hoài báo có thể dùng cho công việc khác trong chặng cuối, không phải cam kết dành cho dự án. Theo đề nghị giảm tải trong tuần thi, tạm lập kế hoạch 15 giờ dự án cho 18 ngày còn lại, xấp xỉ giả định 6 giờ/tuần đã dùng ở kịch bản toàn kỳ; Capacity hiệu dụng = 15 × 0,75 = 11,25 giờ. Đây là mức phân bổ kế hoạch đề xuất, không phải giờ thực tế đã làm. Giờ đã dùng và Demand còn lại vẫn cần đối chiếu Issue/time log trước khi kết luận tải.

Khi rà tải, ưu tiên xem xét chuyển phần hỗ trợ có thể tách riêng—chuẩn bị tài liệu, dữ liệu kiểm thử, chạy hồi quy, tổng hợp báo cáo/slide—cho thành viên còn capacity và phù hợp kỹ năng. Nhóm trưởng đồng ý hỗ trợ dự phòng; phạm vi hỗ trợ cần được nhóm chốt theo đầu việc và kỹ năng, không tự đổi RACI/Assignee. Nếu chuyển trách nhiệm chính, nhóm phải thống nhất và cập nhật đồng bộ RACI, PERT, Issue/Assignee. Các gói kiến trúc và tích hợp kỹ thuật cần giữ người có chuyên môn làm R; có thể bố trí người dự phòng pair work cho phần phù hợp để giảm phụ thuộc.

## 3. Ma trận kỹ năng (thang 1–5)

Thang tham chiếu: 1 = mới làm quen; 2 = cần hướng dẫn; 3 = làm việc độc lập ở mức cơ bản; 4 = thành thạo; 5 = có thể hướng dẫn người khác. Theo yêu cầu nhóm trưởng, điểm dưới đây là **ước lượng ban đầu theo vai trò được phân công**, không phải kết quả tự đánh giá hoặc minh chứng kinh nghiệm cá nhân. Task03 checklist yêu cầu lập Skill Matrix và nêu Skill Gap/SPOF; không yêu cầu đính kèm bài tập/dự án cá nhân. Nhóm có thể điều chỉnh điểm nếu thành viên thấy mô tả vai trò chưa phản ánh đúng năng lực.

| Thành viên | PM/điều phối | BA/nghiên cứu | Kiến trúc/backend | Frontend | AI/prompt | QA/rủi ro | Tài liệu/demo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nguyễn Thị Thu Hoài (PM) | 3 | 2 | 1 | 1 | 1 | 2 | 3 |
| Nguyễn Hải Nam (BA) ✔ | 2 | 3 | 1 | 1 | 2 | 2 | 3 |
| Dương Việt Anh (Tech Lead) | 2 | 2 | 3 | 2 | 2 | 2 | 2 |
| Nguyễn Cẩm Vân (QA/Risk) | 2 | 2 | 1 | 1 | 2 | 3 | 2 |
| Nguyễn Lê Anh Vũ (Dev/Docs) | 2 | 2 | 2 | 3 | 2 | 2 | 3 |

Điểm được suy ra từ vai trò để hoàn thiện bản ước lượng; nhóm không gán hoặc bịa minh chứng bài tập/dự án. Nếu giảng viên yêu cầu self-assessment, từng thành viên cần tự xác nhận điểm của mình trước khi dùng ma trận làm baseline. ✔ = thành viên đã tự xác nhận giữ nguyên điểm (Nguyễn Hải Nam, 15/12/2026).

### Khoảng trống kỹ năng và điểm nghẽn cần theo dõi

| Skill Gap / SPOF dự kiến | WBS liên quan | Người dự phòng đề xuất | Hành động hỗ trợ/đào tạo |
|---|---|---|---|
| Kiến trúc và tích hợp AI tập trung ở Tech Lead; kỹ năng AI/prompt chưa có người được chấm trên mức cơ bản | `1.3.3`–`1.3.4`, `1.4.1`, `1.4.4`–`1.4.5`, `1.4.7` | Nguyễn Lê Anh Vũ phối hợp Dương Việt Anh | Pair review kiến trúc/API; ghi hướng dẫn chạy, xử lý timeout/quota; Vũ thực hành theo checklist trước khi nhận phần tích hợp độc lập. |
| Frontend, thao tác bản nháp và một số luồng AI tập trung ở Dev/Docs | `1.3.2`, `1.4.2`–`1.4.3`, `1.4.6`, `1.5.4` | Dương Việt Anh | Chia sẻ cấu trúc giao diện và quy trình build; Tech Lead review PR/tài liệu chạy để có thể hỗ trợ khi Vũ bận. |
| Khảo sát, truy vết và đặc tả yêu cầu tập trung ở BA | `1.2.1`–`1.2.4`, `1.3.1` | Nguyễn Thị Thu Hoài; Nguyễn Cẩm Vân hỗ trợ rà câu hỏi/dữ liệu | Dùng biểu mẫu chung để ghi nguồn, kết quả và giới hạn; PM hỗ trợ điều phối lịch, QA rà ẩn danh và tiêu chí thu thập. |
| Kiểm thử và đánh giá chất lượng tập trung ở QA/Risk | `1.5.1`–`1.5.3` | Nguyễn Hải Nam (**đã đồng ý**, 15/12/2026) và Nguyễn Lê Anh Vũ | QA hướng dẫn cách chạy test case; BA/Dev chạy hồi quy theo checklist, Vân giữ quyền tổng hợp và kết luận QA. |
| Điều phối và quyết định quản lý tập trung ở PM | `1.1.2`, `1.1.7` và các quyết định phạm vi | Nguyễn Hải Nam hỗ trợ ghi biên bản/trạng thái (**đã đồng ý**, 15/12/2026) | Duy trì log quyết định, mốc và người thay thế khi PM bận; vấn đề phạm vi vẫn theo thẩm quyền RACI/Task01. |

Các người dự phòng và hoạt động trên là **đề xuất theo vai trò**, không tự đổi RACI hoặc giao việc chính thức. Nhóm trưởng cần xin ý kiến người liên quan trước khi áp dụng; cập nhật RACI, PERT và Project nếu nhóm thống nhất đổi phân công.

## 4. Công việc phối hợp và nguồn lực phi nhân lực

Các việc phối hợp cần được tính vào effort của gói tương ứng, tránh bỏ sót hoặc đếm hai lần: họp/điều phối trong `1.1.7`; thu thập tài liệu và khảo sát trong `1.2.1`–`1.2.2`; tích hợp trong `1.4.6`–`1.4.7`; chuẩn bị dữ liệu test, chạy kiểm thử và sửa lỗi trong `1.5.1`–`1.5.3`; báo cáo, hướng dẫn, slide/demo trong `1.5.4`. Người ước lượng ghi rõ phần phối hợp đã tính trong Basis of Estimates ở file PERT.

| Nhóm nguồn lực | Baseline/đề xuất hiện có | Việc cần xác nhận |
|---|---|---|
| Thiết bị / compute | Dự kiến 5 laptop cá nhân; prototype ưu tiên chạy local, không mặc định cần GPU rời hoặc cloud. | Mỗi người xác nhận khả năng chạy stack dự kiến (React/Vite, Python/FastAPI, PostgreSQL); Tech Lead quyết định nếu cần GPU/cloud. |
| Phần mềm / API | Git/GitHub, VS Code và phần mềm mã nguồn mở; API AI chưa chốt, dự toán lựa chọn miễn phí làm baseline và phương án trả phí làm dự phòng. | Tech Lead xác nhận nhà cung cấp, hạn mức, phiên bản và chi phí trước khi đưa vào kiến trúc; không commit khóa API. |
| Dữ liệu | Dùng dữ liệu minh họa/ẩn danh; không dùng dữ liệu cá nhân học sinh. | BA xác nhận nguồn, quyền sử dụng, số lượng và công sức làm sạch; không coi khảo sát là đã có nếu chưa thu thập. |
| Ngân sách | Dự toán cơ sở ưu tiên 0 VNĐ; chi phí VPS/API chỉ là kịch bản dự phòng trong file `05_du_toan_chi_phi_va_ha_tang.md`. | Nhóm thống nhất mức trần và phê duyệt trước mọi khoản chi; ghi chi phí thực tế khi có chứng từ. |

## 5. Việc cần xác nhận để hoàn thiện baseline

- Từng thành viên xác nhận số giờ rảnh trung bình thực tế mỗi tuần; riêng tuần 21–27/12 và các ngày thứ Tư/thứ Bảy chỉ giảm giờ khả dụng theo lịch cá nhân, không tính bằng 0 mặc định.
- Focus Factor `0.75` là giá trị nhóm trưởng đã chọn cho kịch bản; chỉ đổi nếu dữ liệu thực tế của nhóm cho thấy cần điều chỉnh trong khoảng `0.70–0.80`.
- Ma trận kỹ năng hiện là ước lượng theo vai trò; nếu giảng viên yêu cầu tự đánh giá, từng thành viên xác nhận hoặc đề nghị chỉnh điểm. Nhóm thống nhất các backup đề xuất trước khi dùng làm phân công.
- Người có tên ở cột R lập O/M/P và Basis of Estimates cho các WBS được giao trong file PERT; nhóm kiểm tra công việc ẩn và tránh đếm trùng effort.
- Đối chiếu 26 mã với mục công việc Task02; điền link/ID và assignee thực tế sau khi xác minh Project. Báo cáo Task02 hiện chưa xác nhận những trường này.
- Sau cân bằng tải, cập nhật E và ngày đã thống nhất lên Project; kiểm tra lại Capacity, Utilization và chênh lệch giữa các thành viên trước khi nộp.
- Xác nhận khả năng chạy trên laptop, phương án API/dữ liệu và mức chi tối đa; không đưa secret hoặc dữ liệu cá nhân nhạy cảm lên GitHub.
