# 02. Mạng công việc và CPM — forecast theo hạn 3 tháng

## 1. Phạm vi tính

Ngày bắt đầu baseline phục hồi là **23/12/2026**; hạn 3 tháng là **23/03/2027**. Ngày 0 của mạng là 23/12. Các WBS #1–#12 đã hoàn thành được xem là các cổng đầu vào; #13 còn 2 giờ. Tổng Demand còn lại: **200,3 giờ**. Mạng giữ nguyên PERT Effort và áp dụng phần hỗ trợ 42,4 giờ đã thống nhất trong Task03.

Nguồn lực kế thừa Task03: tổng **47,07 giờ rảnh/tuần**, Focus Factor 0,75. Capacity kế hoạch trong 90 ngày là `47,07 × 0,75 × 90 / 7 = 453,89h`; đây vẫn là kịch bản kế hoạch, chưa phải lịch rảnh thực tế đã xác nhận. Dùng ngày lịch; ES/EF theo quy ước nửa mở `[ES, EF)`. D được tính từ Effort còn lại chia cho giờ hiệu dụng/ngày của người thực hiện; với hỗ trợ, lấy thời lượng lớn hơn giữa phần của R và phần hỗ trợ, làm tròn lên ngày nguyên.

Trong mạng nén: #24 làm test design đồng thời với #22 sau khi #19–#21 và #23 có đầu ra ổn định (SS+0/FF+0); #28 soạn báo cáo trong thời gian test, chốt cùng #27 (SS+0 với #26, FF+0 với #27). Nếu nhóm không chấp nhận các điều kiện fast-track này, phải đổi quan hệ thành FS và chạy lại CPM.

## 2. CPM cho phần công việc còn lại

| WBS | Issue | D (ngày) | Tiền nhiệm | ES | EF | LS | LF | TF | FF | Găng? |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---|
| `1.3.1` | #13 | 2 | — | 0 | 2 | 16 | 18 | 16 | 0 | Không |
| `1.3.2` | #14 | 8 | `1.3.1` | 2 | 10 | 18 | 26 | 16 | 16 | Không |
| `1.3.3` | #15 | 6 | — | 0 | 6 | 0 | 6 | 0 | 0 | Có |
| `1.3.4` | #16 | 7 | `1.3.3` | 6 | 13 | 6 | 13 | 0 | 0 | Có |
| `1.4.1` | #17 | 13 | `1.3.4` | 13 | 26 | 13 | 26 | 0 | 0 | Có |
| `1.4.2` | #18 | 18 | `1.3.2`, `1.4.1` | 26 | 44 | 26 | 44 | 0 | 0 | Có |
| `1.4.3` | #19 | 12 | `1.3.1`, `1.4.2` | 44 | 56 | 45 | 57 | 1 | 1 | Không |
| `1.4.4` | #20 | 13 | `1.3.1`, `1.4.2` | 44 | 57 | 44 | 57 | 0 | 0 | Có |
| `1.4.5` | #21 | 13 | `1.3.1`, `1.4.2` | 44 | 57 | 44 | 57 | 0 | 0 | Có |
| `1.4.6` | #22 | 13 | `1.4.3`, `1.4.4`, `1.4.5` | 57 | 70 | 57 | 70 | 0 | 0 | Có |
| `1.4.7` | #23 | 10 | `1.4.1` | 26 | 36 | 49 | 59 | 23 | 23 | Không |
| `1.5.1` | #24 | 11 | `1.4.3`, `1.4.4`, `1.4.5`, `1.4.7` FS; `1.4.6` SS+0/FF+0 | 59 | 70 | 59 | 70 | 0 | 0 | Có |
| `1.5.2` | #26 | 15 | `1.5.1` | 70 | 85 | 70 | 85 | 0 | 0 | Có |
| `1.5.3` | #27 | 13 | `1.5.2` | 85 | 98 | 85 | 98 | 0 | 0 | Có |
| `1.5.4` | #28 | 17 | `1.5.2` SS+0; `1.5.3` FF+0 | 81 | 98 | 81 | 98 | 0 | 0 | Có |

`ES=0` là 23/12; `EF=98` tương ứng forecast kết thúc 30/03/2027. Hạn 3 tháng là 23/03, nên forecast vượt hạn **7 ngày**. #19 có 1 ngày TF; #13/#14 có 16 ngày TF; #23 có 23 ngày TF. Các nhánh găng hội tụ:

- `#15 → #16 → #17 → #18 → (#20, #21) → #22 → #24 → #26 → #27`
- `#15 → #16 → #17 → #18 → (#20, #21) → #22 → #24 → #26 → #28`

