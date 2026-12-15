# Bộ công cụ thực hiện khảo sát giáo viên (Issue #10 – WBS 1.2.2)

Thư mục này phục vụ việc **thu thập và tổng hợp** khảo sát theo thiết kế ở [`../05_khao_sat_giao_vien.md`](../05_khao_sat_giao_vien.md).

| Tệp | Dùng để |
|---|---|
| `tao_google_form.gs` | Tự tạo Google Form đúng 19 câu hỏi và lời mời ở Mục 2–3, kèm câu hỏi đồng ý tham gia |
| `tong_hop_ket_qua.py` | Đọc tệp CSV tải từ Google Forms và sinh sẵn bảng Mục 6.1, 6.2 cùng danh sách câu trả lời mở cho 6.3 |
| `du_lieu_mo_phong.csv`, `ket_qua_mo_phong.md` | Dữ liệu **giả định** (MP1–MP5) để chạy thử quy trình tổng hợp và làm mẫu trình bày. Không phải kết quả thật |
| `.gitignore` | Chặn commit tệp `.csv` hoặc `.xlsx` chứa câu trả lời gốc |

Người thực hiện: Nguyễn Hải Nam (R/A của Issue #10).

## Bước 1. Tạo form (khoảng 3 phút)

1. Vào <https://script.google.com> và chọn **Dự án mới**.
2. Xóa đoạn `function myFunction()...`, dán toàn bộ nội dung `tao_google_form.gs`, rồi bấm **Lưu**.
3. Ở thanh trên, chọn hàm **`taoForm`** và bấm **Chạy**.
4. Google sẽ hỏi quyền. Bấm **Xem xét quyền**, chọn tài khoản, rồi chọn **Nâng cao → Đi tới dự án (không an toàn) → Cho phép**. Cảnh báo này xuất hiện vì script do chính mình tạo và chưa qua kiểm duyệt của Google.
5. Mở **Nhật ký thực thi** và copy hai link:
   - **LINK GỬI GIÁO VIÊN**: dùng ở Bước 2.
   - **LINK CHỈNH SỬA**: để xem câu trả lời. Form cũng nằm trong Google Drive của mình.
6. Mở link gửi giáo viên và tự điền thử một lần đến hết để kiểm tra. Sau đó vào **Câu trả lời → ⋮ → Xóa tất cả câu trả lời** để bỏ bài thử.

> Không đổi tên câu hỏi hay phương án trong form. Script tổng hợp nhận diện cột theo mã A1, B2, …

## Bước 2. Mời giáo viên

Mục tiêu tối thiểu là **3 giáo viên đang dạy phổ thông**, nên có từ 5 người trở lên, khác môn hoặc khác cấp học. Có thể mời thầy cô cũ, người thân là giáo viên, hoặc nhờ GVHD giới thiệu.

**Tin nhắn mời (Zalo/Messenger):**

> Em chào Thầy/Cô ạ. Em là Nam, sinh viên nhóm 08 học phần Quản lý dự án CNTT. Nhóm em đang làm dự án về một công cụ Web dùng AI hỗ trợ giáo viên tạo **bản nháp** kế hoạch bài dạy, bài giảng và hoạt động chuyên môn (thầy cô tự kiểm tra và chỉnh sửa).
>
> Em rất mong Thầy/Cô dành khoảng **10 phút** trả lời khảo sát giúp nhóm em ạ: [LINK GỬI GIÁO VIÊN]
>
> Khảo sát **ẩn danh**, không hỏi họ tên hay tên trường, chỉ dùng cho mục đích học tập. Em cảm ơn Thầy/Cô nhiều ạ!

**Nhắc lại sau 2–3 ngày, nếu chưa nhận được trả lời:**

> Em chào Thầy/Cô ạ. Em xin phép nhắc lại khảo sát 10 phút của nhóm em: [LINK]. Nếu Thầy/Cô bận thì em xin phép gọi điện khoảng 15 phút để hỏi trực tiếp cũng được ạ. Em cảm ơn Thầy/Cô!

**Nhờ GVHD hoặc bạn bè giới thiệu:**

> Em chào Thầy/Cô ạ. Nhóm 08 lớp 66HTTT1 cần khảo sát tối thiểu 3 giáo viên phổ thông cho Issue #10 (khảo sát nhu cầu soạn bài). Thầy/Cô có thể giới thiệu giúp nhóm em một vài giáo viên, hoặc cho phép em gửi link khảo sát ẩn danh vào nhóm giáo viên được không ạ? Link: [LINK]. Em cảm ơn Thầy/Cô!

## Bước 3. Nếu giáo viên muốn trả lời qua điện thoại hoặc gặp trực tiếp

1. Đọc lời mời và **xin đồng ý trước**. Chỉ ghi âm khi giáo viên đồng ý.
2. Mở link form và **hỏi lần lượt từng câu**, tự điền hộ câu trả lời của giáo viên.
3. Ghi lại giáo viên đó là người thứ mấy trả lời (theo thứ tự trong tab Câu trả lời), để dùng cho tham số `--phong-van` ở Bước 4.
4. Có thể hỏi thêm các câu 2, 5, 6 trong Mục 4 và ghi vào phiếu ở Mục 5. Phần này để trên giấy hoặc máy cá nhân, chỉ đưa lên GitHub ý chính đã ẩn danh.

## Bước 4. Tổng hợp kết quả

1. Trong form, vào **Câu trả lời → ⋮ → Tải câu trả lời xuống (.csv)**, rồi giải nén ra tệp `.csv`.
2. Chạy lệnh sau, cần Python 3 và không phải cài thêm thư viện:

```bash
python tong_hop_ket_qua.py "Khảo sát....csv" --phong-van 2 --ra ket_qua_tong_hop.md
```

   Bỏ `--phong-van` nếu tất cả tự điền. Nếu có nhiều người được phỏng vấn, ghi dạng `--phong-van 2,4`.
3. Mở `ket_qua_tong_hop.md`, copy phần **6.1** và **6.2** vào Mục 6 của `05_khao_sat_giao_vien.md`.
4. Đọc phần **câu trả lời mở**, gom thành 3–5 chủ đề (ví dụ: thiếu thời gian, AI sai kiến thức, cần đúng mẫu 5512). Điền bảng **6.3**, rồi đối chiếu với `01_dac_ta_yeu_cau.md` ở bảng **6.4**.
5. Điền **Thời gian thu thập** ở Mục 1 và bảng ở Mục 8. Cập nhật Mục 9, thêm dòng phiên bản v1.0, rồi tick các ô còn lại trên Issue #10.

> **Không commit** tệp `.csv` hay `.xlsx` gốc. Trước khi push, kiểm tra lại các câu trả lời mở để chắc chắn không còn tên người, tên trường hay tên học sinh.

## Nếu sau khoảng 5–7 ngày vẫn chưa đủ 3 giáo viên

Làm theo Mục 8 của `05_khao_sat_giao_vien.md`: nhờ GVHD giới thiệu, rồi mới bổ sung sinh viên sư phạm năm cuối đã đi thực tập (ghi rõ là nhóm thay thế). **Phải xin GVHD chấp thuận** và ghi lại ngày, hình thức chấp thuận. Tin nhắn mẫu:

> Em chào Thầy/Cô ạ. Em là Nguyễn Hải Nam, nhóm 08 lớp 66HTTT1. Đến ngày [ngày], nhóm em mới khảo sát được [số] giáo viên đang dạy, chưa đủ 3 theo tiêu chí Issue #10. Nhóm em xin phép bổ sung [số] sinh viên sư phạm năm cuối đã đi thực tập (có ghi rõ là nhóm thay thế trong báo cáo) và dùng thêm số liệu đã công bố trong tài liệu tổng hợp nghiên cứu làm căn cứ thứ cấp. Thầy/Cô cho phép nhóm em làm như vậy được không ạ? Em cảm ơn Thầy/Cô!
