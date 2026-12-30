# DataSkill

**Thư viện skill AI miễn phí cho người dùng Việt Nam**

[Khám phá DataSkill](https://dataskill.cloud.run/) · [Tất cả skill](skills/) · [Cập nhật gần đây](https://github.com/DataSkillVN/skills/commits/main/) · [English](README.en.md)

Bạn thường xuyên phải giải thích lại cho AI cách làm một báo cáo, soạn giáo án hay kiểm tra bảng dữ liệu? Mỗi skill trong DataSkill lưu sẵn các bước làm, tiêu chí kiểm tra và ví dụ đầu ra. Lần sau, bạn chỉ cần gọi tên skill và cung cấp dữ liệu cho công việc mới.

## Thử với một cuộc họp

> Dùng `dataskill-meeting-minutes` để tổng hợp ghi chú sau. [01] Lan nhận gửi bản mẫu vào thứ Sáu. [02] Minh đề nghị tăng ngân sách, cả nhóm chưa duyệt.

| Nội dung | Trạng thái | Người phụ trách | Thời hạn |
|---|---|---|---|
| [01] Gửi bản mẫu | Đã thống nhất | Lan | Thứ Sáu, chưa rõ ngày |
| [02] Tăng ngân sách | Chờ duyệt | Chưa phân công | Chưa chốt |

Minh là người đề xuất. Ghi chú chưa giao cho Minh việc điều chỉnh ngân sách. [Xem cách skill xử lý thông tin còn thiếu](skills/dataskill-meeting-minutes/SKILL.md).

## Chọn việc bạn muốn làm

Mở một ví dụ để xem đề bài và kết quả mẫu.

| Lĩnh vực | Ví dụ thực hành |
|---|---|
| Công việc văn phòng | [Biên bản họp](skills/dataskill-meeting-minutes/example.md) · [Email](skills/dataskill-email/example.md) · [Báo cáo tuần](skills/dataskill-weekly-report/example.md) |
| Giảng dạy | [Giáo án](skills/dataskill-lesson-planner/example.md) · [Phiếu học tập](skills/dataskill-worksheet/example.md) · [Tiêu chí chấm](skills/dataskill-rubric/example.md) |
| Bán hàng và hỗ trợ | [Báo giá](skills/dataskill-quote/example.md) · [Nhắc khách sau tư vấn](skills/dataskill-sales-followup/example.md) · [Xử lý khiếu nại](skills/dataskill-complaint-handler/example.md) |
| Truyền thông | [Lịch nội dung](skills/dataskill-content-calendar/example.md) · [Kịch bản video](skills/dataskill-short-video/example.md) · [Đánh giá chiến dịch](skills/dataskill-campaign-review/example.md) |
| Dữ liệu và vận hành | [Kiểm tra CSV](skills/dataskill-csv-audit/example.md) · [Đối chiếu công nợ](skills/dataskill-reconcile/example.md) · [Kiểm kê](skills/dataskill-inventory/example.md) |
| Thiết kế | [Kể chuyện bằng slide](skills/dataskill-slide-studio/example.md) · [PowerPoint Morph](skills/dataskill-morph/example.md) · [Thiết kế giao diện](skills/dataskill-ui-craft/example.md) |
| Khởi nghiệp | [Kiểm chứng ý tưởng](skills/dataskill-startup-validation/example.md) · [Hồ sơ kinh doanh tại Việt Nam](skills/dataskill-startup-legal-vn/example.md) · [Dòng tiền](skills/dataskill-startup-growth/example.md) |

[Xem toàn bộ thư viện](skills/) · [Các bộ skill theo công việc](packs/) · [Video minh họa Morph](examples/DataSkill-Morph-10.mp4)

## Cài skill đầu tiên

Mở Terminal trong thư mục dự án sau khi cài Node.js và npx. Chọn công cụ bạn dùng bên dưới để cài skill biên bản họp. Để cài skill khác, thay `dataskill-meeting-minutes` bằng tên thư mục tương ứng trong [thư viện](skills/).

<details>
<summary>Antigravity</summary>

```bash
npx skills@1.13.1 add DataSkillVN/skills --skill dataskill-meeting-minutes -a antigravity --copy
```

</details>

<details>
<summary>Claude Code</summary>

```bash
npx skills@1.13.1 add DataSkillVN/skills --skill dataskill-meeting-minutes -a claude-code --copy
```

</details>

<details>
<summary>Codex</summary>

```bash
npx skills@1.13.1 add DataSkillVN/skills --skill dataskill-meeting-minutes -a codex --copy
```

</details>

<details>
<summary>Cài thủ công bằng ZIP</summary>

Chọn **Code → Download ZIP**, giải nén rồi chép nguyên thư mục skill vào dự án.

- Antigravity / Codex → `.agents/skills/`
- Claude Code → `.claude/skills/`

</details>

Mở lại dự án nếu cần, kiểm tra tên skill trong công cụ rồi thử với ghi chú ở đầu trang. Dùng dữ liệu giả trước khi áp dụng vào tài liệu thật.

## Theo dõi cập nhật và góp ý

DataSkill được phát triển liên tục. [Lịch sử cập nhật](https://github.com/DataSkillVN/skills/commits/main/) ghi lại từng thay đổi. Bản đã chép vào dự án cần được cập nhật thủ công. Hãy sao lưu phần bạn đã chỉnh trước khi thay thế.

Bạn có một việc lặp lại mỗi tuần? [Đề xuất skill](https://github.com/DataSkillVN/skills/issues/new) kèm một ví dụ đầu vào đã ẩn danh và kết quả bạn muốn nhận. Với vấn đề nhạy cảm, hãy [báo riêng](SECURITY.md).

## Tài liệu kỹ thuật

Kho này chứa các skill do DataSkill phát triển. [Danh mục JSON](catalog/skills.json) lưu tên, phiên bản và công cụ hỗ trợ. Mỗi [bộ skill](packs/) là danh sách gợi ý để bạn chọn cài.

<details>
<summary>PowerPoint Morph & CSV</summary>

[Slide mẫu](examples/DataSkill-Morph-10.pptx) · [Tự chạy](examples/DataSkill-Morph-10-Auto.ppsx) · [Video mô phỏng](examples/DataSkill-Morph-10.mp4)

![Các bố cục Morph](examples/overview.jpg)

Trong thư mục skill Morph, dùng Python 3.10+ trong môi trường ảo riêng. Tệp đầu ra phải là tên mới.

```bash
python -m pip install -r requirements.txt
python scripts/demo.py sample.pptx --word SKILL
```

Trình chiếu trong PowerPoint tương thích để xem hiệu ứng. Bản xem trước tĩnh có thể không phát Morph. Với CSV, chạy `python scripts/audit.py sample.csv --key id` từ thư mục skill CSV. Chỉ cần Python 3.10+.

</details>

<details>
<summary>Chạy kiểm thử từ thư mục gốc của kho (Bash)</summary>

```bash
venv_dir=$(mktemp -d)
python3 -m venv "$venv_dir"
source "$venv_dir/bin/activate"
python -m pip install -r skills/dataskill-morph/requirements.txt
python -B tools/check.py
```

</details>

Đọc mã và kiểm tra quyền truy cập trước khi chạy. Với hồ sơ kinh doanh, luôn đối chiếu biểu mẫu và quy định đang có hiệu lực tại nơi nộp.

[Hướng dẫn đóng góp](CONTRIBUTING.md) · [Công cụ cài đặt](https://github.com/vercel-labs/skills) · [Giấy phép MIT](LICENSE)
