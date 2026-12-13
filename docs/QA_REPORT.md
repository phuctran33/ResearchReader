# ResearchReader 1.1 · Báo cáo QA

**Ngày 13/12/2026 · Windows x64 · Bản ứng viên để dùng thử.** Các kiểm thử tự động và kiểm tra desktop cục bộ đã qua. Cần đối chiếu thêm bản dịch và câu trả lời với người đọc chuyên môn trước khi kết luận về chất lượng học thuật. Không gọi Codex thật trong đợt V1.1.

## Phạm vi và đối chiếu yêu cầu ban đầu

Đã kiểm kê 762 tệp được Git theo dõi ở V1.0, rà các thay đổi từ EasyRead, đối chiếu yêu cầu với đường gọi trong app, bulk, PDF, translate, engines, chat, library, server, export, web, weblog, Zotero và Electron. Rà cấu hình build, lockfile và CI. Phân tích thủ công tập trung vào luồng Windows và Codex. Các thành phần kế thừa ngoài phạm vi này chủ yếu được kiểm tra bằng suite sẵn có. Chưa đọc từng dòng vendor hoặc kiểm thử trực tiếp mọi tích hợp bên thứ ba.

| Yêu cầu | Trạng thái và bằng chứng | Giới hạn |
| --- | --- | --- |
| 4.1 Thư viện | Đạt trên mẫu. Backend đóng gói import PDF, Chrome kiểm tra tìm tên, phân loại, trạng thái đọc, ghi chú, chỉnh sửa và đồng bộ sau mất kết nối. | Chưa thử thư viện lớn và khôi phục sau mất điện. |
| 4.2 PDF và đồng bộ | Đạt trên mẫu. Kiểm tra 163 trang, 25 vùng neo và thứ tự ba cụm đầu trên từng paper. Test PDF nhiều vùng, hai cột, xoay trang, selectable text, bảng và listing. Electron kiểm tra zoom, chuyển trang và hình. | Chưa có chuẩn đối chiếu từng ký tự, từng ô hoặc tọa độ pixel cho toàn bộ paper. |
| 4.3 Dịch song ngữ | Đạt luồng lưu và khôi phục với mock. Kiểm thử lô bị thiếu trang, retry, dừng, tiếp tục, cache theo ngữ cảnh và model, dịch lại. Desktop mở được bản DPO V1.0. Khi chạy lại hàm kiểm tra trên 5 khối đã lưu của trang 1, không có khối nào bị từ chối. | Cache vùng chọn chỉ tồn tại trong tiến trình. Hai yêu cầu lạnh đồng thời vẫn có thể tạo hai lượt gọi. |
| 4.4 Độ trung thành | Đạt kiểm tra cấu trúc có cặp nguồn và đích. Phát hiện sai lệch mã giả, công thức có dấu phân cách, phần trăm, số, citation số, đích liên kết nội bộ. Kiểm thử sửa thất bại giữ dữ liệu cũ. | Chưa chấm ngữ nghĩa, tiếng Việt tự nhiên, sắc thái xác suất, bỏ ý hoặc khả năng giữ bảng trên model thật. |
| 4.5 Glossary | Đã sửa và kiểm tra ưu tiên thuật ngữ thủ công qua lần kiểm tra nhất quán, cập nhật mốc câu, bảo vệ code, công thức và ngữ cảnh. | Đổi từ chỉ khi khớp đủ rõ. Không bảo đảm mọi biến thể, viết hoa hay đa nghĩa. |
| 4.6 Trợ lý | Đã kiểm tra lựa chọn, phạm vi toàn bài, bằng chứng cuối trang, dữ liệu bảng, trích đoạn và lưu câu trả lời cũ. Chat trong browser dùng phản hồi giả. | Chưa xác minh giải thuật, lý giải công thức, lập luận thống kê hay độ chính xác trích dẫn của model thật. |
| 4.7 Ghi chú | Đạt với mẫu. Tô sáng, gạch chân, sửa, lưu, mở lại, liên kết hai chiều và Markdown. Kiểm tra vùng tô công thức sau khi đổi cỡ chữ. | Vị trí ghi chú có thể cần đối chiếu khi cấu trúc paper thay đổi. |
| 5–6 Codex, riêng tư | Đã kiểm thử adapter bằng mock, timeout với tiến trình Python, dừng khi thiếu capability, lọc trường ghi và kiểm tra Origin. | Chưa chạy lại một lượt đăng nhập, dịch hoặc hỏi đáp bằng CLI thật. Xem [Security review](SECURITY_REVIEW.md). |
| 7–8 UI, kiến trúc | Giữ stack và MIT. Kiểm tra focus, bố cục hẹp, bảng bên và ngôn ngữ vi trên desktop. | Việt hóa một phần, chưa đo khả năng đọc dài hạn hay kiểm tra thủ công mọi theme. |
| 9–10 Test, đóng gói | Đã build NSIS x64 và smoke backend cùng ứng dụng giải nén. | Chưa chạy cài đè, gỡ cài đặt, thử Mac/Linux hoặc ký số. |

