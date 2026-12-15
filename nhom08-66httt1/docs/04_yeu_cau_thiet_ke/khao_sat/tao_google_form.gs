/**
 * Tạo Google Form "Khảo sát nhu cầu giáo viên" theo đúng bảng hỏi ở
 * docs/04_yeu_cau_thiet_ke/05_khao_sat_giao_vien.md (Mục 2 và Mục 3).
 *
 * Cách dùng (khoảng 3 phút):
 *   1. Mở https://script.google.com -> "Dự án mới".
 *   2. Xóa nội dung mặc định, dán toàn bộ tệp này vào, bấm Lưu.
 *   3. Chọn hàm taoForm -> bấm "Chạy" -> cấp quyền cho tài khoản Google của mình.
 *   4. Mở "Nhật ký thực thi": copy LINK GỬI GIÁO VIÊN để gửi đi,
 *      LINK CHỈNH SỬA để xem và tải kết quả.
 *
 * Mỗi câu hỏi bắt đầu bằng mã (A1, B2, ...) để tong_hop_ket_qua.py nhận diện cột.
 * Phương án trả lời không chứa dấu phẩy vì Google Forms nối các lựa chọn bằng ", ".
 * Không đổi tên câu hỏi hoặc phương án nếu muốn dùng script tổng hợp.
 */
