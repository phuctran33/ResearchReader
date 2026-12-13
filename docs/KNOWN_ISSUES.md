# Vấn đề đã biết và trạng thái V1.1

Cập nhật ngày 13/12/2026. Critical dùng cho mất dữ liệu diện rộng hoặc thực thi ngoài ý muốn đã xác nhận. High dùng cho sai nội dung khoa học, sai trạng thái lưu hoặc lỗi kiểm soát bảo mật có ảnh hưởng lớn. Medium dùng cho lỗi cục bộ có cách khắc phục hoặc rủi ro giới hạn. Low dùng cho hiển thị và độ thuận tiện. Mức độ và độ chắc chắn của bằng chứng được ghi riêng.

## Còn mở

| Mức | ID | Bằng chứng và tác động | Cách xử lý hiện tại |
| --- | --- | --- | --- |
| High | Q01 | Rủi ro chưa định lượng về độ trung thành Anh–Việt và câu trả lời AI. Nếu cả hai trường nguồn và đích cùng sai so với PDF, bộ so sánh vẫn có thể cho qua. Không phát hiện được mọi trường hợp bỏ câu, đổi phủ định, đảo vai trò số liệu, citation tác giả–năm hoặc công thức độc lập. | Kiểm tra PDF gốc, đặc biệt bảng kết quả. Chưa đủ bằng chứng để xác nhận chất lượng học thuật tương đương sản phẩm khác. |
| High | SEC-05 | Tài liệu có thể làm model đưa ra nhận định sai hoặc làm theo chỉ dẫn nằm trong nguồn. Chưa đo hiệu quả chống prompt injection trên model thật. | Duy trì ràng buộc tiến trình và lọc đầu ra. Đối chiếu mọi kết luận và vị trí trích dẫn. |
| Medium | Q02 | Còn 849 ký tự điều khiển trong 5 PDF. File scan, glyph thiếu bản đồ Unicode, công thức và thứ tự cột phức tạp có thể sai. | Xem ảnh trang gốc. Không tự xóa ký hiệu chưa xác định. Các tệp trích xuất cũ chưa được ghi lại. |
| Medium | Q03 | Kiểm tra công thức và code dùng so khớp chặt. Hai cách viết TeX tương đương có thể bị từ chối. Phần số có dấu phẩy và dấu chấm được chuẩn hóa nên có thể mơ hồ về hàng nghìn. | Xem lại trang báo lỗi, thử lại phạm vi nhỏ. Dịch nhanh vùng chọn có phần giải thích và không áp dụng bộ so sánh cặp trường. |
| Medium | Q04 | Giới hạn ngữ cảnh 30.000 ký tự áp dụng cho phần toàn văn. Câu hỏi về nhiều trang, trang scan và bảng bị cắt vẫn có thể thiếu bằng chứng. Vùng chọn, hội thoại và tệp đính kèm có ngân sách riêng. | Hỏi theo trang PDF hoặc chọn đoạn ngắn. Đánh giá các trường hợp xuyên chương riêng. |
| Medium | Q05 | 11 mục Moderate trong cây công cụ build npm. Bộ cài Windows chưa ký, chưa kiểm tra nâng cấp trên máy trắng. | Xem [đánh giá bảo mật](SECURITY_REVIEW.md). Chỉ dùng bản build đã xác minh nguồn và hash. |
| Medium | Q06 | Đã kiểm tra timeout và hủy trên tiến trình trực tiếp. Các lô song song đang chạy có thể chưa dừng tại thời điểm lô khác báo hết hạn mức. Chưa đo timeout của CLI thực hoặc khôi phục sau mất điện. | Giảm concurrency khi kiểm tra chi phí. Sao lưu thư viện trước khi nâng cấp. |
| Low | Q07 | Giao diện tiếng Việt mới có 160 khóa riêng, dùng tiếng Anh cho nhiều nhãn còn thiếu. | Có thể chuyển sang giao diện English. |
| Low | Q08 | Một số test với cấu hình giả lập thiếu library_dir ghi cảnh báo khi thử gợi ý danh mục. Có ResourceWarning socket trong log test. | Các test kết thúc thành công. Cần tách riêng kiểm tra vòng đời tài nguyên khi chạy lâu. |

Chưa xác nhận Critical. Chưa chạy installer macOS, Linux, thử tải nhiều giờ hoặc so sánh đối đầu với NamboRead trong đợt này.

## Đã sửa và có kiểm thử

| Mức | ID | Thay đổi |
| --- | --- | --- |
| High | SEC-01 đến SEC-03 | Giới hạn dữ liệu model được phép ghi và dừng hàng đợi khi provider báo lỗi chặn. |
| High | Q09 | Chặn lưu cặp Anh–Việt có sai lệch công thức, số, mã và trích dẫn số trong phạm vi kiểm tra. Giữ bản đã lưu khi dịch lại thất bại. |
| High | Q10 | Bổ sung bằng chứng ở cuối trang khi hỏi rõ số trang. Xem [benchmark](BENCHMARK.md). |
| Medium | SEC-04 | Từ chối chuỗi sự kiện CLI chưa hoàn tất. Giảm lưu nội dung thô khi JSON dịch lô Codex bị lỗi. |
| Medium | Q11 | Giữ lựa chọn thuật ngữ thủ công, cập nhật vị trí câu UTF-16 và tránh trả lại bản dịch nhanh cũ sau khi chỉnh từ liên quan. |
| Medium | Q12 | Đổi selector theo KaTeX hiện tại để highlight liền mạch, xử lý ngắt kết nối POST và dòng trống thừa khi trích xuất trên Windows. |
| Low | Q13 | Cập nhật tên thương hiệu, thao tác giao diện và cách đóng server trong test. Cô lập kiểm tra mạng trong test dịch giả lập. |
