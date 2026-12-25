# 02. Mạng công việc và CPM — forecast theo hạn 3 tháng

## 1. Phạm vi tính

Ngày bắt đầu baseline phục hồi là **23/12/2026**; hạn 3 tháng là **23/03/2027**. Ngày 0 của mạng là 23/12. Các WBS #1–#12 đã hoàn thành được xem là các cổng đầu vào; #13 còn 2 giờ. Tổng Demand còn lại: **200,3 giờ**. Mạng giữ nguyên PERT Effort, áp dụng phân công Task04 đã đồng bộ với Task03: **64,55 giờ effort được giao hỗ trợ** trong tổng E 328,5h.

Nguồn lực kế thừa Task03: tổng **47,07 giờ rảnh/tuần**, Focus Factor 0,75. Capacity kế hoạch trong 90 ngày là `47,07 × 0,75 × 90 / 7 = 453,89h`; đây vẫn là kịch bản kế hoạch, chưa phải lịch rảnh thực tế đã xác nhận. Dùng ngày lịch; ES/EF theo quy ước nửa mở `[ES, EF)`. D được tính từ Effort còn lại chia cho giờ hiệu dụng/ngày của người thực hiện; với hỗ trợ, lấy thời lượng lớn hơn giữa phần của R và phần hỗ trợ, làm tròn lên ngày nguyên.

Trong mạng nén: #24 làm test design đồng thời với #22 sau khi #19–#21 và #23 có đầu ra ổn định (SS+0/FF+0); #28 soạn báo cáo trong thời gian test, chốt cùng #27 (SS+0 với #26, FF+0 với #27). Nếu nhóm không chấp nhận các điều kiện fast-track này, phải đổi quan hệ thành FS và chạy lại CPM.

## 2. CPM cho phần công việc còn lại

| WBS | Issue | D (ngày) | Tiền nhiệm | ES | EF | LS | LF | TF | FF | Găng? |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---|
| `1.3.1` | #13 | 2 | — | 0 | 2 | 16 | 18 | 16 | 0 | Không |
| `1.3.2` | #14 | 8 | `1.3.1` | 2 | 10 | 18 | 26 | 16 | 16 | Không |
| `1.3.3` | #15 | 7 | — | 0 | 7 | 0 | 7 | 0 | 0 | Có |
| `1.3.4` | #16 | 6 | `1.3.3` | 7 | 13 | 7 | 13 | 0 | 0 | Có |
| `1.4.1` | #17 | 13 | `1.3.4` | 13 | 26 | 13 | 26 | 0 | 0 | Có |
| `1.4.2` | #18 | 15 | `1.3.2`, `1.4.1` | 26 | 41 | 26 | 41 | 0 | 0 | Có |
| `1.4.3` | #19 | 12 | `1.3.1`, `1.4.2` | 41 | 53 | 41 | 53 | 0 | 0 | Có |
| `1.4.4` | #20 | 7 | `1.3.1`, `1.4.2` | 41 | 48 | 46 | 53 | 5 | 5 | Không |
| `1.4.5` | #21 | 7 | `1.3.1`, `1.4.2` | 41 | 48 | 46 | 53 | 5 | 5 | Không |
| `1.4.6` | #22 | 13 | `1.4.3`, `1.4.4`, `1.4.5` | 53 | 66 | 53 | 66 | 0 | 0 | Có |
| `1.4.7` | #23 | 10 | `1.4.1` | 26 | 36 | 45 | 55 | 19 | 19 | Không |
| `1.5.1` | #24 | 11 | `1.4.3`, `1.4.4`, `1.4.5`, `1.4.7` FS; `1.4.6` SS+0/FF+0 | 55 | 66 | 55 | 66 | 0 | 0 | Có |
| `1.5.2` | #26 | 11 | `1.5.1` | 66 | 77 | 66 | 77 | 0 | 0 | Có |
| `1.5.3` | #27 | 9 | `1.5.2` | 77 | 86 | 77 | 86 | 0 | 0 | Có |
| `1.5.4` | #28 | 17 | `1.5.2` SS+0; `1.5.3` FF+0 | 69 | 86 | 69 | 86 | 0 | 0 | Có |

`ES=0` là 23/12; `EF=86` tương ứng hoàn thành hết ngày 18/03/2027 (ngày kết thúc nửa mở là 19/03). Hạn 23/03 còn **4 ngày dự phòng**. #20/#21 có 5 ngày TF; #13/#14 có 16 ngày TF; #23 có 19 ngày TF. Đường găng mới là:

- `#15 → #16 → #17 → #18 → #19 → #22 → #24 → #26 → #27`
- `#15 → #16 → #17 → #18 → #19 → #22 → #24 → #26 → #28`

#28 được khởi động sớm để soạn bản nháp; quan hệ FF đảm bảo không bàn giao trước khi #27 kết thúc. Mạng bao phủ 15 WBS còn Effort; 11 WBS đã Done được ghi trong Gantt lịch sử.

## 2.1. PERT–CPM: độ bất định và xác suất đạt hạn

