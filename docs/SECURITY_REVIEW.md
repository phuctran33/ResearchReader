# Đánh giá bảo mật ResearchReader 1.1

Ngày 13/12/2026, Windows x64. Phạm vi gồm luồng PDF → prompt → Codex → dữ liệu cục bộ, giao diện Electron, HTTP loopback và dependency được khóa. Đã rà mã, đối chiếu cấu hình build và kiểm thử phòng vệ bằng dữ liệu tổng hợp. Chưa kiểm toán độc lập, chưa kiểm thử mọi provider tùy chọn hoặc hành vi của mọi phiên bản CLI.

## Ranh giới tin cậy và phát hiện

| Mức | Phát hiện | Xử lý và bằng chứng |
| --- | --- | --- |
| High · SEC-01 | Bộ trộn dữ liệu nhận trường tiến độ và một số metadata của model. Nội dung không đáng tin có thể làm trang chưa dịch được ghi là hoàn tất. | Bộ chuẩn hóa chỉ nhận nhóm trường nội dung, giới hạn metadata trang đầu, kiểm tra phạm vi trang và bỏ chỉ dẫn chèn khối. Test `test_model_cannot_change_job_or_source` mở lại workspace để kiểm tra dữ liệu. |
| High · SEC-02 | Đường dẫn ảnh và vị trí đoạn do model trả về có thể được dùng như dữ liệu nội bộ. | Bỏ đường dẫn, ảnh dịch và abox từ model. Dùng ảnh do ứng dụng cắt hoặc ảnh đã lưu cùng trang, ID và số hình. Định vị đoạn và danh sách theo chữ PDF. Đã test ảnh giả và trường hợp trình sửa ảnh thất bại. Chưa có bằng chứng đọc tệp trái phép ở V1.0. |
| High · SEC-03 | Dò flag bằng chuỗi con có thể nhận nhầm khả năng bảo vệ. Với một số lỗi cấu hình, đăng nhập hoặc hạn mức, vòng lặp bên ngoài adapter vẫn có thể thử lại. | So khớp tên flag đầy đủ. Truyền lỗi chặn đến scheduler để dừng các lô chưa chạy, không dựa vào ngôn ngữ thông báo. Các lô đã khởi động song song có thể còn hoạt động. Test với CLI giả thiếu đúng tên flag và job 3 trang đơn luồng. |
| Medium · SEC-04 | Có thể nhận thông điệp khi thiếu sự kiện hoàn tất, hoặc giữ nội dung phản hồi sai định dạng trong tệp chẩn đoán lô. | Cần mã thoát 0, nội dung hợp lệ, sự kiện hoàn tất sau thông điệp và không có lỗi. Luồng dịch lô Codex không ghi bản thô khi không parse được JSON. Test chuỗi sự kiện lỗi, thiếu và tệp chẩn đoán. |
| Medium · SEC-05 | Nội dung tài liệu có thể ảnh hưởng hành vi model. | Coi PDF là dữ liệu, truyền qua stdin, tắt công cụ và giới hạn trường được ghi. Mock xác minh tham số, cách đóng khung prompt và trạng thái sau khi lưu. Chưa đo tỷ lệ chống prompt injection ở model thật. |

Không ghi nhận Critical trong phạm vi trên. Các mức là đánh giá tác động nội bộ. Không xem đây là chứng nhận an toàn.

## Kiểm tra triển khai

- [Adapter Codex](../easyread/engines/codex_cli.py) tạo thư mục tạm cho từng lần gọi, truyền danh sách đối số trực tiếp, không mở shell, kiểm tra ID model, lọc môi trường và dùng stdin cho nội dung. Thiết lập read-only, ephemeral, bỏ cấu hình và quy tắc người dùng, tắt web, MCP, shell, hooks, apps, plugins và các tính năng tùy phiên bản. Lỗi xác minh khả năng khiến yêu cầu dừng. Bộ test dùng mock và tiến trình Python ngủ để kiểm tra timeout, cancellation, thu hồi tiến trình và dọn tệp.
- CLI tự quản lý đăng nhập. Không đọc auth.json hoặc lấy token. Ứng dụng giữ các biến môi trường cần cho thư mục người dùng và phiên CLI. Thư mục tạm và sandbox chỉ đọc không tự đảm bảo cách ly toàn bộ hệ thống tệp. Phải tin cậy tệp thực thi cài trên máy, PATH và tài khoản hệ điều hành. Đợt này không gửi paper cho model.
- [Backend](../easyread/server/launch.py) chỉ lắng nghe 127.0.0.1. [HTTP](../easyread/server/server.py) kiểm Host, Origin và X-Token khi ghi. Smoke desktop kiểm tra Origin lạ nhận 403. Một chương trình cùng máy có thể đọc API loopback và lấy token. Token chống ghi chéo từ trang web, không xác thực danh tính người dùng hệ điều hành.
- [Electron](../electron/main.cjs) bật contextIsolation và sandbox, tắt nodeIntegration trong renderer chính, kiểm tra frame IPC và điều hướng. Liên kết ngoài giới hạn HTTP/HTTPS. Kiểm tra update trong smoke không báo bản mới. Không phát hành tự động.
- PDF, hội thoại, cache, job log và tệp xuất có thể chứa nội dung nghiên cứu. Dữ liệu được lưu cục bộ và không có lớp mã hóa riêng. Không chia sẻ thư mục thư viện hoặc log chưa rà soát. Khi người dùng gọi Codex, phần tài liệu cần xử lý được gửi tới OpenAI. Các engine khác có chính sách công cụ riêng.

## Dependency

| Lệnh | Kết quả |
| --- | --- |
| `npm.cmd audit --omit=dev` | 0 |
| `npm.cmd audit --json` | 11 mục Moderate, 0 High, 0 Critical |
| `.venv/Scripts/python.exe -m pip_audit --disable-pip --no-deps -r requirements-windows.lock` | Không báo lỗ hổng đã biết trên các phiên bản được liệt kê |

Các mục npm nằm trong cây công cụ đóng gói Electron. Báo cáo tính cả package phụ thuộc gián tiếp, với ba advisory gốc cho [glob](https://github.com/advisories/GHSA-c6wh-w8c3-cv3g), [minimatch](https://github.com/advisories/GHSA-g3hv-75wg-m249) và [minimatch.escape](https://github.com/advisories/GHSA-c859-jr93-m5j4). Đề xuất tự động gồm hạ electron-builder về 25.1.0. Giữ lockfile hiện tại, tránh thay major khi chưa kiểm tra tương thích NSIS và các nền tảng khác. Chỉ build từ nguồn tin cậy và theo dõi công cụ đóng gói. Audit package không bao phủ mọi thư viện nhúng trong trình duyệt, PDFium hoặc tệp vendor.

## Giới hạn phát hành

Installer chưa ký số. Giữ nguyên cơ chế bảo vệ hệ điều hành. Kiểm tra SHA-256 trong [QA_REPORT](QA_REPORT.md). Chưa kiểm tra cài đè và gỡ cài đặt trên máy trắng. Xem [các vấn đề còn lại](KNOWN_ISSUES.md).
