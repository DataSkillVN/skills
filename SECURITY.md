# Báo lỗi / Reporting

Không đăng công khai dữ liệu cá nhân, khóa truy cập hoặc chi tiết có thể bị lợi dụng. Dùng mục Liên hệ trên [DataSkill](https://dataskill.cloud.run/#contact) và gửi riêng tên skill, phiên bản, tác động và ví dụ đã thay dữ liệu thật.

Report sensitive issues privately through the contact page above. Include the affected version and a sanitized reproduction. Review scripts and dependencies before use. Test on copies with minimal permissions.

## DataSkill Security 1.0

Trước khi gộp, xem Files changed, đặc biệt .github/, tools/, mã thực thi, quyền truy cập và tài nguyên nhúng. Kiểm tra tác giả và nguồn. Không chạy skill lạ trên máy có tài khoản thật. Kiểm tra độc lập mọi thay đổi của chính bộ quét và workflow.

Chạy từ thư mục gốc trên bản checkout sạch với Python 3.10+ bằng lệnh sau.

```bash
python3 -I -B tools/scan_skills.py
```

Bộ quét đọc tệp, so khớp danh mục, kiểm tra định dạng và một số dấu hiệu lộ khóa, chuyển dữ liệu, lệnh từ xa, can thiệp chỉ dẫn AI và đối tượng nhúng. Tệp lạ sẽ yêu cầu kiểm tra. Không coi kết quả đạt là bảo đảm an toàn. Không thêm ngoại lệ chỉ để vượt kiểm tra. Với cảnh báo thật, tạm dừng phát hành, thu hồi khóa bị lộ, thông báo riêng, rà soát lịch sử và thay thế gói bị ảnh hưởng.

Quản trị viên cần bật 2FA hoặc passkey, rà quyền thành viên, bật secret scanning và push protection nếu khả dụng. Sau lần chạy đầu, đặt ruleset cho main yêu cầu PR và kiểm tra Scan skill packages, cấm force push và xóa nhánh. Với nhóm có nhiều người, phân công người duyệt độc lập. Giữ quyền mặc định Actions ở mức đọc và chỉ cấp quyền ghi cho công việc tạo PR README. Kiểm tra log định kỳ và sao lưu kho ở nơi riêng.

## English

Review executable changes, scanners and workflows independently. Run the static check above on a clean checkout. It detects selected indicators, not all malicious behavior. Require the scan and PR review on main through repository settings. Revoke exposed secrets promptly and report incidents privately.
