# 05. Kiểm soát thay đổi phạm vi

## 1. Mục tiêu và nguyên tắc vận hành

Tài liệu này cụ thể hóa cơ chế thực thi và giám sát thay đổi phạm vi dựa trên ma trận RACI và quy trình kiểm soát tại `04_raci_va_kiem_soat_pham_vi.md`, nhằm bảo đảm:

- **Giữ vững đường cơ sở phạm vi (Scope Baseline):** Mọi điều chỉnh liên quan đến tuyên bố phạm vi (`02_tuyen_bo_pham_vi.md`), cấu trúc phân rã công việc (`03_wbs_phan_ra_cong_viec.md`) và các deliverables bắt buộc đều phải thông qua quy trình Change Request (CR) 8 bước trước khi thực hiện.
- **Kiểm soát chặt 3 phân hệ AI cốt lõi:** Ngăn chặn tình trạng phát sinh tính năng ngoài kế hoạch (*Scope Creep*) đối với các gói công việc phát triển chính gồm soạn kế hoạch bài dạy (`1.4.3`), xây dựng nội dung bài giảng (`1.4.4`) và gợi ý hoạt động chuyên môn (`1.4.5`).
- **Minh bạch trách nhiệm và lưu vết:** Mọi đề xuất, kết quả đánh giá tác động và quyết định phê duyệt đều được gắn mã `CR-xx`, lưu vết trên GitHub và đồng bộ phiên bản tài liệu liên quan.

## 2. Đường cơ sở phạm vi và điểm kiểm soát

Đường cơ sở để xem xét CR gồm các mục tiêu SMART (`01`), deliverables/tiêu chí nghiệm thu cùng In-Scope/Out-of-Scope (`02`), 26 gói WBS cấp cuối thuộc 5 hạng mục `1.1`–`1.5` (`03`) và phân công RACI (`04`). Mỗi gói có mô tả, đầu ra/tiêu chí và deliverable; sửa mã, đầu ra hoặc ranh giới gói cần đánh giá tác động và cập nhật đồng bộ PERT/Task02 sau khi CR được duyệt. Đây là phạm vi kế hoạch; chỉ ghi sản phẩm hoàn thành khi có minh chứng.

| Thành phần baseline | Tài liệu nguồn | Câu hỏi khi đánh giá CR |
|---|---|---|
| Mục tiêu và nhu cầu giáo viên | `01_tong_quan_va_muc_tieu.md` | CR có làm lệch OBJ-01–OBJ-04 hoặc dựa trên giả định chưa được xác minh không? |
| Sản phẩm và ranh giới phạm vi | `02_tuyen_bo_pham_vi.md` | CR có đổi D1–D7, tiêu chí nghiệm thu, ba luồng cốt lõi hoặc hạng mục ngoài phạm vi không? |
| Khối lượng và đầu ra công việc | `03_wbs_phan_ra_cong_viec.md` | Gói nào được thêm/sửa/bỏ; tác động tiến độ, phụ thuộc và đầu ra là gì? |
| Người thực hiện và phê duyệt | `04_raci_va_kiem_soat_pham_vi.md` | Có người chịu trách nhiệm thực hiện/duyệt và QA cho thay đổi không? |
| An toàn và chất lượng nội dung AI | `01`–`04` | Có tăng nguy cơ nội dung sai/chưa phù hợp sư phạm, lộ dữ liệu hoặc dùng sai quyền quyết định của giáo viên không? |

**Nguyên tắc ưu tiên:** bảo vệ ba luồng chính (kế hoạch bài dạy, bài giảng, hoạt động chuyên môn), vai trò kiểm duyệt của giáo viên, thời hạn học phần và nguồn lực đã thống nhất. Công nghệ/API chỉ là phương án dự kiến cho tới khi nhóm xác nhận; CR về công nghệ phải nêu phương án, chi phí/giới hạn và ảnh hưởng tới khả năng demo.

## 3. Phân cấp thay đổi và thẩm quyền phê duyệt (CCB)

Hội đồng kiểm soát thay đổi (Change Control Board – CCB) của nhóm `nhom08-66httt1` vận hành theo phân quyền RACI với 3 cấp độ thẩm quyền như sau:

