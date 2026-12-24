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