#28 được khởi động sớm để soạn bản nháp; quan hệ FF đảm bảo không bàn giao trước khi #27 kết thúc. Mạng bao phủ 15 WBS còn Effort; 11 WBS đã Done được ghi trong Gantt lịch sử.

## 2.1. PERT–CPM: độ bất định và xác suất đạt hạn

Phân tích dùng O/M/P và `σ_E=(P−O)/6` theo giờ từ bảng PERT Task03. Vì CPM ở đây dùng Duration theo ngày lịch, quy đổi độ lệch chuẩn của mỗi gói theo cùng tỷ lệ dùng để đổi Effort kỳ vọng sang Duration của gói: `σ_Di = D_i × σ_Ei / E_i`. Đây là xấp xỉ tuyến tính để đưa PERT Effort vào CPM; nó giữ nguyên D đã tính theo capacity, nhưng không mô hình hóa đầy đủ việc nhiều người làm song song hoặc tương quan giữa các rủi ro.

Với nhánh nối tiếp đại diện `#15→#16→#17→#18→#20→#22→#26→#27`, `D_CP=98` ngày lịch. #24 không cộng thêm 11 ngày vì được lập lịch đồng thời với #22; #28 cũng chồng lấn với #26/#27. Quy đổi sigma theo `σ_Di=D_i×σ_Ei/E_i` cho các hoạt động nối tiếp của nhánh trên cho `σ_D,CP≈5,55` ngày. Do đó `Z=(90−98)/5,55≈−1,44`, tương ứng xác suất khoảng **7,5% cho riêng nhánh nối tiếp đại diện** theo xấp xỉ chuẩn.

Con số 7,5% **không phải xác suất toàn dự án**. #20/#21 cùng phải hoàn thành trước #22; #24 có ràng buộc SS/FF với #22; #27/#28 cùng là đầu ra cuối và có ràng buộc SS/FF. Muốn có xác suất toàn mạng cần tính lại theo mạng có các quan hệ chồng lấn và biến động capacity, tốt nhất bằng mô phỏng PERT/Monte Carlo. Ngoài ra, dữ liệu hiện còn lệch: CPM cho #22 ES=57, #24 ES=59 (ngầm SS+2/FF+0), nhưng phần mô tả lại ghi SS+0/FF+0; #26 ES=70, #28 ES=81 (ngầm SS+11/FF+0), trong khi mô tả ghi SS+0/FF+0. Vì vậy Z trên đây là chỉ số minh họa có giả định; cần Việt Anh xác nhận lag và chạy lại trước khi PM coi là kết quả nghiệm thu.

Kết luận PERT–CPM: với forecast hiện tại, đường nối tiếp đại diện đã có Z âm và khả năng đạt 23/03 thấp. TH04 cần phân tích cân bằng tải/Fast Tracking/Crashing và chạy lại D/CPM; không giảm PERT E chỉ để làm Z dương hoặc làm hạn trông đạt.

## 3. Sơ đồ mạng PDM — phần còn lại

```mermaid
flowchart LR
  A15["#15 / 1.3.3 · 6d"]:::crit --> A16["#16 / 1.3.4 · 7d"]:::crit
  A16 --> A17["#17 / 1.4.1 · 13d"]:::crit
  A17 --> A18["#18 / 1.4.2 · 18d"]:::crit
  A13["#13 / 1.3.1 · 2d · còn 2h"] --> A14["#14 / 1.3.2 · 8d"]
  A14 --> A18
  A13 --> A19["#19 / 1.4.3 · 12d"]
  A18 --> A19
  A13 --> A20["#20 / 1.4.4 · 13d"]:::crit
  A18 --> A20
  A13 --> A21["#21 / 1.4.5 · 13d"]:::crit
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
  A24 --> A26["#26 / 1.5.2 · 15d"]:::crit
  A26 --> A27["#27 / 1.5.3 · 13d"]:::crit
  A26 -. "SS+0" .-> A28["#28 / 1.5.4 · 17d"]:::crit
  A27 -. "FF+0" .-> A28
  classDef crit fill:#FEF2F2,stroke:#B91C1C,stroke-width:2.5px,color:#991B1B;
```

#1–#12 là các cổng đầu vào đã hoàn tất. #14 còn tiền nhiệm #11/#12/#13; hai tiền nhiệm đầu đã Done, nên sơ đồ phục hồi chỉ vẽ #13. CPM vượt hạn 3 tháng 7 ngày; chưa chốt biện pháp nén.

## 4. Rà soát PDM kỹ thuật, xác nhận lag SS/FF và kiểm toán CPM (Tech Lead — Dương Việt Anh, 25/12/2026)

