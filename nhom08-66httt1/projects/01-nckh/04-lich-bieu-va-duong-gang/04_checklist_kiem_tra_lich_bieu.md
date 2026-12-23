# 04. Checklist kiểm tra lịch biểu TH04

**Trạng thái:** Bốn file TH04 đã được commit bằng `553061e` và push lên nhánh `nhom08-66httt1` ngày 22/12/2026. GitHub Projects chưa được đồng bộ theo CPM; ảnh Roadmap thật chưa được lưu.

| Mã | Tiêu chí | Kết quả | Minh chứng/vị trí |
|---|---|---|---|
| **S01** | 100% WBS cấp 3 In-Scope có trong Duration/CPM; không Out-of-Scope. | Đạt | 01 mục 2; 02 mục 2 |
| **S02** | E→D dùng giờ khả dụng trực tiếp, không chia 8h/ngày. | Đạt theo phân công hỗ trợ TH03 | 01 mục 1–2 |
| **S03** | Có xét tuần thi/tuần bận. | Một phần: capacity bình quân TH03; thiếu giờ từng ngày | 01 mục 1; 03 mục 1 |
| **S04** | PDM có lý do; DAG không vòng lặp/nút mồ côi. | Đạt trong draft, chờ PM/Tech Lead rà | 01 mục 2–3 |
| **S05** | ES/EF đúng toàn bộ. | Đạt | 02 mục 2 |
| **S06** | LS/LF đúng toàn bộ. | Đạt | 02 mục 2 |
| **S07** | TF/FF đúng; 0≤FF≤TF. | Đạt | 02 mục 2 |
| **S08** | Đường găng liên tục và được tô nổi. | Đạt trong draft | 02 mục 3 |
| **S09** | D_CP, σ_CP, Z đúng. | Đạt; cảnh báo không đạt mục tiêu | 02 mục 4 |
| **S10** | Gantt khớp CPM. | Đạt trong draft; chưa phải baseline cam kết | 03 mục 1,4 |
| **S11** | Nén có rút ngắn, tải và critical path mới. | Chưa đạt: chưa lượng hóa/đồng bộ hỗ trợ | 03 mục 3 |
| **S12** | Baseline trong khung học phần và khớp Milestone. | Chưa đạt: draft kết thúc 03/03/2027, sau hạn 02/01/2027 | 03 mục 4 |
| **S13** | Issues khớp ngày, label và ảnh Roadmap. | Chưa cập nhật Project; ảnh chưa có | 03 mục 5; images/roadmap_baseline.png |
| **S14** | Mỗi thành viên rà lịch và có commit [task04]. | Chưa xác nhận; từng thành viên cần tự rà/commit | Nhật ký commit còn trống |
| **S15** | Không sửa main/file gốc, không thêm rác. | Đạt; bốn file TH04 đã commit/push. Hai tệp DOCX/PPTX ngoài phạm vi vẫn chưa theo dõi và không được đưa vào commit. | Commit `553061e`; `git status` |

## Nhật ký đối chiếu

| Ngày | Nội dung | Kết quả |
|---|---|---|
| 22/12/2026 | Pull nhánh và đối chiếu 26 WBS/PERT. | E theo từng dòng cộng 328,6h, tổng hợp TH03 ghi 328,5h. |
| 22/12/2026 | Đưa các hỗ trợ được nêu trong TH03 vào capacity của từng WBS. | 100 ngày CPM; hạn 02/01/2027 vẫn không đạt. |
| 22/12/2026 | Commit và push bốn file TH04 bản nháp lên nhánh nhóm. | Commit `553061e`; chưa phải lịch đã đồng bộ lên GitHub Projects. |
| Chờ | PM/Tech Lead rà PDM, nguồn lực, tiến độ thực tế và phương án nén. | Cần tính lại CPM/Gantt. |
| Chờ | Cập nhật Project/Roadmap và thu commit [task04] từng thành viên. | Chưa thực hiện. |

## Việc nhóm trưởng cần điều phối

1. Xác nhận với các R và người hỗ trợ rằng phân công TH03 được áp dụng đúng cho từng Issue; cập nhật RACI/Assignee.
2. Nhờ Tech Lead rà quan hệ PDM và phần có thể Fast Track.
3. Chốt lại hạn: CPM draft vẫn vượt 02/01/2027. Nếu phương án hỗ trợ đã duyệt không rút được đủ lịch, đề xuất điều chỉnh mốc qua CR.
4. Sau khi chốt, cập nhật Project, chụp Roadmap và yêu cầu từng thành viên rà/commit `[task04]`. Commit hiện tại là bản CPM draft của nhóm trưởng; cần thành viên rà nội dung và tạo commit phần việc của mình.


## Kịch bản phục hồi được PM chọn để lập kế hoạch

Mục tiêu dự báo được kéo từ 02/01 sang **09/01/2027**. Kịch bản dùng Capacity tăng tạm thời lên 22,6 giờ rảnh/người/tuần từ 22/12 đến 09/01, Focus Factor 0,75; Demand giả định còn 212,6 giờ, Capacity 217,9 giờ. Đây mới là kiểm tra tổng giờ; S11–S13 chưa đạt cho đến khi có CPM/Gantt resource-loaded, phân công hỗ trợ được nhóm xác nhận và cập nhật Roadmap.

Còn hai điểm phải xử lý trước khi chốt: cạnh PDM `1.2.3 → 1.2.4` không khớp trạng thái #11 Ready / #12 Done; và Task03 ghi chuyển 24,4 giờ cho #28 dù E của #28 là 23,0 giờ. Kịch bản TH04 giới hạn phần Hoài hỗ trợ #28 ở 20 giờ và đề xuất chuyển phần hỗ trợ còn lại sang tài liệu/kiểm thử phù hợp.
