# 03. Luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động chuyên môn

- **Gói WBS:** `1.3.1` – Mô tả luồng giáo viên tạo kế hoạch bài dạy, bài giảng và hoạt động (Issue #13)
- **Deliverable:** D4 – Tài liệu thiết kế
- **Trách nhiệm:** R: Nguyễn Hải Nam (BA); A: Dương Việt Anh (Tech Lead); C: Nguyễn Lê Anh Vũ, Nguyễn Cẩm Vân
- **Căn cứ:** `01_dac_ta_yeu_cau.md`, `02_dau_vao_dau_ra_va_ranh_gioi_du_lieu.md`
- **Dùng cho:** wireframe `1.3.2`, sơ đồ chức năng/luồng xử lý `1.3.3`, bộ kiểm thử `1.5.1`

> **Trạng thái:** Bản v0.1 chờ Tech Lead (A) duyệt. Sơ đồ viết bằng Mermaid, GitHub tự hiển thị thành hình. Mã bước (`B1`, `E1`, …) dùng để truy vết từ wireframe và ca kiểm thử.

## 1. Tác nhân và điều kiện

| Tác nhân | Vai trò trong luồng |
|---|---|
| Giáo viên (tài khoản demo) | Nhập ngữ cảnh, rà soát, chỉnh sửa và quyết định lưu hoặc bỏ bản nháp |
| Hệ thống Web (frontend + backend) | Kiểm tra dữ liệu, tạo prompt, gọi AI, hiển thị, lưu trữ |
| Dịch vụ AI bên ngoài | Sinh nội dung bản nháp từ prompt |

- **Điều kiện trước:** giáo viên đã đăng nhập (FR-ACC-01).
- **Kết quả thành công:** bản nháp được giáo viên rà soát, chỉnh sửa (nếu cần) và lưu (FR-ED-02), hoặc được chủ động bỏ.

## 2. Luồng chung cho cả ba chức năng

Ba luồng có chung khung 6 bước. Chúng chỉ khác nhau ở **trường ngữ cảnh** (B2) và **cấu trúc bản nháp** (B4), mô tả ở Mục 3.

| Bước | Tác nhân | Mô tả | Yêu cầu |
|---|---|---|---|
| **B1** | Giáo viên | Chọn chức năng: Kế hoạch bài dạy / Bài giảng / Hoạt động chuyên môn | FR-CTX-01 |
| **B2** | Giáo viên | Nhập ngữ cảnh: môn học, khối lớp, chủ đề, mục tiêu (hoặc mục đích), các trường tùy chọn | FR-CTX-02, FR-CTX-03 |
| **B3** | Hệ thống | Kiểm tra dữ liệu. Nếu hợp lệ thì tạo prompt theo mẫu của luồng, gọi AI và hiển thị trạng thái "Đang tạo…" | FR-CTX-04, NFR-AI-04, NFR-PERF-01 |
| **B4** | Hệ thống | Nhận kết quả, kiểm tra đủ phần bắt buộc, hiển thị bản nháp trong vùng soạn thảo kèm nhãn "AI tham khảo" | NFR-AI-01, FR-ED-01 |
| **B5** | Giáo viên | **Rà soát và chỉnh sửa:** đọc, kiểm tra kiến thức và độ phù hợp, sửa trực tiếp; có thể Tạo lại hoặc sửa ngữ cảnh | FR-ED-01, FR-ED-05, NFR-AI-02 |
| **B6** | Giáo viên | Quyết định **Lưu** (ghi vào danh sách bản nháp) hoặc **Bỏ** (không lưu) | FR-ED-02, FR-ED-04 |

### 2.1. Sơ đồ luồng chung (kèm nhánh lỗi)

```mermaid
flowchart TD
    S([Giáo viên đã đăng nhập]) --> B1[B1. Chọn chức năng<br/>KHBD / Bài giảng / HĐCM]
    B1 --> B2[B2. Nhập ngữ cảnh<br/>môn, khối, chủ đề, mục tiêu...]
    B2 --> B3{B3. Dữ liệu hợp lệ?}
    B3 -- Không --> E1[E1. Đánh dấu trường lỗi/thiếu<br/>giữ dữ liệu đã nhập]
    E1 --> B2
    B3 -- Có --> CALL[Tạo prompt + gọi AI<br/>hiển thị 'Đang tạo...']
    CALL --> R{Kết quả từ AI?}
    R -- Lỗi / quá 60s / hết hạn mức --> E2[E2. Thông báo lỗi tiếng Việt<br/>giữ ngữ cảnh, nút Thử lại]
    E2 -- Thử lại --> CALL
    E2 -- Sửa ngữ cảnh --> B2
    R -- Rỗng / thiếu phần bắt buộc --> E3[E3. Hiển thị bản nháp + cảnh báo<br/>'Có thể thiếu: ...']
    R -- Thành công --> B4[B4. Hiển thị bản nháp<br/>+ nhãn 'AI tham khảo']
    E3 --> B5
    B4 --> B5[B5. Giáo viên rà soát, chỉnh sửa]
    B5 -- Tạo lại --> CALL
    B5 -- Sửa ngữ cảnh --> B2
    B5 --> B6{B6. Lưu hay Bỏ?}
    B6 -- Lưu --> SV{Lưu thành công?}
    SV -- Có --> OK([Bản nháp nằm trong danh sách])
    SV -- Không: mất phiên / lỗi CSDL --> E4[E4. Báo lỗi lưu<br/>giữ nội dung trên màn hình]
    E4 --> B6
    B6 -- Bỏ --> X([Quay về form, giữ ngữ cảnh])
```

## 3. Đặc thù của từng luồng

### 3.1. Luồng 1 – Kế hoạch bài dạy

| Bước | Đặc thù |
|---|---|
| B2 | Bắt buộc: môn học, khối lớp, chủ đề/tên bài, mục tiêu bài học. Tùy chọn: thời lượng (mặc định 45 phút), đặc điểm chung của lớp, yêu cầu thêm |
| B4 | Bản nháp gồm: thông tin chung, mục tiêu, thiết bị/học liệu, tiến trình các hoạt động (tên, mục tiêu, nội dung, tổ chức, sản phẩm, thời gian), ghi chú |
| B4 (kiểm tra thêm) | Nếu tổng thời gian các hoạt động lệch hơn ±10% so với thời lượng nhập thì hiển thị cảnh báo (FR-KHBD-03) |
| B5 | Giáo viên thường chỉnh: thời gian từng hoạt động, cách tổ chức cho phù hợp lớp, sản phẩm dự kiến |

```mermaid
flowchart LR
    A[Nhập môn, khối, bài,<br/>mục tiêu, thời lượng] --> B[AI tạo kế hoạch bài dạy]
    B --> C{Đủ các phần và<br/>thời gian khớp?}
    C -- Có --> D[Hiển thị bản nháp]
    C -- Thiếu phần / lệch thời gian --> W[Hiển thị kèm cảnh báo]
    W --> D
    D --> E[Giáo viên sửa mục tiêu,<br/>hoạt động, thời gian]
    E --> F{Lưu / Tạo lại / Bỏ}
```

### 3.2. Luồng 2 – Bài giảng

| Bước | Đặc thù |
|---|---|
| B2 | Bắt buộc: môn học, khối lớp, chủ đề/tên bài, mục tiêu. Tùy chọn: **mức chi tiết** (dàn ý / chi tiết), thời lượng, đặc điểm lớp, yêu cầu thêm |
| B4 | *Dàn ý:* mở đầu, các mục chính kèm ý chính, củng cố. *Chi tiết:* thêm giải thích, ví dụ và câu hỏi gợi mở cho từng mục |
| B5 | Giáo viên có thể chuyển từ dàn ý sang chi tiết bằng cách đổi mức chi tiết rồi bấm Tạo lại. Hệ thống hỏi thay thế hay giữ cả hai |

```mermaid
flowchart LR
    A[Nhập môn, khối, bài, mục tiêu<br/>+ chọn mức chi tiết] --> M{Mức chi tiết}
    M -- Dàn ý --> B1[AI tạo dàn ý]
    M -- Chi tiết --> B2[AI tạo nội dung chi tiết]
    B1 --> D[Hiển thị bản nháp]
    B2 --> D
    D --> E[Giáo viên sửa nội dung, ví dụ]
    E -- Đổi mức chi tiết + Tạo lại --> M
    E --> F{Lưu / Bỏ}
```

### 3.3. Luồng 3 – Hoạt động chuyên môn

| Bước | Đặc thù |
|---|---|
| B2 | Bắt buộc: môn học (hoặc lĩnh vực), chủ đề, **mục đích hoạt động**. Tùy chọn: khối lớp, hình thức hoạt động, đối tượng tham gia, thời lượng, số gợi ý (1–5, mặc định 3) |
| B4 | Danh sách gợi ý. Mỗi gợi ý có: tên, mục đích, đối tượng, các bước tổ chức, chuẩn bị, sản phẩm/minh chứng |
| B5 | Giáo viên có thể **chọn giữ một số gợi ý** và xóa phần còn lại trong vùng soạn thảo trước khi lưu |

```mermaid
flowchart LR
    A[Nhập lĩnh vực, chủ đề,<br/>mục đích, số gợi ý] --> B[AI gợi ý N hoạt động]
    B --> C{Đủ N gợi ý,<br/>đủ 6 thành phần?}
    C -- Có --> D[Hiển thị danh sách gợi ý]
    C -- Thiếu --> W[Hiển thị kèm cảnh báo]
    W --> D
    D --> E[Giáo viên giữ/xóa/sửa<br/>từng gợi ý]
    E --> F{Lưu / Tạo lại / Bỏ}
```

## 4. Nhánh lỗi và thiếu dữ liệu chính

| Mã | Tình huống | Phát hiện ở | Hệ thống xử lý | Giáo viên làm gì tiếp | Yêu cầu |
|---|---|---|---|---|---|
| **E1** | Thiếu trường bắt buộc, hoặc giá trị sai miền (khối 13, thời lượng 0, văn bản quá dài) | B3 (frontend và backend) | Không gọi AI. Đánh dấu từng trường lỗi kèm thông báo tiếng Việt. Giữ dữ liệu đã nhập | Sửa trường lỗi rồi gửi lại | FR-CTX-02, FR-CTX-04, NFR-SEC-03 |
| **E1b** | Văn bản nghi chứa thông tin cá nhân học sinh (ví dụ họ tên kèm điểm số) | B2 | Hiển thị nhắc nhở cố định. *(Không tự động phát hiện, vì ngoài khả năng prototype)* | Tự xóa thông tin cá nhân | FR-CTX-05, NFR-SEC-01 |
| **E2** | Dịch vụ AI lỗi, khóa không hợp lệ, quá 60 giây, hoặc vượt hạn mức | B3 | Thông báo "Chưa tạo được bản nháp, vui lòng thử lại". Ghi log mã lỗi (không ghi khóa). Giữ ngữ cảnh | Thử lại, sửa ngữ cảnh, hoặc quay lại sau | NFR-AI-03, NFR-PERF-01, NFR-AI-05 |
| **E3** | AI trả về nội dung rỗng hoặc thiếu phần bắt buộc | B4 | Nếu rỗng: xử lý như E2. Nếu thiếu phần: hiển thị kèm cảnh báo "Có thể thiếu: …" | Bổ sung tay hoặc Tạo lại | FR-KHBD-02, FR-BG-03, FR-HDCM-02 |
| **E4** | Lưu thất bại: phiên đăng nhập hết hạn, mất kết nối, lỗi CSDL | B6 | Báo lỗi, **giữ nguyên nội dung** trên màn hình, không mất phần đã sửa | Đăng nhập lại hoặc thử lưu lại; có thể sao chép nội dung trước | FR-ED-02, FR-ACC-02 |
| **E5** | Rời trang khi có thay đổi chưa lưu | B5 | Hộp xác nhận "Bạn có thay đổi chưa lưu" | Ở lại để lưu, hoặc rời trang | FR-ED-06 |
| **E6** | Nội dung AI có dấu hiệu sai kiến thức hoặc không phù hợp khối lớp | B5 (giáo viên phát hiện) | Hệ thống không tự kiểm duyệt. Nhãn AI tham khảo luôn hiển thị | Sửa tay hoặc Tạo lại. Nhóm ghi nhận vào tài liệu đánh giá giới hạn AI | NFR-AI-01, NFR-AI-02, NFR-AI-07 |

## 5. Kiểm tra theo tiêu chí hoàn thành của Issue #13

| Tiêu chí | Luồng 1 | Luồng 2 | Luồng 3 |
|---|:-:|:-:|:-:|
| Bước nhập ngữ cảnh (B2) | ✔ | ✔ | ✔ |
| Bước tạo gợi ý (B3) | ✔ | ✔ | ✔ |
| Bước xem bản nháp (B4) | ✔ | ✔ | ✔ |
| Bước rà soát, chỉnh sửa (B5) | ✔ | ✔ | ✔ |
| Nhánh thiếu dữ liệu (E1) | ✔ | ✔ | ✔ |
| Nhánh lỗi AI / kết quả thiếu (E2, E3) | ✔ | ✔ | ✔ |
| Nhánh lỗi lưu / rời trang (E4, E5) | ✔ | ✔ | ✔ |

## 6. Bàn giao cho các gói tiếp theo

- **`1.3.2` Wireframe (Nguyễn Lê Anh Vũ):** cần màn hình cho B1–B2 (form theo luồng), trạng thái chờ của B3, B4–B5 (vùng soạn thảo kèm nhãn AI), các thông báo E1–E5.
- **`1.3.3` Sơ đồ chức năng/luồng xử lý (Dương Việt Anh):** dùng B3, E2 và ranh giới dữ liệu ở tệp `02`, Mục 4.
- **`1.5.1` Bộ kiểm thử (Nguyễn Cẩm Vân):** mỗi luồng tối thiểu 1 ca thành công (B1→B6), cùng các ca E1, E2, E3, E4.

## 7. Rà soát trước khi gửi duyệt

### 7.1. Tự rà soát của người thực hiện (R)

| Hạng mục | Kết quả |
|---|---|
| Mã yêu cầu trích dẫn trong tệp này (FR-…, NFR-…) đều có trong `01_dac_ta_yeu_cau.md` | ✅ Đã đối chiếu tự động, không có mã thiếu |
| Trường đầu vào ở B2 khớp `02_dau_vao_dau_ra_va_ranh_gioi_du_lieu.md`, Mục 1 | ✅ |
| Không có bước nào yêu cầu dữ liệu cá nhân học sinh (E1b, NFR-SEC-01) | ✅ |
| 4 sơ đồ Mermaid hiển thị được trên GitHub | ✅ Đã kiểm tra bằng mermaid-cli |
| Bao phủ tiêu chí hoàn thành của Issue #13 | ✅ Mục 5 |

### 7.2. Danh mục duyệt cho người phê duyệt (A – Dương Việt Anh, Tech Lead)

- [ ] Các bước B1–B6 khả thi với kiến trúc dự kiến ở `1.3.4` (một lần gọi AI cho mỗi lần tạo, backend giữ khóa API).
- [ ] Ngưỡng chờ 60 giây ở E2 phù hợp với dịch vụ AI nhóm chọn.
- [ ] Nhánh E3 (kết quả thiếu phần) kiểm tra được ở backend hoặc frontend.
- [ ] Phần bàn giao ở Mục 6 đủ đầu vào cho `1.3.2`, `1.3.3` và `1.5.1`.

Duyệt bằng comment trên Issue #13. Nếu cần sửa, người duyệt ghi rõ mục cần sửa; người thực hiện sửa và gửi lại.

| Phiên bản | Ngày | Nội dung | Người thực hiện / duyệt |
|---|---|---|---|
| v0.1 | 10/12/2026 | Mô tả ba luồng và nhánh lỗi | Nguyễn Hải Nam |
| v0.2 | 15/12/2026 | Tự rà soát và thêm danh mục duyệt (Mục 7), gửi Tech Lead duyệt | Nguyễn Hải Nam |
| v1.0 | [Chờ duyệt] | Tech Lead duyệt | [Dương Việt Anh] |
