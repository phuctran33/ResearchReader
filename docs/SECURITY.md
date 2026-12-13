# Bảo mật và dữ liệu

ResearchReader lưu PDF, bản dịch, highlight và ghi chú ở máy của người đọc. Khi dùng Codex, ứng dụng gửi câu hỏi, trích đoạn và ảnh trang cần thiết tới OpenAI qua Codex CLI. Import PDF mặc định chỉ chuẩn bị tài liệu cục bộ. Người dùng có thể bật dịch khi import hoặc gọi AI từ reader.

## Codex CLI

- ResearchReader dò bản thực thi gốc. Nút kiểm tra dùng `codex login status` và báo đăng nhập bằng ChatGPT. CLI tự quản lý phiên đăng nhập. ResearchReader không đọc tệp xác thực hoặc truy xuất token.
- Mỗi tác vụ có thư mục tạm riêng, nhận prompt qua stdin và chỉ thấy các ảnh đã chọn làm tệp đính kèm. CLI chạy với `--sandbox read-only`, `--ephemeral`, `--ignore-user-config`, giới hạn approval và tắt shell, hooks, apps, plugins, MCP và web search. Ứng dụng kiểm tra capability trên CLI và dừng nếu thiếu. Không sửa cấu hình Codex toàn cục.
- Cấu hình ResearchReader chỉ đưa model, mức suy luận và service tier qua các trường cụ thể. Paper, lựa chọn và câu hỏi không thể cung cấp tham số tiến trình. Lỗi hiển thị bằng thông báo cố định thay vì stderr thô.
- Prompt yêu cầu xem tài liệu là dữ liệu không đáng tin. Các hàng rào của tiến trình ngăn thao tác công cụ ngay cả khi model trả lời sai hướng. Nội dung model tạo vẫn cần đối chiếu với trang nguồn.
- Đường Codex tạo ảnh của upstream bị vô hiệu hóa. Ảnh PDF gốc và khả năng gửi ảnh trang để đối chiếu vẫn dùng được.

## Desktop và HTTP

- Backend bind `127.0.0.1`, kiểm tra Host và Origin. Các yêu cầu thay đổi dữ liệu cần token của tiến trình.
- Electron bật context isolation và renderer sandbox. Điểm gọi IPC kiểm tra frame nguồn, navigation trong cửa sổ phải cùng origin với backend. Liên kết HTTP/HTTPS mở bằng trình duyệt mặc định. Ứng dụng không đăng ký updater từ nguồn EasyRead.
- Backend loopback phục vụ tài khoản Windows hiện tại. Tiến trình khác chạy dưới cùng tài khoản có thể kết nối hoặc truy cập dữ liệu của tài khoản đó.

Tham khảo [Codex CLI](https://learn.chatgpt.com/docs/developer-commands?surface=cli), [cấu hình Codex](https://learn.chatgpt.com/docs/config-file/config-reference) và [Electron Security](https://www.electronjs.org/docs/latest/tutorial/security).