Phân tích dùng `σ_E=(P−O)/6` theo giờ từ bảng PERT Task03. Do D thay đổi theo phân chia effort R/hỗ trợ, độ bất định Duration được xấp xỉ tuyến tính bằng `σ_Di = D_i × σ_Ei / E_i`. Phương pháp này là phép kiểm tra gần đúng, không mô hình hóa tương quan rủi ro, nguồn lực hay nhánh hội tụ đầy đủ.

Với đường nhánh kết thúc tại #27, các `σ_Di` lần lượt cho #15/#16/#17/#18/#19/#22/#24/#26/#27 là **1,03; 0,99; 2,05; 2,14; 1,76; 1,88; 1,54; 1,73; 1,49 ngày**. Cộng phương sai độc lập cho `σ_CP ≈ 5,00 ngày`; với hạn 90 ngày và `D_CP=86`, `Z=(90−86)/5,00≈0,80`, tương ứng xấp xỉ **78,8%** theo phân phối chuẩn. Nhánh kết thúc tại #28 có `σ_CP≈5,27`, `Z≈0,76`, xấp xỉ **77,6%**. Đây là xác suất gần đúng cho hai nhánh đại diện, không phải xác suất toàn dự án; các giả định Fast Tracking và capacity có thể làm kết quả thực tế khác.

Quan hệ `SS+0/FF+0` giữ cho #22→#24 và #26/#27→#28. Nếu đầu ra trung gian chưa đủ ổn định, đổi sang FS, cập nhật D và tính lại CPM/PERT–CPM. Không dùng Z 7,5% của lịch cũ.

## 3. Sơ đồ mạng PDM — phần còn lại

```mermaid
flowchart LR
  A15["#15 / 1.3.3 · 7d"]:::crit --> A16["#16 / 1.3.4 · 6d"]:::crit
  A16 --> A17["#17 / 1.4.1 · 13d"]:::crit
  A17 --> A18["#18 / 1.4.2 · 15d"]:::crit
  A13["#13 / 1.3.1 · 2d · còn 2h"] --> A14["#14 / 1.3.2 · 8d"]
  A14 --> A18
  A13 --> A19["#19 / 1.4.3 · 12d"]
  A18 --> A19
  A13 --> A20["#20 / 1.4.4 · 7d"]
  A18 --> A20
  A13 --> A21["#21 / 1.4.5 · 7d"]
  A18 --> A21
  A17 --> A23["#23 / 1.4.7 · 10d"]
  A19 --> A22["#22 / 1.4.6 · 13d"]:::crit
  A20 --> A22
  A21 --> A22
  A19 --> A24["#24 / 1.5.1 · 11d"]:::crit
  A20 --> A24
  A21 --> A24
  A23 --> A24
  A22 -. "SS+0, FF+0" .-> A24
  A24 --> A26["#26 / 1.5.2 · 11d"]:::crit
  A26 --> A27["#27 / 1.5.3 · 9d"]:::crit
  A26 -. "SS+0" .-> A28["#28 / 1.5.4 · 17d"]:::crit
  A27 -. "FF+0" .-> A28
  classDef crit fill:#FEF2F2,stroke:#B91C1C,stroke-width:2.5px,color:#991B1B;
```

#1–#12 là các cổng đầu vào đã hoàn tất. #14 còn tiền nhiệm #11/#12/#13; hai tiền nhiệm đầu đã Done, nên sơ đồ phục hồi chỉ vẽ #13. Với phương án chia tải, đường găng kết thúc hết 18/03/2027, trước hạn 23/03 bốn ngày.

## 4. Rà soát PDM kỹ thuật, xác nhận lag SS/FF và kiểm toán CPM (Tech Lead — Dương Việt Anh, 25/12/2026)

### 4.1. Rà soát PDM kỹ thuật WBS `1.3.2–1.4.7` (#14–#23)

