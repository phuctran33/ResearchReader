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
