# 04. Checklist kiểm tra ước lượng nguồn lực

> **Người phụ trách:** Nguyễn Cẩm Vân (QA/Risk). Hãy đánh dấu `[x]` chỉ khi có minh chứng kiểm tra được. Nếu chưa có dữ liệu hoặc thao tác, giữ `[ ]` và nêu việc còn thiếu.

| Mã | Tiêu chí tự kiểm tra | Trạng thái | Minh chứng / vị trí đối chiếu / việc còn thiếu |
|---|---|:---:|---|
| C01 | 100% gói WBS cấp 3 In-Scope và GitHub Issues tương ứng có dòng ước lượng nguồn lực. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C02 | Đã tính họp, thu thập/làm sạch dữ liệu, tích hợp, kiểm thử, sửa lỗi, báo cáo và slide. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C03 | Không đưa hạng mục Out-of-Scope Task01 vào bảng ước lượng. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C04 | Đủ 4 nhóm RBS; nguồn lực nhân sự và phi nhân lực có đơn vị thống nhất. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C05 | Tất cả gói áp dụng PERT, O ≤ M ≤ P; E và sigma được tính đúng. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C06 | Gói có sigma/chênh lệch P−O lớn được cảnh báo rủi ro tiến độ. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C07 | Có Basis of Estimates cụ thể cho từng gói, tránh số tròn thiếu căn cứ. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C08 | Dùng Focus Factor 0.70–0.80; contingency 10–20% tách riêng. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C09 | Available Hours của từng người đã trừ lịch học/thi và lịch bận thực tế. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C10 | Sau cân bằng không ai >100%; chênh Utilization hợp lý (khuyến nghị ≤20 điểm %). | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C11 | Skill Matrix do thành viên tự chấm; có Skill Gap, SPOF và kế hoạch xử lý. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C12 | Đánh giá dữ liệu, phần cứng/Cloud, chi phí và phương án dự phòng khả thi. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C13 | Estimate và Start Date/Target Date trên GitHub Projects khớp kết quả đã chốt. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C14 | 100% thành viên tự tham gia ước lượng và có ít nhất 1 commit [task03] cá nhân. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |
| C15 | Đúng nhánh/thư mục; không sửa file gốc, không đưa tệp rác vào commit. | [ ] | [Điền tên file, bảng, Issue/link/commit hoặc nêu lý do chưa đạt] |

## Kết quả rà soát

- **Số tiêu chí đạt:** [__/15]
- **Số tiêu chí chưa đạt/chờ:** [__/15]
- **Rủi ro còn tồn tại:** [Ghi rõ]
- **Hành động và người xử lý:** [Việc cần làm – người phụ trách – hạn hoàn thành]
- **Người rà soát QA/Risk:** [Họ tên]
- **Ngày rà soát:** [DD-MM-YYYY]

## Điểm kiểm tra trước khi ký xác nhận

1. Đối chiếu danh sách WBS cấp 3 trong Task01 với bảng PERT và Issues Task02.
2. Tự tính lại một số dòng E/sigma, sau đó kiểm tra tất cả các dòng và tổng Bottom-Up.
3. Kiểm tra công việc ẩn không bị bỏ sót hoặc tính hai lần.
4. Đối chiếu tải trước/sau leveling với lịch thực và ma trận RACI đã được duyệt.
5. Đối chiếu link GitHub Project, ngày cập nhật và commit cá nhân trước khi đánh dấu C13/C14.
