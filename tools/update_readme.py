"""Regenerate the two overview blocks and the bilingual field index."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABELS = {
    'education': ('Giáo dục và đào tạo', 'Education'),
    'tech': ('Công nghệ thông tin', 'Information technology'),
    'data': ('Phân tích dữ liệu', 'Data analytics'),
    'research': ('Nghiên cứu', 'Research'),
    'creative': ('Thiết kế và sáng tạo', 'Design and creative'),
    'marketing': ('Marketing và truyền thông', 'Marketing and communications'),
    'sales': ('Kinh doanh và bán hàng', 'Sales'),
    'support': ('Chăm sóc khách hàng', 'Customer support'),
    'finance': ('Tài chính và kế toán', 'Finance and accounting'),
    'hr': ('Nhân sự', 'Human resources'),
    'legal': ('Pháp lý', 'Legal'),
    'management': ('Quản trị và điều hành', 'Management'),
    'office': ('Hành chính văn phòng', 'Office administration'),
    'logistics': ('Kho vận và logistics', 'Logistics'),
    'startup': ('Khởi nghiệp', 'Startups'),
    'health': ('Y tế', 'Healthcare'), 'agri': ('Nông nghiệp', 'Agriculture'),
    'manufacturing': ('Sản xuất', 'Manufacturing'), 'construction': ('Xây dựng', 'Construction'),
    'travel': ('Du lịch', 'Travel'), 'realty': ('Bất động sản', 'Real estate'),
}
START, END = '<!-- catalog:start -->', '<!-- catalog:end -->'


def title(row, lang):
    return re.sub(r'([\\\\|<>\[\]])', r'\\\1', ' '.join(row['title'][lang].split()))


def build():
    rows = json.loads((ROOT / 'catalog/skills.json').read_text())
    names = {r['name'] for r in rows}
    folders = {p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md')}
    if not names or len(names) != len(rows) or names != folders:
        raise ValueError('Check duplicate names or mismatches between catalog/skills.json and skills/*/SKILL.md')
    groups = {}
    for row in rows:
        if not re.fullmatch('dataskill-[a-z0-9-]+', row['name']) or row['path'] != 'skills/' + row['name']:
            raise ValueError(row['name'])
        if not row['industries']:
            raise ValueError('Missing industries: ' + row['name'])
        for key in sorted(set(row['industries'])):
            if not re.fullmatch('[a-z0-9-]+', key):
                raise ValueError(key)
            groups.setdefault(key, []).append(row)

    # The first-parent timeline groups all files in a merged release together.
    history = subprocess.check_output([
        'git', 'log', '--first-parent', '--no-renames', '--diff-filter=A',
        '--format=', '--name-only', '--', 'skills/*/SKILL.md'
    ], cwd=ROOT, text=True).splitlines()
    order = list(dict.fromkeys(Path(p).parent.name for p in history if p))
    rank = {name: i for i, name in enumerate(order)}
    if names - rank.keys():
        raise ValueError('Commit the new skill first and fetch full history (fetch-depth: 0)')
    recent = sorted(rows, key=lambda r: rank[r['name']])[:6]
    keys = [k for k in LABELS if k in groups] + sorted(groups.keys() - LABELS.keys())

    def label(k, i):
        return LABELS.get(k, (k, k))[i]

    index = ['# Ngành và lĩnh vực · Fields', '[Tiếng Việt](../README.md) · [English](../README.en.md)']
    for k in keys:
        index.append(f'## {k}\n\n**{label(k, 0)} · {label(k, 1)}**')
        index.append('\n'.join(f"- [{title(r, 'vi')} · {title(r, 'en')}](../{r['path']}/SKILL.md) · `{r['name']}`" for r in groups[k]))
    output = {ROOT / 'catalog/industries.md': '\n\n'.join(index) + '\n'}
    for i, lang in enumerate(('vi', 'en')):
        file = ROOT / ('README.en.md' if i else 'README.md')
        source = file.read_text()
        if source.count(START) != 1 or source.count(END) != 1 or source.index(START) > source.index(END):
            raise ValueError('Missing or duplicated README markers')
        def tr(vi, en):
            return en if i else vi
        fields = [f'[{label(k, i)}](catalog/industries.md#{k}) · {len(groups[k])}' for k in keys]
        fields.extend([''] * (-len(fields) % 3))
        body = [
            tr(f"**{len(rows)} skill** thuộc **{len(keys)} ngành và lĩnh vực**", f"**{len(rows)} skills** across **{len(keys)} fields**"),
            tr('## Ngành và lĩnh vực được hỗ trợ', '## Supported fields'),
            tr('Chọn một lĩnh vực để xem các skill tương ứng. Một skill có thể thuộc nhiều lĩnh vực.', 'Select a field to browse its skills. A skill may appear in several fields.'),
            '| ' + ' | '.join(fields[:3]) + ' |\n|---|---|---|\n' +
            '\n'.join('| ' + ' | '.join(fields[j:j+3]) + ' |' for j in range(3, len(fields), 3)),
            tr('## Skill mới nhất', '## Recently added'),
            tr('| Tên skill | Lĩnh vực |', '| Skill | Fields |') + '\n|---|---|\n' +
            '\n'.join(f"| [{title(r, lang)}]({r['path']}/SKILL.md) | {', '.join(label(k, i) for k in dict.fromkeys(r['industries']))} |" for r in recent),
            tr('[Xem tất cả skill](skills/) · [Bộ skill theo chủ đề](packs/)', '[All skills](skills/) · [Skill packs](packs/)'),
        ]
        output[file] = source.split(START)[0] + START + '\n\n' + '\n\n'.join(body) + '\n\n' + END + source.split(END)[1]
    for path, content in output.items():
        path.write_text(content, encoding='utf-8')


if __name__ == '__main__':
    build()