## Nhật ký kiểm thử

| Bộ kiểm thử | V1.0 chạy lại | V1.1 sau sửa |
| --- | --- | --- |
| Python unittest | 754 qua, 1 lỗi kiểm tra mạng Claude khi dùng mock, 1 bỏ qua | 771 qua, 1 bỏ qua do yêu cầu font macOS, 77,986 giây |
| Node web và desktop | 328/328 | 328/328 |
| Smoke Chromium | Timeout chờ chuỗi EasyRead | Qua luồng thư viện, trích đoạn, lưu, tải lại và quay về nguồn |
| Chrome PDF E2E | Dừng ở ô phân loại cũ | Qua cả 11 mục gồm offline, khôi phục và màn hình 390 px |
| Web, web math và offline | Hai lỗi khóa log khi dọn dẹp và một lỗi tiêu đề | Cả ba qua. Offline kiểm tra mất ảnh, CSS và cả hai, không có HTTP response thành công khi offline |
| Browser mở rộng | Không có runner chung | 7/7 kịch bản chat, liên kết, sidebar và ghi chú trên fixture giả lập |
| Electron | Kiểm tra ảnh qua | Ảnh và công thức qua. Sai lệch mép highlight 0,344 px và underline 0,25 px trong mẫu |

So với tag gốc có thêm 16 test Python. Khi chạy regression lần đầu, kiểm tra metadata cũ, mock dịch lại thiếu block và trường hợp ảnh dịch lỗi bị ảnh hưởng. Đã cập nhật hợp đồng metadata, thêm block nguồn vào mock và sửa cách dùng lại ảnh từ thư viện. Giữ kiểm tra fallback khi dịch ảnh lỗi. Mọi số liệu trên là kết quả chạy cục bộ. Chưa xác nhận CI từ xa cho nhánh này.

## Tái hiện

Sau khi cài dependency theo README, dùng Chrome hoặc Edge và Playwright thử nghiệm riêng. Cài Playwright JS 1.61.1 vào `outputs/browser` và Python 1.61.0 vào `outputs/qa-tools`. Điều chỉnh CHROME_PATH nếu dùng đường dẫn khác. Dùng thư mục tạm riêng cho dữ liệu kiểm thử.

```powershell
$env:PYTHONUTF8 = '1'
$env:EASYREAD_HOME = "$pwd/outputs/qa-home"
$env:EASYREAD_LIBRARY = "$pwd/outputs/qa-lib"
$env:PLAYWRIGHT = "$pwd/outputs/browser/node_modules/playwright"
$env:PYTHONPATH = "$pwd/outputs/qa-tools"
$env:CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
$env:ELECTRON_RUN_AS_NODE = $null
.venv/Scripts/python.exe -m unittest discover tests -v
node --test tests/web/test_*.cjs tests/desktop/test_*.cjs
node tests/browser/fixture-smoke.cjs
node tests/browser/extended.cjs
node tests/e2e.cjs
.venv/Scripts/python.exe -m tests.e2e_web
.venv/Scripts/python.exe -m tests.e2e_web_math
.venv/Scripts/python.exe -m tests.e2e_web_offline
node_modules/.bin/electron.cmd tests/e2e-figure-views.cjs
node_modules/.bin/electron.cmd tests/browser/math-marks.cjs
```

Các lệnh benchmark, hash PDF và kết quả từng lượt nằm trong [BENCHMARK.md](BENCHMARK.md). Tất cả trường hợp còn mở được phân loại trong [KNOWN_ISSUES.md](KNOWN_ISSUES.md).

## Build và rollback

- `npm.cmd run dist:win` tạo `dist/electron/ResearchReader-Setup-1.1.0.exe`. SHA-256 `34E0C78BA5202BAB9C5A690539928AB59FF132B8C5C2AF260FB73741AE36DB4E`. Chưa ký.
- `scripts/smoke_backend.py` qua render PDF, chữ, hộp ký tự, giao diện web, ảnh ở 1000/1200/1400/1600 px và xuất phương trình EPUB. Chạy bản win-unpacked trên bản sao thư viện V1.0 với 4 PDF, kiểm tra focus, glossary, nguồn, bản dịch, trả lời DPO đã lưu, ghi chú và Markdown.
- V1.0 giữ nguyên ở `c34c7e0e959e9d84cfe57f5c4862d3e9915456dc`, tag cục bộ `researchreader-v1.0.0`. Bộ cài 1.0.0 vẫn có SHA-256 `C17158D7B0F4BE1CC8F429CD78B89DF01CA03F6F43048C33960448BF33C78B84`.
- Đóng app và sao lưu thư mục dữ liệu cùng thư viện trước khi nâng cấp. Muốn so sánh source, dùng `git worktree add --detach ../ResearchReader-v10 c34c7e0`. Khi rollback, chạy build V1.0 với bản sao dữ liệu trước nâng cấp qua RESEARCHREADER_HOME. Tránh để hai phiên bản ghi cùng thư viện. Git không hoàn tác nội dung đã dịch, lịch sử hội thoại hay ghi chú.
