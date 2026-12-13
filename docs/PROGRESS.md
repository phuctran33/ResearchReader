# Tiến độ ResearchReader

## Phase 1 · Mốc upstream

- Clone EasyRead `16dc142`, xác minh giấy phép MIT, đọc README, AGENTS.md và truy vết các module chính.
- Cài dependency trên Windows với Python 3.11 và Node 24. Test JavaScript upstream đạt 328/328. Smoke test từ source đạt import PDF, trích xuất chữ/tọa độ, trang thư viện HTTP, ảnh gốc và xuất công thức EPUB.
- `codex --version` trả về `0.177.4`. `codex login status` xác nhận đăng nhập bằng ChatGPT. Chưa gửi paper tới Codex.
- Audit npm baseline báo 23 mục. Sẽ cập nhật dependency và đo lại ở phase 5.
- Bộ test Python upstream chạy ngoài sandbox đạt 764 bài, 1 bài được bỏ qua theo điều kiện test.

## Phase 2 · Tiếng Việt và dịch học thuật

- Thêm `vi` cho bản dịch, dùng mặc định cho cấu hình mới. Thêm giao diện tiếng Việt ở các luồng chính và dùng tiếng Anh cho các chuỗi chưa dịch. Giữ ngôn ngữ đã lưu của tài liệu cũ.
- Bổ sung hướng dẫn giữ số liệu, trích dẫn, công thức và cấu trúc mã. Dịch văn bản đã chọn dùng ngôn ngữ của tài liệu và tách phần hỗ trợ từ vựng.
- Test tập trung đạt 52 bài Python và 13 bài JavaScript, gồm ghi và đọc lại bản dịch tiếng Việt với công thức và trích dẫn qua provider giả lập.

## Phase 3 · Codex CLI và bảo mật

- Dùng Codex mặc định, kiểm tra đăng nhập bằng lệnh CLI, tắt shell/MCP/hooks và bỏ retry nới quyền. Model, usage, timeout và hủy dùng adapter chung của dịch và chat.
- Kiểm tra thật với CLI 0.177.4 và tài khoản ChatGPT cho câu mẫu, nhận “Hàm mất mát là hàm lồi.” Test Python tập trung đạt 41 bài, gồm subprocess giả lập, dữ liệu không đáng tin, timeout và cancellation.
- Thêm kiểm soát origin/host, quyền renderer và gỡ đường cập nhật Electron từ upstream. Xem [SECURITY.md](SECURITY.md).

## Phase 4 · Đọc, glossary và AI Assistant

- Thêm chế độ tập trung và nhận diện ResearchReader với hai bảng màu. Giữ layout đối chiếu của reader.
- Glossary cho thêm và chỉnh thuật ngữ theo tài liệu. Cập nhật bản dịch khi đối chiếu được thuật ngữ nguồn, giữ công thức, code và lựa chọn dịch thủ công trước đó.
- Chat có thể dùng văn bản trích xuất cả khi chưa dịch PDF, lưu câu trả lời vào ghi chú và hủy yêu cầu đang chờ khi kết nối đóng.
- Test Phase 4 đạt 41 bài Python tập trung và 328 bài JavaScript.

## Phase 5 · Kiểm thử Windows và dependency

- Mở và đọc bốn PDF công khai trên Electron Windows, xác minh tệp chữ của từng paper, chế độ tập trung, glossary, ghi chú qua lần tải lại và xuất Markdown.
- Dịch hoàn chỉnh trang 1 của DPO bằng Codex đã đăng nhập. Tệp `paper.json` ghi `target=vi` và đánh dấu trang 1 đã dịch.
- Đã nâng pip/setuptools, khóa Python cho CPython 3.11 Windows x64, nâng KaTeX của reader và vá các dependency npm có advisory mức cao và nghiêm trọng. Ghi chi tiết và giới hạn trong [VERIFICATION.md](VERIFICATION.md).

## Phase 6 · Bộ cài Windows

- Đóng gói PyInstaller và NSIS thành `ResearchReader-Setup-1.0.0.exe` cho Windows x64. Tách tên ứng dụng, thư mục cấu hình và deep link khỏi EasyRead. Giữ thông báo MIT trong source và gói desktop.
- Bản backend đóng gói qua smoke test import PDF, đọc tọa độ, tạo ảnh gốc và xuất công thức trong EPUB. Bản desktop đóng gói đã mở bốn PDF và kiểm tra zoom, chuyển trang, đối chiếu song ngữ, glossary và ghi chú.
- Kiểm tra AI Assistant trực tiếp trên đoạn tóm tắt DPO. Câu trả lời tiếng Việt dẫn trang 1 PDF. Thêm hướng dẫn cài đặt, chạy, bảo mật và build bằng tiếng Việt và tiếng Anh.
