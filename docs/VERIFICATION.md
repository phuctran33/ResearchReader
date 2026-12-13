# Kiểm thử ResearchReader trên Windows

Môi trường dùng Windows x64, CPython 3.11, Node 24, Electron 45 và Codex CLI 0.177.4. Unit tests dùng dữ liệu fixture và provider AI giả lập. Kiểm tra model thật gồm một câu mẫu, bản dịch trang đầu DPO và câu hỏi từ phần tóm tắt. AI trả lời tiếng Việt và dẫn trang PDF cho câu hỏi DPO.

| Lĩnh vực | Paper công khai | Đã kiểm tra |
| --- | --- | --- |
| Machine Learning | [Direct Preference Optimization](https://arxiv.org/abs/2305.18290) | Import, ảnh và text của PDF, dịch trang 1 bằng Codex, lưu tệp dịch tiếng Việt. |
| Statistics | [A Kernel Method for the Two-Sample Problem](https://arxiv.org/abs/0805.2368) | Import, trích xuất và mở PDF 43 trang trong reader. |
| Database | [The Case for Learned Index Structures](https://arxiv.org/abs/1712.01208) | Import, trích xuất và mở PDF 30 trang trong reader. |
| Computer Vision | [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) | Import, trích xuất và mở PDF 12 trang trong reader. |

Smoke test Electron dùng thư viện cô lập và kiểm tra chế độ tập trung, glossary, lưu và mở lại ghi chú, xuất Markdown, cũng như kiểm tra Origin khác bị từ chối. Các bài test Python riêng kiểm tra thứ tự hai cột, ánh xạ tọa độ, dữ liệu công thức và citation, cache bản dịch, timeout, hủy và giới hạn tiến trình Codex.

Bộ test Python chạy 756 bài, qua 755 bài và bỏ qua 1 bài theo điều kiện của test. Bộ test web và desktop qua 328 bài JavaScript.

## Bộ cài Windows

`dist/electron/ResearchReader-Setup-1.0.0.exe` được tạo bằng `npm.cmd run dist:win`. SHA-256 là `C17158D7B0F4BE1CC8F429CD78B89DF01CA03F6F43048C33960448BF33C78B84`. Bộ cài chưa ký số. Kiểm tra thực thi dùng ứng dụng và backend trích sẵn trong `win-unpacked`. Bản đó đã mở bốn paper, điều hướng PDF, thu phóng, hiện bản dịch song ngữ và lưu câu trả lời AI đã có thành ghi chú.

Audit Python sau khi cập nhật pip/setuptools không báo lỗ hổng đã biết trong các package lấy từ PyPI. `npm audit --omit=dev` báo 0. Audit toàn bộ lockfile còn 11 advisory mức vừa ở nhóm công cụ build. Việc xác minh bản phát hành chỉ thực hiện trên Windows x64.
