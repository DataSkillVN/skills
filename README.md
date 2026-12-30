# DataSkill

**Thư viện skill AI miễn phí, mã nguồn mở cho cộng đồng Việt Nam.**

[Website](https://dataskill.cloud.run/) · [Tra cứu theo ngành](catalog/industries.md) · [Lịch sử cập nhật](https://github.com/DataSkillVN/skills/commits/main/) · [English](README.en.md)

Chọn lĩnh vực của bạn để tìm các skill phù hợp. Mỗi skill có hướng dẫn và ví dụ đầu ra để bạn xem trước khi cài vào Antigravity, Claude Code hoặc Codex.

<!-- catalog:start -->

**36 skill** thuộc **15 ngành và lĩnh vực**

## Ngành và lĩnh vực được hỗ trợ

Chọn một lĩnh vực để xem các skill tương ứng. Một skill có thể thuộc nhiều lĩnh vực.

| [Giáo dục và đào tạo](catalog/industries.md#education) · 7 | [Công nghệ thông tin](catalog/industries.md#tech) · 4 | [Phân tích dữ liệu](catalog/industries.md#data) · 4 |
|---|---|---|
| [Nghiên cứu](catalog/industries.md#research) · 2 | [Thiết kế và sáng tạo](catalog/industries.md#creative) · 4 | [Marketing và truyền thông](catalog/industries.md#marketing) · 7 |
| [Kinh doanh và bán hàng](catalog/industries.md#sales) · 9 | [Chăm sóc khách hàng](catalog/industries.md#support) · 7 | [Tài chính và kế toán](catalog/industries.md#finance) · 4 |
| [Nhân sự](catalog/industries.md#hr) · 2 | [Pháp lý](catalog/industries.md#legal) · 2 | [Quản trị và điều hành](catalog/industries.md#management) · 9 |
| [Hành chính văn phòng](catalog/industries.md#office) · 9 | [Kho vận và logistics](catalog/industries.md#logistics) · 1 | [Khởi nghiệp](catalog/industries.md#startup) · 4 |

## Skill mới nhất

| Tên skill | Lĩnh vực |
|---|---|
| [Thiết kế slide kể chuyện](skills/dataskill-slide-studio/SKILL.md) | Thiết kế và sáng tạo, Hành chính văn phòng, Giáo dục và đào tạo |
| [Kiểm tra dữ liệu và dịch vụ AI](skills/dataskill-startup-data-vn/SKILL.md) | Khởi nghiệp, Pháp lý, Công nghệ thông tin |
| [Quản trị dòng tiền và mở rộng](skills/dataskill-startup-growth/SKILL.md) | Khởi nghiệp, Tài chính và kế toán, Quản trị và điều hành |
| [Lập hồ sơ hộ kinh doanh và thành lập doanh nghiệp](skills/dataskill-startup-legal-vn/SKILL.md) | Khởi nghiệp, Pháp lý, Quản trị và điều hành |
| [Kiểm chứng ý tưởng khởi nghiệp](skills/dataskill-startup-validation/SKILL.md) | Khởi nghiệp, Nghiên cứu, Kinh doanh và bán hàng |
| [Thiết kế UI có bản sắc](skills/dataskill-ui-craft/SKILL.md) | Thiết kế và sáng tạo, Công nghệ thông tin |

[Xem tất cả skill](skills/) · [Bộ skill theo chủ đề](packs/)

<!-- catalog:end -->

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

Mở lại dự án nếu cần, kiểm tra tên skill trong công cụ rồi thử với [ví dụ đi kèm](skills/dataskill-meeting-minutes/example.md). Dùng dữ liệu giả trước khi áp dụng vào tài liệu thật.

## Theo dõi cập nhật và góp ý

DataSkill được phát triển liên tục. [Lịch sử cập nhật](https://github.com/DataSkillVN/skills/commits/main/) ghi lại từng thay đổi. Bản đã chép vào dự án cần được cập nhật thủ công. Hãy sao lưu phần bạn đã chỉnh trước khi thay thế.

[Đề xuất skill](https://github.com/DataSkillVN/skills/issues/new) kèm một ví dụ đầu vào đã ẩn danh và kết quả bạn muốn nhận. Với vấn đề nhạy cảm, hãy [báo riêng](SECURITY.md).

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