### 4.1. Rà soát PDM kỹ thuật WBS `1.3.2–1.4.7` (#14–#23)

| WBS / Issue | Tiền nhiệm trong forecast 3 tháng | Đánh giá kỹ thuật |
|---|---|---|
| `1.3.2` (#14) | `1.2.3`, `1.2.4`, `1.3.1` (chỉ còn `#13` chưa Done) | **Hợp lệ:** wireframe cần yêu cầu, ranh giới dữ liệu và luồng giáo viên; có `TF = FF = 16d`, không chặn `#17`. |
| `1.3.3` (#15) | `1.2.4` (đã Done) | **Hợp lệ:** mô hình chức năng/dữ liệu là đầu vào bắt buộc cho kiến trúc `#16`. |
| `1.3.4` (#16) | `1.3.3` | **Hợp lệ:** kiến trúc cần mô hình chức năng, dữ liệu và luồng xử lý. |
| `1.4.1` (#17) | `1.3.4` | **Hợp lệ:** scaffold cần stack và ranh giới tích hợp đã xác nhận; nút găng kỹ thuật (`TF = 0`). |
| `1.4.2` (#18) | `1.3.2`, `1.4.1` | **Hợp lệ:** UI cần đồng thời wireframe và scaffold; nút găng có `σ_E = 3,0h` cao nhất nhánh xây dựng. |
| `1.4.3` (#19) | `1.3.1`, `1.4.2` | **Hợp lệ có điều kiện:** dùng API contract/mock schema ổn định để không phải chờ AI thật (`#23`); `TF = FF = 1d`. |
| `1.4.4` (#20) | `1.3.1`, `1.4.2` | **Hợp lệ có điều kiện (cảnh báo tải):** dùng chung AI client/mock contract; đang trùng người (`VA`) với `#21` trong cùng cửa sổ `[44, 57)`. |
| `1.4.5` (#21) | `1.3.1`, `1.4.2` | **Hợp lệ có điều kiện (cảnh báo tải):** tương tự `#20`; không thể chạy song song trên cùng 1 người (`VA`) mà không quá tải. |
| `1.4.6` (#22) | `1.4.3`, `1.4.4`, `1.4.5` | **Hợp lệ:** CRUD cần đủ 3 nhánh tạo bản nháp có contract thống nhất. |
| `1.4.7` (#23) | `1.4.1`, `1.3.4` | **Hợp lệ (cạnh dư nhẹ):** `#16 → #23` bắc cầu qua `#17`. Chạy song song `#18` chỉ khả thi khi các luồng dùng wrapper/mock và contract ổn định. |

### 4.2. Kiểm toán số học, xác nhận lag `SS+0/FF+0` và đường găng (`D_CP = 98 ngày`)

- **Kiểm toán `D` (15 WBS còn lại):** toàn bộ giá trị `D` ở bảng 01/02 khớp chính xác `ceil(max(E_R / eff_R, E_sup / eff_sup))` với `eff = giờ rảnh/tuần × 0,75 / 7` theo Task03 (`Hoài 8h`, `Nam 10h`, `VA 9,73h`, `Vân 8h`, `Vũ 11,34h`).
- **Kiểm toán `ES/EF/LS/LF/TF/FF`:** toàn bộ 15 dòng thỏa `EF = ES + D`, `LS = LF − D`, `TF = LS − ES = LF − EF`, `0 ≤ FF ≤ TF`.
- **Xác nhận lag `SS+0/FF+0` (trả lời yêu cầu PM ở mục 2.1):**
  - `SS+0` là bất đẳng thức `ES(sau) ≥ ES(trước) + 0`, **không** ép hai gói phải bắt đầu cùng ngày khi ràng buộc `FF+0` kéo muộn để tránh dở dang đầu việc.
  - `#22 → #24`: `ES(#24) = max(ES(#22)=57, EF(#22)−D(#24)=70−11=59) = 59`, `EF(#24) = 70`. **Không sai lệch**, không cần đổi mô tả thành `SS+2`.
  - `#26/#27 → #28`: `ES(#28) = max(ES(#26)=70, EF(#27)−D(#28)=98−17=81) = 81`, `EF(#28) = 98`. **Không sai lệch**, không cần đổi mô tả thành `SS+11`.
  - Điều kiện kỹ thuật: chỉ áp dụng `SS+0/FF+0` khi API contract/mock schema và các đầu ra trung gian được đóng băng trước khi chạy song song; nếu không phải chuyển về `FS` và chạy lại CPM.
- **Đường găng & hạn 3 tháng:** `D_CP = 98 ngày lịch` (`23/12/2026` → hết ngày `30/03/2027`; nửa mở `EF = 31/03/2027`), vượt hạn `23/03/2027` (`90 ngày`) đúng **7 ngày**. Nhánh găng: `#15 → #16 → #17 → #18 → (#20, #21) → #22 → #24 → #26 → (#27, #28)` (`#19` có `TF = 1`, `#13/#14` có `TF = 16`, `#23` có `TF = 23`; hạn duyệt `#13` theo forecast là ngày thứ 18: hết `09/01/2027` / nửa mở `10/01/2027`).
- **Độ nhạy cạnh `#23 → #19/#20/#21`:** nếu dùng AI thật thay vì mock, `D_CP` vẫn `98 ngày` (`EF(#23) = 36 < EF(#18) = 44`), nhưng `TF/FF` của `#23` giảm từ `23` xuống `8 ngày` (vẫn không găng).
- **Cảnh báo 3 xung đột quá tải cá nhân (cần xử lý trước khi chốt thành Schedule Baseline):**
  1. **Nghiêm trọng — Dương Việt Anh (`#20` + `#21`, `[44, 57)`):** cả hai gói đều chỉ gán cho `VA` (`12,7h + 12,7h = 25,4h`) trong 13 ngày, nhưng quỹ giờ `VA` chỉ có `13,55h` (**187,4% tải, thiếu `11,85h`**). Nếu tách tuần tự `#20 → #21`, `D_CP` tăng từ `98` lên **`111 ngày`** (kết thúc `12/04/2027`, trễ **20 ngày**). Cần chuyển bớt 1 gói hoặc bổ sung người hỗ trợ.
  2. **Nguyễn Hải Nam (`#13` + `#15`, `[0, 2)`):** `2,0h/ngày` vs capacity `1,07h/ngày` (**186,7%**; tính cả `[0, 6)`: `8,0h` vs `6,43h` = **124,4%**). Ngoài ra Task03 ghi Nam chỉ còn `6h` rảnh toàn kỳ (mâu thuẫn `10h/tuần`).
  3. **Nguyễn Cẩm Vân (`#22` + `#24`, `[59, 70)`):** `1,08h/ngày` vs capacity `0,86h/ngày` (**125,6%**; tính cả `[57, 70)`: `12,3h` vs `11,14h` = **110,4%**).

### 4.3. Kiểm toán PERT–CPM (`σ_CP`, `Z`) trên đường nối tiếp 8 nút (`ΣD = 98 ngày`)

Đối chiếu đường nối tiếp đại diện `#15 → #16 → #17 → #18 → #20 → #22 → #26 → #27` (không cộng `#24` để tránh đếm trùng cửa sổ chồng lấn với `#22`), hạn `T_s = 90 ngày` (`23/03/2027`):

| Phương pháp quy đổi `σ_D` | `Σσ²_D` | `σ_CP` (ngày) | `Z = (90 − 98) / σ_CP` | `P(T ≤ 90d)` |
|---|---:|---:|---:|---:|
| **Tuyến tính theo PM (mục 2.1):** `D_i × σ_Ei / E_i` | `30,81` | `5,55` | `-1,44` | **7,5%** |
| **Theo tốc độ người quyết định `D` (cận bảo thủ):** `σ_Ei / eff_driver` | `32,25` | `5,68` | `-1,41` | **7,9%** |
| **Theo tỷ trọng người quyết định `D`:** `σ_Ei × share_driver / eff_driver` | `28,03` | `5,29` | `-1,51` | **6,5%** |

- **Xác nhận mục 2.1:** số liệu `σ_CP ≈ 5,55 ngày`, `Z ≈ -1,44`, `P ≈ 7,5%` của PM tính **chính xác** theo công thức xấp xỉ tuyến tính trên 8 nút nối tiếp.
- **Kịch bản nếu tách tuần tự `#20 → #21` (`D_CP = 111 ngày`):** cộng thêm phương sai `#21` (`4,19`) cho `Σσ²_D = 35,01` (tính chưa làm tròn trước khi cộng), `σ_CP = 5,92 ngày`, `Z = (90 − 111) / 5,92 = -3,55`, xác suất đạt hạn **≈ 0,02%**.
- **Kết luận kỹ thuật:** tất cả phương pháp đều xác nhận lịch hiện tại **chưa khả thi đạt hạn `23/03/2027`** nếu chưa xử lý đồng thời quá tải `#20/#21`, `#13/#15`, `#22/#24` và rút tối thiểu 7 ngày trên đường găng (chưa kể phần trễ nếu phát sinh rework từ `SS/FF`).
