# Benchmark ResearchReader 1.1

Ngày 13/12/2026 trên Windows x64, CPython 3.11 và PDFium qua pypdfium2 5.15.2. Dữ liệu đo [V1.0](benchmark-v10.json) và [V1.1](benchmark-v11.json) gồm ba lần chạy cho mỗi bản. Mã nguồn V1.0 lấy từ tag cục bộ `researchreader-v1.0.0` tại `c34c7e0`. Dùng cùng [script](../scripts/benchmark_reader.py) và cùng tệp cho hai phiên bản. Không gọi AI.

## Kết quả

| Nhóm và nguồn PDF | Trang | Trích xuất V1.0 → V1.1 (giây) | Ký tự prompt V1.0 → V1.1 | Bằng chứng trang 2 |
| --- | ---: | ---: | ---: | --- |
| AI · [Direct Preference Optimization](https://arxiv.org/abs/2305.18290) | 27 | 0,548 → 0,577 | 30.891 → 15.973 | Thiếu → Có |
| ML · [Deep Residual Learning](https://arxiv.org/abs/1512.03385) | 12 | 0,319 → 0,320 | 30.890 → 15.877 | Thiếu → Có |
| Data Science · [Data Cards](https://arxiv.org/abs/2204.01075) | 51 | 0,455 → 0,481 | 25.141 → 16.330 | Thiếu → Có |
| Statistics · [Kernel Two-Sample Problem](https://arxiv.org/abs/0805.2368) | 43 | 0,603 → 0,613 | 30.776 → 15.716 | Thiếu → Có |
| Data Engineering · [Learned Index Structures](https://arxiv.org/abs/1712.01208) | 30 | 0,558 → 0,552 | 30.525 → 16.223 | Thiếu → Có |

- Cả hai bản đều có chữ ở 163/163 trang. Mỗi paper có 3 cụm ở trang đầu, 1 ở trang 2 và 1 ở trang giữa. Tìm thấy 25/25 cụm sau chuẩn hóa NFKC và gộp khoảng trắng. Ba cụm đầu theo đúng thứ tự trong 5/5 paper. ResNet có hai cột, DPO có phần văn bản một cột. Các cụm được chọn sau khi xem mẫu. Bộ này phục vụ phát hiện hồi quy và có thiên lệch chọn mẫu.
- Hàm định vị nhận 25 khối văn bản mẫu, trả về 25 hộp có nguồn text hoặc head, đúng trang và nằm trong [0,1] ở cả hai bản. Chưa đo độ trùng khít pixel với vùng do người đánh dấu.
- Tổng thời gian trích chữ, tọa độ và ghi tệp cho 5 PDF ở ba lượt V1.0 là 2,452 / 2,525 / 2,535 giây, V1.1 là 2,530 / 2,455 / 2,662 giây. Trung vị tổng tăng 0,005 giây. Chưa có bằng chứng tăng tốc. Mỗi dòng trong bảng là trung vị riêng. Đo luân phiên, không xóa cache hệ điều hành, có tác vụ khác chạy cùng máy. Không tính render ảnh, mạng, model hoặc thời gian đọc toàn bài.
- Trên paper chưa dịch, mỗi câu hỏi nêu trang PDF 2 và ba từ đầu của cụm đích. Chỉ tính đạt khi toàn cụm có trong phần nguồn của trang 2, không tính câu hỏi. Kết quả từ 0/5 lên 5/5 do trang được hỏi có thể nhận tới 12.000 ký tự trích xuất. Tổng độ dài 5 prompt giảm từ 148.223 xuống 80.119 ký tự, khoảng 45,95%. Đổi lại, các trang khác nhận ít ngữ cảnh hơn. Chưa đo câu hỏi không ghi trang, hỏi xuyên nhiều trang hoặc đánh giá suy luận.
- Bản 1.1 bỏ dòng trống phát sinh từ CRLF khi ghi tệp mới trên Windows. Tổng chữ và khoảng trắng theo cách Python đọc tệp giảm từ 443.795 xuống 435.501 ký tự. Cả hai bản còn 849 ký tự điều khiển theo bộ đếm trong script. Không tự suy đoán ký hiệu toán học bị lỗi font.
- Số ký tự không quy đổi sang token. Test giả lập kiểm tra cộng số token do CLI báo, cache và chặn gọi lại khi provider bị chặn. Chưa đo token, chi phí hay độ trễ model thật.

## Chạy lại

Từ thư mục gốc, dùng môi trường theo README. Lệnh tải chỉ cần khi thiếu PDF. Script kiểm SHA-256 trước khi xử lý và dừng nếu arXiv thay nội dung.

```powershell
New-Item -ItemType Directory -Force outputs/papers
foreach ($id in '2305.18290','1512.03385','2204.01075','0805.2368','1712.01208') {
    if (!(Test-Path "outputs/papers/$id.pdf")) {
        Invoke-WebRequest "https://arxiv.org/pdf/$id" -OutFile "outputs/papers/$id.pdf"
    }
}
git archive --format=zip -o outputs/v10.zip c34c7e0 easyread
Expand-Archive outputs/v10.zip outputs/baseline -Force
$env:PYTHONUTF8 = '1'
foreach ($i in 1..3) {
    $env:PYTHONPATH = "$pwd/outputs/baseline"
    .venv/Scripts/python.exe scripts/benchmark_reader.py outputs/papers
    $env:PYTHONPATH = "$pwd"
    .venv/Scripts/python.exe scripts/benchmark_reader.py outputs/papers
}
```

## Đánh giá nội dung còn thiếu

Nếu được phép dùng AI thật, giữ nguyên PDF, model, mức suy luận và phạm vi trang khi so sánh. Chấm riêng từng lỗi đổi dấu, số liệu, trích dẫn, điều kiện và phủ định. Đối chiếu thủ công bản dịch với bản gốc và ghi số lỗi trên tổng câu được chấm. Với hỏi đáp, chấm tính đúng của câu trả lời, trang dẫn, tính đầy đủ của bằng chứng và khả năng từ chối khi tài liệu thiếu thông tin. Chưa có số liệu so sánh với NamboRead.
