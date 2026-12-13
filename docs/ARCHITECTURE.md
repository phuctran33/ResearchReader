# Kiến trúc EasyRead tại điểm fork

ResearchReader bắt đầu từ EasyRead 1.5.3 (`16dc142`). Mã nguồn gốc mang giấy phép MIT và bản quyền LiangXiLin. Xem [LICENSE](../LICENSE) và [EasyRead trên GitHub](https://github.com/Edwardxlai/easyread).

| Phần | Luồng xử lý hiện có |
| --- | --- |
| Desktop và UI | Electron khởi động tiến trình Python rồi mở HTTP loopback. Giao diện chính dùng HTML, CSS và JavaScript. Electron cung cấp menu, tab và hộp thoại tệp. Trình soạn ghi chú dùng React, Tiptap và esbuild. |
| Backend | Python 3.10+ dùng `ThreadingHTTPServer`. `server/` điều phối import, job nền, WebSocket báo tiến độ và các API. |
| PDF | `pdf/prepare_worker.py` gọi `pdf/pdfwork.py`. PDFium tạo ảnh trang và trích xuất chữ theo ký tự. pdfplumber, pypdf và Pillow hỗ trợ phân tích trang, liên kết, hình và ảnh. Bản PDF gốc được lưu cùng dữ liệu đọc. |
| Bố cục và tọa độ PDF | `pdf/text_regions.py` gom dòng và nhận dạng vùng, gồm các trang nhiều cột. `pdf/pdfwork.py` chuẩn hóa hộp ký tự theo kích thước và góc xoay của trang rồi ghép đoạn dịch với các vùng nguồn. `layout.json` và `extract/page-*.chars.json` phục vụ đối chiếu và chọn văn bản. |
| Dịch | `translate/translate.py` chạy theo lô trang và ghi kết quả từng phần. `segments.py`, `page_check.py` và `repair_guard.py` quản lý song song, kiểm tra, thử lại và phục hồi. Job tiếp tục dựa trên dữ liệu đã ghi. |
| Prompt | `translate/prompts.py`, `prompts_en.py`, `prompt_style.py` và `instructions.py` tạo prompt theo ngôn ngữ và loại tác vụ. Dịch chọn đoạn, sửa đoạn, giải thích và chat có luồng riêng. |
| Codex CLI | `engines/engines.py` dùng `codex exec` với stdin, JSONL và tệp kết quả. Upstream đã có timeout, hủy job, đếm token và chọn model. Chat và ảnh cũng có đường gọi trực tiếp riêng. |
| Glossary | `library/glossary.py` lọc và hợp nhất mục EN–đích trong `paper.json`. `translate/terms.py` chuẩn hóa theo ngữ cảnh. Sidebar cho xem và thay cách dịch hiện có. |
| Thư viện | `library/` giữ index và thư mục từng tài liệu. Workspace chứa PDF, ảnh và text theo trang, bản dịch, tiến độ, annotation và hội thoại. Cơ chế khóa cùng ghi JSON nguyên tử bảo vệ dữ liệu. Các trường `zh` và `caption_zh` là tên lịch sử của nội dung dịch. |
| Annotation | Reader lưu ghi chú và highlight theo ID đoạn hoặc tọa độ trên PDF, qua các API của paper. Ghi chú paper có liên kết quay về nguồn và xuất Markdown. |
| Truy hồi | `library/passage_search.py` lập chỉ mục văn bản SQLite FTS5. `chat/library_search.py` lọc phạm vi, chọn đoạn và xây ngữ cảnh trích dẫn. Chat trong paper có thể lấy văn bản theo trang. Upstream dùng truy hồi văn bản, không yêu cầu dịch vụ vector. |
| Đóng gói Windows | PyInstaller đóng gói backend và assets. electron-builder tạo bộ cài NSIS x64 từ `package-lock.json`. |

## Các ranh giới cần củng cố

- Bản gốc có thể đọc cấu hình Codex của người dùng và thử lại khi tùy chọn tắt công cụ lỗi. Một số luồng khởi chạy Codex trong thư mục tài liệu và có cấu hình tham số tùy ý.
- Cần kiểm soát tài liệu không đáng tin, đường thực thi, công cụ Codex, nội dung lỗi, navigation/IPC trong Electron và thao tác thay đổi trạng thái qua HTTP loopback.
- Bản fork cần ID cài đặt, dữ liệu và nguồn cập nhật riêng để tránh dùng nhầm bản phát hành EasyRead.
- Nội dung gửi cho Codex ra khỏi máy dù thư viện và kết quả nằm cục bộ. Thông báo cần hiển thị trước các tác vụ AI.

## Luồng xử lý trong ResearchReader

Luồng import vẫn dùng thư viện và bộ xử lý PDF của EasyRead. Với tác vụ AI, lớp dịch hoặc chat xây ngữ cảnh từ workspace rồi gọi `engines/codex_cli.py`. Adapter kiểm tra capability, tạo thư mục tạm, gửi ngữ cảnh và nhận JSONL. `translate/` chuyển dữ liệu hợp lệ vào workspace. `chat/` giữ hội thoại riêng và reader có thể lưu câu trả lời vào ghi chú.

Mục glossary chỉnh tay được ghi cùng `paper.json` qua khóa sẵn có. Bộ chuẩn hóa thuật ngữ đối chiếu với nguyên văn của khối và loại phần công thức, code, URL khỏi phép thay thế. Các chỉnh sửa và ghi chú của người đọc tiếp tục dùng `reader.json`.

Electron có ID riêng và chỉ điều hướng renderer chính trong origin backend. Quy trình đóng gói Windows tạo backend đông cứng bằng PyInstaller và installer x64 bằng NSIS. [Cấu hình bảo mật](SECURITY.md) · [Kiểm thử](VERIFICATION.md)