| Cấp độ thay đổi | Phạm vi ảnh hưởng | Thành viên thẩm định (C) | Thẩm quyền phê duyệt (A) |
|---|---|---|---|
| **Cấp 1: Điều chỉnh kỹ thuật & tài liệu nội bộ** | Sửa lỗi câu chữ, chuẩn hóa định dạng tài liệu, tối ưu cấu trúc mã nguồn/prompt AI nhưng **không** đổi yêu cầu chức năng, deliverables hay mốc thời gian. | Dương Việt Anh (Tech Lead), Nguyễn Lê Anh Vũ (Dev/Docs) | Nguyễn Thị Thu Hoài (PM) |
| **Cấp 2: Điều chỉnh kế hoạch & giải pháp triển khai** | Thay đổi phân công nội bộ, điều chỉnh thời gian giữa các gói WBS phụ, bổ sung công cụ hỗ trợ hoặc thay đổi tham số API AI trong ngân sách cho phép. | Nguyễn Hải Nam (BA), Dương Việt Anh (Tech Lead), Nguyễn Cẩm Vân (QA/Risk) | Nguyễn Thị Thu Hoài (PM) tổng hợp theo đồng thuận nhóm |
| **Cấp 3: Thay đổi phạm vi cốt lõi & mục tiêu** | Thay đổi mục tiêu SMART, thêm/bớt chức năng In-scope/Out-of-scope, thay đổi deliverables bắt buộc, công nghệ nền tảng hoặc yêu cầu học phần. | Toàn bộ thành viên nhóm thực hiện đánh giá tác động | **GVHD Đỗ Oanh Cường** (PM tổng hợp hồ sơ trình duyệt) |

## 4. Hướng dẫn thực thi quy trình 8 bước trên GitHub

Để bảo đảm tính nhất quán giữa hồ sơ quản lý và kho lưu trữ `ThuHoai10/nhom08-66httt1`, quy trình 8 bước tại mục 3.2 của `04_raci_va_kiem_soat_pham_vi.md` được vận hành cụ thể như sau:

1. **Bước 1 – Ghi nhận yêu cầu:** Người đề xuất mở một **GitHub Issue** mới với tiêu đề `[CR-xx] <Tên ngắn gọn yêu cầu thay đổi>`, điền đầy đủ thông tin mô tả, lý do, đầu ra mong muốn và gắn nhãn trạng thái `Đang ghi nhận`. PM (Nguyễn Thị Thu Hoài) kiểm tra tính hợp lệ và chốt mã `CR-xx`.
2. **Bước 2 – Phân loại và đánh giá ban đầu:** PM gán nhãn trạng thái `Đang đánh giá`; BA (Nguyễn Hải Nam) đối chiếu với `02_tuyen_bo_pham_vi.md` và `03_wbs_phan_ra_cong_viec.md` để xác định cấp độ thay đổi (Cấp 1, 2 hoặc 3) và danh sách deliverables bị ảnh hưởng.
3. **Bước 3 – Đánh giá tác động:** Trong vòng **24 giờ**, Tech Lead (Dương Việt Anh) bình luận phân tích tác động kỹ thuật/chi phí API; QA/Risk (Nguyễn Cẩm Vân) bình luận phân tích rủi ro phát sinh và tiêu chí kiểm thử; PM tổng hợp phương án xử lý.
4. **Bước 4 – Rà soát:** Toàn nhóm rà soát tác động so với mục tiêu SMART, quỹ thời gian và nguồn lực hiện có ngay trên Issue hoặc trong buổi họp định kỳ. Trường hợp thiếu dữ liệu thực nghiệm, PM chuyển nhãn sang `Hoãn`.
5. **Bước 5 – Phê duyệt:** Căn cứ phân cấp ở Mục 2, PM quyết định (với Cấp 1–2) hoặc trình GVHD Đỗ Oanh Cường quyết định (với Cấp 3). PM cập nhật nhãn Issue thành `Đã duyệt` hoặc `Từ chối` kèm lý do cụ thể.
6. **Bước 6 – Cập nhật đường cơ sở:** Chỉ khi Issue ở trạng thái `Đã duyệt`, các thành viên giữ vai trò **R** theo ma trận RACI mới được phép cập nhật các tệp cơ sở (`01` đến `05`, WBS, Gantt, RACI), tăng số phiên bản tài liệu và ghi rõ ngày hiệu lực.
7. **Bước 7 – Triển khai và thông báo:** Thành viên được phân công thực hiện thay đổi trực tiếp trên nhánh nhóm `nhom08-66httt1` trong thư mục `nhom08-66httt1/`, tuân thủ cú pháp commit `<loại>(nhom08-66httt1): [CR-xx] <mô-tả>`. QA/Risk kiểm tra đầu ra và PM thông báo kết quả tới cả nhóm.
8. **Bước 8 – Lưu vết:** Dev/Docs (Nguyễn Lê Anh Vũ) cập nhật kết quả vào **Sổ theo dõi thay đổi phạm vi**, đính kèm liên kết commit/Issue vào phiếu CR và đóng Issue với nhãn `Hoàn thành`.

