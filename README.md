# ResearchReader

Ứng dụng Windows để đọc paper khoa học, đối chiếu PDF với bản dịch tiếng Việt, hỏi AI và lưu ghi chú theo đoạn. ResearchReader dùng lại pipeline PDF, thư viện và trình đọc của [EasyRead](https://github.com/Edwardxlai/easyread).

[English documentation](README.en.md)

V1.1 ưu tiên ngữ cảnh của trang được hỏi. Ví dụ, nhập “Trang PDF 2 báo cáo kết quả nào?”. Khi dịch sang tiếng Việt, ứng dụng kiểm tra một số sai lệch công thức, mã, số và trích dẫn trước khi lưu. Nếu báo lỗi, hãy đối chiếu bản gốc rồi thử lại phạm vi nhỏ. Xem [báo cáo QA](docs/QA_REPORT.md), [benchmark](docs/BENCHMARK.md) và [giới hạn hiện tại](docs/KNOWN_ISSUES.md).

## Cài đặt trên Windows x64

1. [Tải bộ cài ResearchReader mới nhất (.exe)](https://github.com/phuctran33/ResearchReader/releases/latest/download/ResearchReader-Setup.exe).
2. Mở tệp vừa tải, làm theo hướng dẫn trong bộ cài rồi mở **ResearchReader** từ menu Start.

Nếu đã cài ResearchReader, đóng app rồi chạy cùng tệp trên để cập nhật. Chọn thư mục cài hiện tại nếu bộ cài hỏi. Bộ cài chưa ký số.

### Bật dịch và hỏi AI

Bạn có thể nhập và đọc PDF ngay sau khi cài. Để dùng AI, cài [Codex CLI chính thức](https://learn.chatgpt.com/docs/developer-commands?surface=cli), đăng nhập bằng ChatGPT rồi kiểm tra trạng thái trong **Cài đặt → Mô hình**.

```powershell
codex --version
codex login
codex login status
```

ResearchReader kiểm tra các tùy chọn bảo mật trên bản CLI tại máy. Bản đã kiểm thử là `0.177.4`. Khi dùng Codex, ứng dụng gửi nội dung và ảnh trang cần cho yêu cầu tới OpenAI. PDF, ghi chú và bản dịch lưu trong thư viện cục bộ. [Bảo mật và dữ liệu](docs/SECURITY.md)

## Đọc paper đầu tiên

1. Kéo PDF vào thư viện hoặc chọn **Nhập bài báo**. Mặc định ứng dụng chuẩn bị bản PDF cục bộ.
2. Mở bài báo rồi chọn **Dịch sang Tiếng Việt**. Có thể chọn phạm vi trang. Dùng nút **Tạm dừng dịch** trong thư viện và **Tiếp tục dịch các trang còn lại** trong reader. Các trang đã hoàn tất được lưu lại và dùng khi tiếp tục.
3. Chọn **Song ngữ** để đối chiếu văn bản. Mở **Thanh bên → Trang PDF gốc** để xem trang, hình, bảng và công thức theo vị trí đọc. **Tập trung** thu gọn các khung phụ.
4. Chọn văn bản để dịch, tô sáng, viết ghi chú hoặc hỏi AI. Khi hỏi cả bài, ResearchReader gửi các đoạn nguồn trong giới hạn ngữ cảnh. Đối chiếu số trang và các nhận định với PDF trước khi trích dẫn.
5. Trong mục **Thuật ngữ**, thêm cách dịch hoặc sửa mục đã có. Khi tiếng Anh trong khối xác định được nghĩa tương ứng, ResearchReader cập nhật bản dịch trong khối đó. Dùng **Lưu vào ghi chú bài báo** ở câu trả lời AI và **Xuất ghi chú** trong reader để lấy Markdown.

Đổi giao diện English hoặc Tiếng Việt bằng nút ngôn ngữ trên thư viện. Bảng tiếng Việt bao phủ các luồng chính. Các chuỗi chưa dịch dùng tiếng Anh.

Trong **Cài đặt → Đọc**, chọn chế độ Sáng/Tối, nền ứng dụng, màu nhấn, nền vùng đọc và mật độ danh sách thư viện. Chọn **Xám than** ở mục **Nền ứng dụng** để dùng nền xám trung tính cho thư viện và các thanh công cụ. Tùy chọn **Nền vùng đọc** có thể ghi đè màu nền cho nội dung bài báo. Xem trước rồi bấm **Lưu** để giữ lựa chọn. Từ trình đọc, vào **Aa → Cài đặt khác…** để mở cùng phần này.

## Chạy và build từ mã nguồn

Dùng CPython 3.11 x64 và Node.js 24. Từ PowerShell ở thư mục dự án, chạy các lệnh sau.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-windows.lock
.\.venv\Scripts\python.exe -m pip install --no-deps --no-build-isolation -e .
npm.cmd ci
npm.cmd run dev
```

Chạy giao diện qua trình duyệt cục bộ bằng `.\.venv\Scripts\python.exe -m easyread serve --open`. Chạy test và tạo installer bằng các lệnh sau.

```powershell
.\.venv\Scripts\python.exe -m unittest discover tests
node --test tests/web/test_*.cjs tests/desktop/test_*.cjs
npm.cmd run dist:win
.\.venv\Scripts\python.exe scripts/smoke_backend.py
```

Bộ cài được ghi vào `dist/electron`. Bản build cục bộ có thể không có chữ ký nhà phát hành. Bản cài ưu tiên thư mục `data` cạnh executable nếu ghi được, và dùng `~/ResearchReader` khi thư mục cài đặt chỉ đọc. Có thể đặt `RESEARCHREADER_HOME` để chọn thư mục dữ liệu khác.

Xem [kiến trúc](docs/ARCHITECTURE.md), [kế hoạch](docs/IMPLEMENTATION_PLAN.md), [tiến độ](docs/PROGRESS.md) và [kết quả kiểm thử](docs/VERIFICATION.md).

Giấy phép MIT. ResearchReader giữ thông báo bản quyền EasyRead của LiangXiLin trong [LICENSE](LICENSE).
