# Tiến độ ResearchReader

## Phase 1 · Mốc upstream

- Clone EasyRead `16dc142`, xác minh giấy phép MIT, đọc README, AGENTS.md và truy vết các module chính.
- Cài dependency trên Windows với Python 3.11 và Node 24. Test JavaScript upstream đạt 328/328. Smoke test từ source đạt import PDF, trích xuất chữ/tọa độ, trang thư viện HTTP, ảnh gốc và xuất công thức EPUB.
- `codex --version` trả về `0.177.4`. `codex login status` xác nhận đăng nhập bằng ChatGPT. Chưa gửi paper tới Codex.
- Audit npm baseline báo 23 mục. Sẽ cập nhật dependency và đo lại ở phase 5.