## 5. Tiêu chí đánh giá tác động (Impact Assessment Rubric)

Khi thực hiện Bước 3, các thành viên đánh giá mức độ ảnh hưởng dựa trên thang tiêu chí chuẩn dưới đây:

| Tiêu chí đánh giá | Mức Thấp (Low) | Mức Trung bình (Medium) | Mức Cao (High) |
|---|---|---|---|
| **Phạm vi & WBS** | Chỉ chỉnh sửa chi tiết trong 1 gói công việc lá (`1.x.x`), không thêm deliverable mới. | Điều chỉnh nội dung từ 2–3 gói công việc liên quan nhưng giữ nguyên mục tiêu sản phẩm. | Thêm/bớt phân hệ chức năng, thay đổi ranh giới In-scope/Out-of-scope hoặc deliverables bắt buộc. |
| **Tiến độ & Nhân lực** | Xử lý trong vòng ≤ 1 ngày, không ảnh hưởng mốc bàn giao (Milestone). | Trễ từ 2–3 ngày ở nhánh công việc không găng, cần điều phối lại giờ công nội bộ. | Làm trễ đường găng (Critical Path) hoặc ảnh hưởng hạn nộp đồ án học phần. |
| **Kỹ thuật & Chi phí API AI** | Không đổi kiến trúc/công nghệ đã được nhóm xác nhận, luồng xử lý AI hoặc hạn mức sử dụng đã thống nhất. | Cần bổ sung trường dữ liệu, chỉnh sửa prompt hoặc tăng nhẹ lượt gọi API trong ngân sách cho phép. | Thay đổi kiến trúc/nền tảng, đổi nhà cung cấp AI hoặc vượt giới hạn chi phí/tài nguyên đã được nhóm thống nhất. |
| **Rủi ro & Chất lượng (QA)** | Không phát sinh rủi ro mới, dùng lại bộ test case hiện có (`1.5.1`). | Phát sinh rủi ro mức thấp/trung bình, cần bổ sung 1–3 test case kiểm thử hồi quy. | Tạo rủi ro nghiêm trọng về độ chính xác nội dung sư phạm của AI hoặc làm gián đoạn luồng chính. |

## 6. Quy tắc đồng bộ đường cơ sở (Baseline)

Khi một yêu cầu thay đổi được phê duyệt (`Đã duyệt`), các tài liệu liên quan phải được cập nhật đồng bộ theo bảng ánh xạ sau trước khi nghiệm thu:

| Loại thay đổi được duyệt | Tài liệu / Thành phần cần cập nhật | Người thực hiện (R) | Người phê duyệt (A) |
|---|---|---|---|
| Thay đổi mục tiêu, phạm vi In/Out-of-scope | `01_tong_quan_va_muc_tieu.md`, `02_tuyen_bo_pham_vi.md` | Nguyễn Hải Nam | Nguyễn Thị Thu Hoài |
| Thêm/bớt gói công việc hoặc deliverables | `03_wbs_phan_ra_cong_viec.md`, `04_raci_va_kiem_soat_pham_vi.md` | Dương Việt Anh, Nguyễn Cẩm Vân | Nguyễn Thị Thu Hoài |
| Thay đổi công nghệ, kiến trúc, luồng AI | `03_wbs_phan_ra_cong_viec.md`, `README.md`, mã nguồn `src/` | Dương Việt Anh, Nguyễn Lê Anh Vũ | Dương Việt Anh / PM |
| Mọi thay đổi đã có quyết định chốt | `05_kiem_soat_thay_doi_pham_vi.md` (Sổ theo dõi CR) | Nguyễn Lê Anh Vũ | Nguyễn Thị Thu Hoài |

### 6.1. Tình huống CR minh họa (không phải CR thực tế)

Các ví dụ sau chỉ minh họa cách phân loại thay đổi theo phạm vi hiện tại; nhóm không ghi nhận đây là yêu cầu đã phát sinh hoặc đã được phê duyệt.

