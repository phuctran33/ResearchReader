# Kiểm thử ResearchReader trên Windows

Môi trường dùng Windows x64, CPython 3.11, Node 24, Electron 45 và Codex CLI 0.177.4. Unit tests dùng dữ liệu fixture và provider AI giả lập. Kiểm tra model thật dùng một câu mẫu và trang đầu DPO công khai.

| Lĩnh vực | Paper công khai | Đã kiểm tra |
| --- | --- | --- |
| Machine Learning | [Direct Preference Optimization](https://arxiv.org/abs/2305.18290) | Import, ảnh và text của PDF, dịch trang 1 bằng Codex, lưu tệp dịch tiếng Việt. |
| Statistics | [A Kernel Method for the Two-Sample Problem](https://arxiv.org/abs/0805.2368) | Import, trích xuất và mở PDF 43 trang trong reader. |
| Database | [The Case for Learned Index Structures](https://arxiv.org/abs/1712.01208) | Import, trích xuất và mở PDF 30 trang trong reader. |
| Computer Vision | [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) | Import, trích xuất và mở PDF 12 trang trong reader. |

Smoke test Electron dùng thư viện cô lập và kiểm tra chế độ tập trung, glossary, lưu và mở lại ghi chú, xuất Markdown, cũng như kiểm tra Origin khác bị từ chối. Các bài test Python riêng kiểm tra thứ tự hai cột, ánh xạ tọa độ, dữ liệu công thức và citation, cache bản dịch, timeout, hủy và giới hạn tiến trình Codex.

Audit Python sau khi cập nhật pip/setuptools không báo lỗ hổng đã biết trong các package lấy từ PyPI. `npm audit` trong lockfile còn advisory mức vừa ở các dependency đóng gói. User data và bản phát hành chưa được kiểm tra trên các hệ điều hành khác.
