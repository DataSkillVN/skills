# DataSkill · Agent skills for everyday work

[Tiếng Việt](README.md) · [Website](https://dataskill.cloud.run/) · [Contribute](CONTRIBUTING.md) · [MIT](LICENSE)

Version 0.1.0 ships seven bilingual skills. Two include Python utilities. The other five guide the agent through writing and planning tasks.

| Task | Skill ID | Try it |
|---|---|---|
| [Create editable PowerPoint Morph slides](skills/dataskill-morph/SKILL.md) | `dataskill-morph` | [ Example ](skills/dataskill-morph/example.md) |
| [Draft customer support replies](skills/dataskill-customer-support/SKILL.md) | `dataskill-customer-support` | [ Example ](skills/dataskill-customer-support/example.md) |
| [Triage and escalate complaints](skills/dataskill-complaint-handler/SKILL.md) | `dataskill-complaint-handler` | [ Example ](skills/dataskill-complaint-handler/example.md) |
| [Plan a classroom lesson](skills/dataskill-lesson-planner/SKILL.md) | `dataskill-lesson-planner` | [ Example ](skills/dataskill-lesson-planner/example.md) |
| [Extract decisions and action items](skills/dataskill-meeting-minutes/SKILL.md) | `dataskill-meeting-minutes` | [ Example ](skills/dataskill-meeting-minutes/example.md) |
| [Write community posts](skills/dataskill-social-content/SKILL.md) | `dataskill-social-content` | [ Example ](skills/dataskill-social-content/example.md) |
| [Audit CSV data quality](skills/dataskill-csv-audit/SKILL.md) | `dataskill-csv-audit` | [ Example ](skills/dataskill-csv-audit/example.md) |

## Install one skill

Review the source. In a test project with Node.js and npx, run the list command and then only the command for your agent. Substitute another ID from the table as needed. On a fork replace `DataSkillVN/skills` with your repository slug.

```bash
npx skills@1.13.1 add DataSkillVN/skills --list
```

**Antigravity**
```bash
npx skills@1.13.1 add DataSkillVN/skills --skill dataskill-customer-support -a antigravity --copy
```

**Claude Code**
```bash
npx skills@1.13.1 add DataSkillVN/skills --skill dataskill-customer-support -a claude-code --copy
```

**Codex**
```bash
npx skills@1.13.1 add DataSkillVN/skills --skill dataskill-customer-support -a codex --copy
```

Alternatively download and extract the ZIP. Copy one complete skill folder into the project’s `.agents/skills/` for Antigravity or Codex, or `.claude/skills/` for Claude Code. Reload your project if necessary. Confirm discovery in your agent. Back up any edits before replacing the folder.

> Use dataskill-customer-support to answer “Has my order shipped?” No order ID is available. Include a separate internal note.

Expect a private request for the ID and a suggested tracking check. Do not assume delivery.

## PowerPoint Morph

[Slides](examples/DataSkill-Morph-10.pptx) · [Autoplay](examples/DataSkill-Morph-10-Auto.ppsx) · [Simulated preview](examples/DataSkill-Morph-10.mp4)

In the Morph skill directory use a Python 3.10+ virtual environment. Use a new output name.

```bash
python -m pip install -r requirements.txt
python scripts/demo.py sample.pptx --word SKILL
```

Use a compatible PowerPoint slide show for playback. In the CSV skill directory run `python scripts/audit.py sample.csv --key id` with Python 3.10+.

## Development

[Four packs](packs/) are suggested sets, not installers. [Catalog](catalog/skills.json) lists intended agent targets. Installation checks do not verify agent behavior. Only original skills ship here. Keep external sources and licences separate.

Run these checks from the repository root in a Python environment.

```bash
python -m pip install -r skills/dataskill-morph/requirements.txt
python -B tools/check.py
```

[Reporting](SECURITY.md) · [Installer](https://github.com/vercel-labs/skills)