| Tình huống đề xuất | Đánh giá sơ bộ | Hướng xử lý minh họa |
|---|---|---|
| Bổ sung trường nhập thời lượng/đối tượng học sinh vào biểu mẫu tạo kế hoạch bài dạy | Điều chỉnh trong luồng hiện có; cần kiểm tra WBS `1.4.3`, giao diện và test case liên quan. | Có thể xem xét cấp 1–2 nếu không thêm deliverable, không ảnh hưởng mốc và được người phụ trách/PM thống nhất. |
| Tạo chức năng sinh bộ slide hoặc video bài giảng hoàn chỉnh bằng AI | Mở rộng đáng kể sản phẩm; hiện được nêu ngoài phạm vi tại `02`. | Không triển khai nếu chưa có CR, đánh giá nguồn lực và phê duyệt phù hợp; có thể hoãn sang giai đoạn khác. |
| Đưa dữ liệu cá nhân học sinh vào prompt để cá nhân hóa hoạt động | Tác động đến dữ liệu nhạy cảm và nguyên tắc Out-of-Scope tại `02`. | Từ chối hoặc yêu cầu thiết kế lại theo dữ liệu giả lập/ẩn danh; mọi ngoại lệ cần đánh giá và xin phê duyệt trước. |

## 7. Biểu mẫu chuẩn và Sổ theo dõi thay đổi phạm vi

### 7.1. Quy ước điền biểu mẫu Change Request

Mọi phiếu yêu cầu thay đổi sử dụng thống nhất **15 trường thông tin** đã quy định tại Mục 4 của `04_raci_va_kiem_soat_pham_vi.md`, trong đó:
- **Mã CR:** Đánh số tăng dần `CR-01`, `CR-02`,... kèm ngày đề xuất theo định dạng `DD-MM-YYYY`.
- **Trạng thái:** Chỉ sử dụng 1 trong 6 trạng thái chuẩn: `Đang ghi nhận` | `Đang đánh giá` | `Hoãn` | `Đã duyệt` | `Từ chối` | `Hoàn thành`.
- **Kết quả triển khai và nghiệm thu:** Bắt buộc ghi rõ mã commit trên nhánh `nhom08-66httt1` và người xác nhận QA.

### 7.2. Sổ theo dõi thay đổi phạm vi (Change Log)

| Mã CR | Ngày | Người đề xuất | Nội dung thay đổi | Ảnh hưởng | Quyết định | Người phê duyệt | Trạng thái |
|---|---|---|---|---|---|---|---|
| `CR-01` | 31-12-2026 | Giảng viên / Mô phỏng Task 02 | Tích hợp đồng bộ kế hoạch bài dạy với hệ thống LMS của trường ([#29](https://github.com/ThuHoai10/nhom08-66httt1/issues/29)) | Ngoài phạm vi 26 gói WBS; phát sinh API/bảo mật LMS | Từ chối (Out-of-Scope) | Nguyễn Thị Thu Hoài (PM) | Đóng (`not planned`) |

## 8. Chốt baseline và rà soát đồng bộ

Trước khi xem bộ hồ sơ là baseline thống nhất, PM và người phụ trách các tài liệu đối chiếu:

- [x] Mục tiêu OBJ tại `01` liên kết với deliverables D1–D7 tại `02`.
- [x] Tiêu chí nghiệm thu và ranh giới In-Scope/Out-of-Scope tại `02` được phản ánh trong WBS `03`.
- [x] Mỗi gói WBS cấp cuối có tối thiểu một `R` và đúng một `A` trong ma trận `04`.
- [x] Thẩm quyền, trạng thái, bước xử lý CR ở `04` và `05` không mâu thuẫn.
- [x] Thông tin công nghệ chưa được nhóm xác nhận được ghi là phương án đề xuất (được chốt chi tiết ở `1.3.4`).
- [x] Change Log ghi nhận `[CR-01]` ([#29](https://github.com/ThuHoai10/nhom08-66httt1/issues/29)); các ví dụ minh họa tại mục 6.1 được đánh dấu riêng.

Mỗi lần CR được duyệt, cập nhật các tài liệu bị ảnh hưởng cùng lúc, ghi mã CR, ngày hiệu lực và commit liên quan. Chỉ nâng phiên bản baseline sau khi PM và người phụ trách tài liệu hoàn tất rà soát; việc đánh số phiên bản cụ thể do nhóm thống nhất.