function taoForm() {
  var form = FormApp.create('Khảo sát nhu cầu của giáo viên khi soạn bài (nhóm 08 – 66HTTT1)');
  form.setDescription(
    'Kính gửi Thầy/Cô,\n\n' +
    'Chúng em là nhóm sinh viên học phần Quản lý dự án CNTT. Nhóm đang tìm hiểu nhu cầu của giáo viên ' +
    'khi soạn kế hoạch bài dạy, bài giảng và hoạt động chuyên môn, để thiết kế một công cụ Web có AI hỗ trợ ' +
    'tạo BẢN NHÁP mà giáo viên tự kiểm tra và chỉnh sửa.\n\n' +
    'Khảo sát mất khoảng 10 phút. Câu trả lời chỉ dùng cho mục đích học tập, được ẩn danh (không hỏi họ tên, ' +
    'tên trường, email) và Thầy/Cô có thể dừng bất cứ lúc nào. Xin Thầy/Cô không ghi thông tin cá nhân của học sinh.\n\n' +
    'Chúng em xin chân thành cảm ơn!'
  );
  form.setCollectEmail(false);
  form.setAllowResponseEdits(false);
  form.setProgressBar(true);
  form.setConfirmationMessage('Cảm ơn Thầy/Cô đã dành thời gian giúp nhóm!');

  // ---- Đồng ý tham gia ----
  var dongY = form.addMultipleChoiceItem()
    .setTitle('Đồng ý tham gia khảo sát')
    .setRequired(true);

  // ---- Phần A ----
  var trangA = form.addPageBreakItem().setTitle('Phần A – Thông tin chung (không định danh)');
  dongY.setChoices([
    dongY.createChoice('Tôi đồng ý tham gia khảo sát', FormApp.PageNavigationType.CONTINUE),
    dongY.createChoice('Tôi không đồng ý', FormApp.PageNavigationType.SUBMIT)
  ]);

  mot(form, 'A1. Thầy/Cô đang dạy ở cấp học nào?', ['Tiểu học', 'THCS', 'THPT'], true);
  form.addTextItem().setTitle('A2. Môn học chính Thầy/Cô dạy?').setRequired(true);
  mot(form, 'A3. Số năm kinh nghiệm giảng dạy?', ['Dưới 5 năm', '5–10 năm', '11–20 năm', 'Trên 20 năm'], true);
  mot(form, 'A4. Thầy/Cô có tham gia sinh hoạt tổ/nhóm chuyên môn định kỳ không?', ['Có', 'Không'], true);

  // ---- Phần B ----
  form.addPageBreakItem().setTitle('Phần B – Soạn bài hiện nay');
  mot(form, 'B1. Trung bình mỗi tuần Thầy/Cô dành bao nhiêu giờ để soạn kế hoạch bài dạy và bài giảng?',
    ['Dưới 2 giờ', '2–5 giờ', '6–10 giờ', 'Trên 10 giờ'], true);
  var b2 = nhieu(form, 'B2. Công việc nào tốn thời gian nhất? (chọn tối đa 2)',
    ['Viết mục tiêu bài học', 'Thiết kế hoạt động học tập', 'Chuẩn bị học liệu và ví dụ',
     'Soạn bài giảng/trình chiếu', 'Chuẩn bị hoạt động chuyên môn'], true, true);
  b2.setValidation(FormApp.createCheckboxValidation().requireSelectAtMost(2).build());
  form.addParagraphTextItem().setTitle('B3. Thầy/Cô thường gặp khó khăn gì khi soạn kế hoạch bài dạy?').setRequired(true);
  mot(form, 'B4. Thầy/Cô soạn kế hoạch bài dạy theo mẫu nào?',
    ['Theo Phụ lục IV Công văn 5512', 'Mẫu riêng của trường/tổ', 'Không theo mẫu cố định'], true, true);
  nhieu(form, 'B5. Thầy/Cô thường chuẩn bị những loại hoạt động chuyên môn nào?',
    ['Sinh hoạt tổ theo nghiên cứu bài học', 'Chuyên đề', 'Dự giờ và rút kinh nghiệm', 'Hoạt động trải nghiệm'], true, true);

  // ---- Phần C ----
  form.addPageBreakItem().setTitle('Phần C – Sử dụng AI');
  mot(form, 'C1. Thầy/Cô đã từng dùng công cụ AI (ChatGPT, Gemini, Copilot…) cho công việc giảng dạy chưa?',
    ['Thường xuyên', 'Thỉnh thoảng', 'Đã thử 1–2 lần', 'Chưa bao giờ'], true);
  nhieu(form, 'C2. Nếu đã dùng, Thầy/Cô dùng AI để làm gì? (bỏ qua nếu chưa dùng)',
    ['Soạn kế hoạch bài dạy', 'Soạn bài giảng', 'Tạo câu hỏi/đề kiểm tra', 'Tìm ý tưởng hoạt động'], false, true);
  nhieu(form, 'C3. Vấn đề lớn nhất khi dùng AI để soạn bài là gì?',
    ['Nội dung sai hoặc không chính xác', 'Không đúng chương trình/khối lớp', 'Phải viết câu lệnh dài',
     'Phải sửa nhiều', 'Lo ngại về dữ liệu'], true, true);
  mot(form, 'C4. Thầy/Cô có sẵn sàng dùng một công cụ tạo BẢN NHÁP để mình tự kiểm tra và chỉnh sửa không?',
    ['Rất sẵn sàng', 'Sẵn sàng', 'Phân vân', 'Không sẵn sàng'], true);

  // ---- Phần D ----
  form.addPageBreakItem().setTitle('Phần D – Nhu cầu với công cụ dự kiến');
  form.addGridItem()
    .setTitle('D1. Xếp hạng mức hữu ích của 3 chức năng (1 = hữu ích nhất; mỗi hạng chỉ chọn một lần)')
    .setRows(['Bản nháp kế hoạch bài dạy', 'Dàn ý/nội dung bài giảng', 'Gợi ý hoạt động chuyên môn'])
    .setColumns(['1', '2', '3'])
    .setValidation(FormApp.createGridValidation().requireLimitOneResponsePerColumn().build())
    .setRequired(true);
  nhieu(form, 'D2. Thông tin nào Thầy/Cô sẵn sàng nhập để AI tạo bản nháp phù hợp hơn?',
    ['Môn học và khối lớp', 'Tên bài/chủ đề', 'Mục tiêu bài học', 'Thời lượng',
     'Đặc điểm chung của lớp', 'Thiết bị sẵn có'], true, false);
  nhieu(form, 'D3. Thao tác nào BẮT BUỘC phải có?',
    ['Sửa trực tiếp nội dung', 'Lưu và mở lại', 'Tạo lại phương án khác', 'Tải xuống Word', 'Sao chép nhanh'], true, false);
  mot(form, 'D4. Mức độ chi tiết mong muốn của bài giảng?',
    ['Dàn ý ngắn', 'Nội dung chi tiết', 'Cả hai – tự chọn'], true);
  form.addParagraphTextItem()
    .setTitle('D5. Điều gì khiến Thầy/Cô không tin tưởng hoặc không dùng một công cụ như vậy?').setRequired(true);
  form.addParagraphTextItem().setTitle('D6. Góp ý khác cho nhóm?').setRequired(false);

  Logger.log('LINK GỬI GIÁO VIÊN: ' + form.getPublishedUrl());
  Logger.log('LINK CHỈNH SỬA (xem/tải kết quả): ' + form.getEditUrl());
}

function mot(form, tieuDe, phuongAn, batBuoc, coKhac) {
  var item = form.addMultipleChoiceItem().setTitle(tieuDe).setChoiceValues(phuongAn).setRequired(batBuoc);
  if (coKhac) item.showOtherOption(true);
  return item;
}

function nhieu(form, tieuDe, phuongAn, batBuoc, coKhac) {
  var item = form.addCheckboxItem().setTitle(tieuDe).setChoiceValues(phuongAn).setRequired(batBuoc);
  if (coKhac) item.showOtherOption(true);
  return item;
}
