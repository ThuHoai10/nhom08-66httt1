# 02. Mạng công việc và CPM — baseline phục hồi đến 09/01/2027

## 1. Phạm vi tính

Ngày chốt lịch là **23/12/2026**; ngày 0 của mạng phục hồi là 23/12. Các WBS #1–#12 đã hoàn thành được xem là các cổng đầu vào đã thỏa, không đưa Effort còn lại vào CPM. #13 còn 2 giờ. Tổng Demand còn lại: **200,3 giờ**. Mạng giữ nguyên PERT Effort; thời lượng lịch D được rút bằng tăng cường người làm, fast-track có điều kiện và phân bố công việc song song.

Nguồn lực lập lịch: **26 giờ rảnh/người/tuần**, Focus Factor 0,75, 5 thành viên; Capacity 18 ngày = `26 × 0,75 × 5 × 18 / 7 = 250,7h`. Buffer = 50,4h; utilization = 79,9%. Đây là giả định phục hồi, không phải dữ liệu đã nhập/xác minh trên Project. Dùng ngày lịch; ES/EF theo quy ước nửa mở `[ES, EF)`.

Trong mạng nén: #24 làm test design đồng thời với #22 sau khi #19–#21 và #23 có đầu ra ổn định (SS+0/FF+0); #28 soạn báo cáo trong thời gian test, chốt cùng #27 (SS+0 với #26, FF+0 với #27). Nếu nhóm không chấp nhận các điều kiện fast-track này, phải đổi quan hệ thành FS và chạy lại CPM.

## 2. CPM cho phần công việc còn lại

| WBS | Issue | D (ngày) | Tiền nhiệm | ES | EF | LS | LF | TF | FF | Găng? |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---|
| `1.3.1` | #13 | 1 | — | 0 | 1 | 2 | 3 | 2 | 0 | Không |
| `1.3.2` | #14 | 2 | `1.3.1` | 1 | 3 | 3 | 5 | 2 | 2 | Không |
| `1.3.3` | #15 | 1 | — | 0 | 1 | 0 | 1 | 0 | 0 | Có |
| `1.3.4` | #16 | 2 | `1.3.3` | 1 | 3 | 1 | 3 | 0 | 0 | Có |
| `1.4.1` | #17 | 2 | `1.3.4` | 3 | 5 | 3 | 5 | 0 | 0 | Có |
| `1.4.2` | #18 | 3 | `1.3.2`, `1.4.1` | 5 | 8 | 5 | 8 | 0 | 0 | Có |
| `1.4.3` | #19 | 3 | `1.3.1`, `1.4.2` | 8 | 11 | 8 | 11 | 0 | 0 | Có |
| `1.4.4` | #20 | 3 | `1.3.1`, `1.4.2` | 8 | 11 | 8 | 11 | 0 | 0 | Có |
| `1.4.5` | #21 | 3 | `1.3.1`, `1.4.2` | 8 | 11 | 8 | 11 | 0 | 0 | Có |
| `1.4.6` | #22 | 3 | `1.4.3`, `1.4.4`, `1.4.5` | 11 | 14 | 11 | 14 | 0 | 0 | Có |
| `1.4.7` | #23 | 3 | `1.4.1` | 5 | 8 | 8 | 11 | 3 | 3 | Không |
| `1.5.1` | #24 | 3 | `1.4.3`, `1.4.4`, `1.4.5`, `1.4.7`; `1.4.6` SS+0/FF+0 | 11 | 14 | 11 | 14 | 0 | 0 | Có |
| `1.5.2` | #26 | 2 | `1.5.1` | 14 | 16 | 14 | 16 | 0 | 0 | Có |
| `1.5.3` | #27 | 2 | `1.5.2` | 16 | 18 | 16 | 18 | 0 | 0 | Có |
| `1.5.4` | #28 | 4 | `1.5.2` SS+0; `1.5.3` FF+0 | 14 | 18 | 14 | 18 | 0 | 0 | Có |

`ES=0` là 23/12; `EF=18` là kết thúc cuối ngày 09/01. Hai nhánh cuối #27 và #28 cùng chốt ngày 09/01; TF=0. #13→#14 có 2 ngày dự trữ; #23 có 3 ngày dự trữ. Đường găng gồm hai nhánh song song hội tụ:

- `#15 → #16 → #17 → #18 → (#19, #20, #21) → #22 → #24 → #26 → #27`
- `#15 → #16 → #17 → #18 → (#19, #20, #21) → #22 → #24 → #26 → #28`

#28 được khởi động sớm để soạn bản nháp; quan hệ FF đảm bảo không bàn giao trước khi #27 kết thúc. Mạng bao phủ 15 WBS còn Effort; 11 WBS đã Done được ghi trong Gantt lịch sử.

## 3. Sơ đồ mạng PDM — phần còn lại

```mermaid
flowchart LR
  A15["#15 / 1.3.3 · 1d"]:::crit --> A16["#16 / 1.3.4 · 2d"]:::crit
  A16 --> A17["#17 / 1.4.1 · 2d"]:::crit
  A17 --> A18["#18 / 1.4.2 · 3d"]:::crit
  A13["#13 / 1.3.1 · 1d · còn 2h"] --> A14["#14 / 1.3.2 · 2d"]
  A14 --> A18
  A13 --> A19["#19 / 1.4.3 · 3d"]:::crit
  A18 --> A19
  A13 --> A20["#20 / 1.4.4 · 3d"]:::crit
  A18 --> A20
  A13 --> A21["#21 / 1.4.5 · 3d"]:::crit
  A18 --> A21
  A17 --> A23["#23 / 1.4.7 · 3d"]
  A19 --> A22["#22 / 1.4.6 · 3d"]:::crit
  A20 --> A22
  A21 --> A22
  A19 --> A24["#24 / 1.5.1 · 3d"]:::crit
  A20 --> A24
  A21 --> A24
  A23 --> A24
  A22 -. "SS+0, FF+0" .-> A24
  A24 --> A26["#26 / 1.5.2 · 2d"]:::crit
  A26 --> A27["#27 / 1.5.3 · 2d"]:::crit
  A26 -. "SS+0" .-> A28["#28 / 1.5.4 · 4d"]:::crit
  A27 -. "FF+0" .-> A28
  classDef crit fill:#FEF2F2,stroke:#B91C1C,stroke-width:2.5px,color:#991B1B;
```

#1–#12 là các cổng đầu vào đã hoàn tất. #14 còn tiền nhiệm #11/#12/#13; hai tiền nhiệm đầu đã Done, nên sơ đồ recovery chỉ vẽ #13.
