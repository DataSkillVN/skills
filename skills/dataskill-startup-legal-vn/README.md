# DataSkill · Thành lập kinh doanh 2.0

Mở Ho-so.html bằng trình duyệt có JavaScript, không cần máy chủ. Chọn loại hình, nhập dữ liệu đã ẩn danh và bấm Xem danh sách. Đổi dữ liệu làm mất dấu tích. CSV giữ danh sách và trạng thái, không có chức năng nhập ngược. Muốn xem đủ sổ tay, mở phần dưới cùng. Liên kết ngoài chỉ mở khi người dùng chọn. Dùng example.md để thử. Không tải dữ liệu thật lên GitHub.

Cài cho agent bằng cách chép nguyên thư mục vào .agents/skills hoặc .claude/skills theo công cụ. Bắt đầu bằng “Dùng dataskill-startup-legal-vn. Hỏi phần còn thiếu rồi lập bảng từng giấy, ai ký, hạn, nơi nộp và việc phải xong trước khi thu tiền.”

Không cần cài thư viện để dùng bản offline. Kiểm tra bằng Node 22+ với node tools/test.js. Dựng lại bản offline bằng python3 tools/build.py (Python 3.10+, chạy trong thư mục skill, ghi đè Ho-so.html). Chỉ cần quyền đọc các tệp trong thư mục và quyền ghi khi dựng hoặc xuất. Agent cần web để kiểm chứng. Chạy lại kiểm thử sau khi sửa luật và đóng gói lại cả bản web.

English: open Ho-so.html locally. The form and reference manual are in Vietnamese. Use the agent for English output. The offline tool does not submit documents or validate the current law. Review the official forms for the actual filing date.
