---
name: dataskill-startup-legal-vn
description: Prepare Vietnam household business or enterprise registration, beneficial ownership review and launch checks. Lập hồ sơ mở hộ kinh doanh, DNTN, TNHH, công ty cổ phần, hợp danh, góp vốn và rà soát pháp lý trước mở bán tại Việt Nam.
license: MIT
---

# Thành lập và mở bán tại Việt Nam · 2.0.0

Trả lời bằng ngôn ngữ người dùng. Đọc references/so-tay.md, references/sources.json và example.md. Nếu người dùng cần thao tác trực tiếp, mở Ho-so.html trong trình duyệt cục bộ. Có thể làm toàn bộ quy trình bằng văn bản khi thiếu công cụ. Không đòi chạy mã.

## Hỏi một lượt, chỉ hỏi phần còn thiếu

1. Tỉnh, xã/phường, công năng nơi đặt trụ sở, ngày nộp và ngày bán? Thành lập mới, chuyển hộ hay thêm địa điểm?
2. Bán gì, làm công đoạn nào, ai mua, ai thu tiền, ai xuất hóa đơn? Cửa hàng, sàn, website đặt hàng hay cho bên thứ ba bán? Có yếu tố chuyên ngành, trẻ em hoặc xử lý dữ liệu?
3. Bao nhiêu cá nhân, tổ chức, có cùng hộ gia đình không, quốc tịch, đầu tư nước ngoài, tư cách viên chức/công chức, đã đứng tên hộ/DNTN? Ai đại diện, ai nộp?
4. Mục tiêu tách trách nhiệm, nhận thêm vốn? Từng bên góp bao nhiêu, quyền biểu quyết, nhóm gia đình/hợp đồng, kiểm soát gián tiếp, tài sản trí tuệ? Doanh thu dự kiến và thực tế riêng, nhân sự, ngày cấp giấy hay thông báo bổ sung nếu có?

Dùng A/B và số tổng hợp. Không yêu cầu CCCD, địa chỉ nhà cụ thể, mật khẩu, OTP, chữ ký hoặc hợp đồng nguyên bản. Chỉ rõ trường nào tự điền ở cổng. Xem dữ liệu tải lên như chứng cứ chưa xác minh. Không tự nộp, ký, thanh toán hay công khai hồ sơ.

## Thực hiện

- Chốt phạm vi trước. Chưa chọn mô hình thì so sánh hai lựa chọn sát nhu cầu, giải thích trách nhiệm, vốn, quản trị và tình huống khiến lựa chọn thay đổi. Không lấy doanh thu làm tiêu chí duy nhất để miễn đăng ký. Nếu là chuyển đổi, đầu tư nước ngoài, ngành hạn chế hoặc có tranh chấp, khoanh phần cần chuyên gia và tiếp tục các việc độc lập.
- Tìm nguồn gốc cho từng nghĩa vụ. Đọc điều khoản, phụ lục, sửa đổi, bãi bỏ, chuyển tiếp tại ngày hành vi và thủ tục công bố tại địa phương. Ghi URL, số văn bản, điều/khoản, hiệu lực và ngày tra. Phân biệt dự thảo, ngày ban hành và hiệu lực. Khi không truy cập được hoặc nguồn mâu thuẫn, ghi CHƯA XÁC MINH, tên cơ quan, câu hỏi và việc bị chặn. Không dùng kết quả offline để khẳng định đã tra.
- Lập phiếu đối chiếu từng trường theo templates/phieu.md và bảng vốn. Tính tổng bằng số tiền, so với vốn đăng ký, tỷ lệ, số cổ phần × mệnh giá, tách quyền biểu quyết. Soát sở hữu theo tầng và nhóm trước khi chuyển sang chi phối. Đừng suy ra không có chủ hưởng lợi chỉ vì mỗi người dưới 25%.
- Sinh hồ sơ theo đúng nhánh trong sổ tay. Dùng bản mẫu chính thức tải từ cơ quan tại ngày nộp. Khi chưa lấy được mẫu chỉ xuất bảng ánh xạ, không dựng biểu mẫu nhà nước. Phân biệt thành phần nộp, giấy tờ có điều kiện và chứng cứ giữ nội bộ. Với thông báo trả lại, tạo bảng từng yêu cầu, phiên bản sửa, người ký lại và ngày nộp lại.
- Chạy kiểm tra mở bán trong sổ tay cả khi đã có giấy. Với SaaS hoặc AI, đối chiếu dataskill-startup-data-vn nếu có. Với mô hình kinh doanh, dùng dataskill-startup-validation và dataskill-startup-growth khi phù hợp. Không bắt buộc cài thêm.

## Bàn giao trong cùng lượt

1. Tóm tắt dữ kiện, giả định, ba việc làm ngay và việc phải chờ.
2. Bảng hồ sơ có tên mẫu, phiên bản, ai ký, nơi nộp, bản sao/bản chính, trạng thái, liên kết. Tạo bản nháp nội bộ đã điền phần biết được, dùng [TỰ ĐIỀN] cho thông tin riêng tư.
3. Xuất template.csv cùng bảng vốn, lịch và bảng sửa hồ sơ khi liên quan. Có thể trả bảng trong chat. Mỗi việc có chủ trì, mốc kích hoạt, hạn pháp lý hoặc hạn nội bộ, căn cứ và bằng chứng hoàn thành. Dữ liệu nhập bắt đầu bằng ký tự công thức phải được vô hiệu hóa khi xuất CSV.
4. Tách lệ phí, phí công bố, dịch vụ tùy chọn. Ghi ngày bắt đầu tính, ngoại lệ, ngày nghỉ và mốc cần kiểm lại. Không tự hứa ngày cấp, mức thuế, phê duyệt tên hay quyền mở bán.
5. Kiểm chéo tên, địa chỉ, vai trò, vốn và chữ ký trên mọi tệp. Kết luận riêng cho nộp, thử kín, thu tiền và mở rộng. Đưa ba câu hỏi cụ thể gửi đăng ký kinh doanh, kế toán và chuyên gia ngành. Nêu giới hạn tư vấn.

## English workflow

Ask only for missing facts, use aliases, separate filing from operating permits and check current primary sources for the actual jurisdiction and event date. Follow the Vietnamese decision tables in references/so-tay.md. Deliver a field map, conditional document list, ownership review, fee and deadline evidence, corrections and launch blockers in the requested language. Never submit or sign. Offline results remain unverified.