| WBS / Issue | Tiền nhiệm trong forecast 3 tháng | Đánh giá kỹ thuật |
|---|---|---|
| `1.3.2` (#14) | `1.2.3`, `1.2.4`, `1.3.1` (chỉ còn `#13` chưa Done) | **Hợp lệ:** wireframe cần yêu cầu, ranh giới dữ liệu và luồng giáo viên; có `TF = FF = 16d`, không chặn `#17`. |
| `1.3.3` (#15) | `1.2.4` (đã Done) | **Hợp lệ:** mô hình chức năng/dữ liệu là đầu vào bắt buộc cho kiến trúc `#16`. |
| `1.3.4` (#16) | `1.3.3` | **Hợp lệ:** kiến trúc cần mô hình chức năng, dữ liệu và luồng xử lý. |
| `1.4.1` (#17) | `1.3.4` | **Hợp lệ:** scaffold cần stack và ranh giới tích hợp đã xác nhận; nút găng kỹ thuật (`TF = 0`). |
| `1.4.2` (#18) | `1.3.2`, `1.4.1` | **Hợp lệ:** UI cần đồng thời wireframe và scaffold; nút găng có `σ_E = 3,0h` cao nhất nhánh xây dựng. |
| `1.4.3` (#19) | `1.3.1`, `1.4.2` | **Hợp lệ có điều kiện:** dùng API contract/mock schema ổn định để không phải chờ AI thật (`#23`); `TF = FF = 0d`. |
| `1.4.4` (#20) | `1.3.1`, `1.4.2` | **Hợp lệ:** dùng chung AI client/mock contract; 6h rà nội dung được tách cho Vân để Việt Anh có thể giữ hai nhánh song song trong capacity. |
| `1.4.5` (#21) | `1.3.1`, `1.4.2` | **Hợp lệ:** dùng chung AI client/mock contract; 5,85h lập khung/truy vết được tách cho Hoài; Việt Anh vẫn tích hợp và nghiệm thu. |
| `1.4.6` (#22) | `1.4.3`, `1.4.4`, `1.4.5` | **Hợp lệ:** CRUD cần đủ 3 nhánh tạo bản nháp có contract thống nhất. |
| `1.4.7` (#23) | `1.4.1`, `1.3.4` | **Hợp lệ (cạnh dư nhẹ):** `#16 → #23` bắc cầu qua `#17`. Chạy song song `#18` chỉ khả thi khi các luồng dùng wrapper/mock và contract ổn định. |

### 4.2. Kiểm toán số học, xác nhận lag `SS+0/FF+0` và đường găng (`D_CP = 86 ngày`)

- **Kiểm toán `D` (15 WBS còn lại):** giá trị ở bảng 01/02 được tính bằng `ceil(max(E_R / eff_R, E_sup / eff_sup))`, với `eff = giờ rảnh/tuần × 0,75 / 7` theo Task03 (`Hoài 8h`, `Nam 10h`, `VA 9,73h`, `Vân 8h`, `Vũ 11,34h`). Phần của R và người hỗ trợ được giả định làm song song.
- **Kiểm toán `ES/EF/LS/LF/TF/FF`:** toàn bộ 15 dòng thỏa `EF = ES + D`, `LS = LF − D`, `TF = LS − ES = LF − EF`, `0 ≤ FF ≤ TF`.
- **Xác nhận lag `SS+0/FF+0` (trả lời yêu cầu PM ở mục 2.1):**
  - `SS+0` là bất đẳng thức `ES(sau) ≥ ES(trước) + 0`, **không** ép hai gói phải bắt đầu cùng ngày khi ràng buộc `FF+0` kéo muộn để tránh dở dang đầu việc.
  - `#22 → #24`: `ES(#24) = max(ES(#22)=53, EF(#22)−D(#24)=66−11=55) = 55`, `EF(#24) = 66`. **Không sai lệch**, giữ SS+0/FF+0.
  - `#26/#27 → #28`: `ES(#28) = max(ES(#26)=66, EF(#27)−D(#28)=86−17=69) = 69`, `EF(#28) = 86`. **Không sai lệch**, giữ SS+0/FF+0.
  - Điều kiện kỹ thuật: chỉ áp dụng `SS+0/FF+0` khi API contract/mock schema và các đầu ra trung gian được đóng băng trước khi chạy song song; nếu không phải chuyển về `FS` và chạy lại CPM.
**Đường găng sau cân bằng tải:** `#15 → #16 → #17 → #18 → #19 → #22 → #24 → #26 → #27/#28`. `D_CP=86` ngày, từ 23/12/2026 đến hết 18/03/2027, còn 4 ngày so với hạn 23/03. #20/#21 có TF=5; #13/#14 TF=16; #23 TF=19. Ba xung đột tải ban đầu đã được xử lý trong phương án: giờ hỗ trợ #15/#16 không còn lấy từ Nam; Việt Anh giữ 13,55h trên #20/#21 và phần tách được giao Vân/Hoài; 3h hỗ trợ #22 chuyển từ Vân sang Hoài.

### 4.3. PERT–CPM sau cân bằng tải

CPM sau cân bằng tải kết thúc hết **18/03/2027**, còn 4 ngày đến hạn. Xấp xỉ PERT–CPM cho hai nhánh kết thúc tại #27/#28 lần lượt cho σCP≈5,00/5,27 ngày, Z≈0,80/0,76 và xác suất khoảng 78,8%/77,6%. Đây không phải xác suất toàn dự án; cần theo dõi rework và khả năng giữ Fast Tracking. Không dùng xác suất 7,5% của phương án cũ.

* **Lưu ý nhánh #28 (σ_CP = 5,27 ngày):** Tổng phương sai 8 gói tuần tự #15–#26 (không tính #27) là 22,82 ngày². Suy ngược từ σ_CP = 5,27 thu được σ_D,#28 ≈ √(5,27² − 22,82) ≈ 2,23 ngày.
* **Quy ước mốc ngày (nửa mở [0, 90)):** Ngày   là 23/12/2026. Với EF = 86, ngày làm việc cuối là hết 18/03/2027 (mốc nửa mở 19/03/2027). Hạn 90 ngày lịch kết thúc hết 22/03/2027 (mốc nửa mở 23/03/2027), nên dự trữ thực tế còn **4 ngày lịch trọn vẹn** (19/03–22/03/2027).
