# Kế hoạch ResearchReader V1.0

| Phase | Dùng lại | Công việc của ResearchReader |
| --- | --- | --- |
| 1 | EasyRead MIT, pipeline PDF, thư viện, bộ kiểm thử | Clone và lưu mốc upstream, đọc kiến trúc, chạy dịch vụ và baseline trên Windows. |
| 2 | Job nền, dịch song song, dịch lại đoạn, đối chiếu và lưu kết quả | Thêm ngôn ngữ đích và UI tiếng Việt. Điều chỉnh hướng dẫn dịch học thuật và giữ tương thích kho dữ liệu. |
| 3 | Lớp provider, phát hiện CLI, timeout, cancellation và usage | Mặc định Codex, kiểm tra đăng nhập qua CLI, cô lập tiến trình, khóa công cụ và loại bỏ đường fallback nới quyền. Bảo vệ HTTP và Electron. |
| 4 | Chat theo đoạn/paper, FTS5, ghi chú, glossary, giao diện PDF | Hướng dẫn chat bám nguồn và ghi rõ kiến thức bổ sung. Củng cố chỉnh thuật ngữ, nhận diện và chế độ đọc. |
| 5 | Unit tests Python/Node và kịch bản browser | Bổ sung test mock AI, dữ liệu không đáng tin, lưu/đọc lại, kiểm tra tài liệu công khai và dependency. |
| 6 | PyInstaller và NSIS | Tạo installer Windows, chạy smoke test artifact và viết hướng dẫn vi/en về cài đặt, sử dụng, bảo mật và build. |

Sau từng phase ghi kết quả đã chạy và các hạng mục còn mở trong [PROGRESS.md](PROGRESS.md), rồi tạo commit tương ứng. Kiểm thử tự động dùng AI giả lập. Chỉ coi kiểm thử Codex trực tiếp là đạt khi CLI đã chạy thành công với tài khoản trên máy.
