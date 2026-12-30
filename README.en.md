# DataSkill

**Free AI skills for everyday work in Vietnamese**

[Visit DataSkill](https://dataskill.cloud.run/) · [All skills](skills/) · [Recent changes](https://github.com/DataSkillVN/skills/commits/main/) · [Tiếng Việt](README.md)

DataSkill gives your AI assistant reusable instructions for tasks like writing reports, planning lessons and checking spreadsheets. Each skill includes an example so you can inspect the expected result before installing it.

## Try it with meeting notes

> Use `dataskill-meeting-minutes` to summarize these notes. [01] Lan agreed to send the draft on Friday. [02] Minh proposed a budget increase. Approval is pending.

| Item | Status | Owner | Due |
|---|---|---|---|
| [01] Send the draft | Agreed | Lan | Friday, date unspecified |
| [02] Increase the budget | Awaiting approval | Unassigned | Not set |

Minh proposed the change. The notes do not assign the budget adjustment to him. [See how the skill handles missing details](skills/dataskill-meeting-minutes/SKILL.md).

## Find a task

Open any example to see the input and expected output.

| Area | Examples |
|---|---|
| Office work | [Meeting minutes](skills/dataskill-meeting-minutes/example.md) · [Email](skills/dataskill-email/example.md) · [Weekly report](skills/dataskill-weekly-report/example.md) |
| Teaching | [Lesson plan](skills/dataskill-lesson-planner/example.md) · [Worksheet](skills/dataskill-worksheet/example.md) · [Rubric](skills/dataskill-rubric/example.md) |
| Sales and support | [Quote](skills/dataskill-quote/example.md) · [Follow-up](skills/dataskill-sales-followup/example.md) · [Complaints](skills/dataskill-complaint-handler/example.md) |
| Marketing | [Content calendar](skills/dataskill-content-calendar/example.md) · [Video script](skills/dataskill-short-video/example.md) · [Campaign review](skills/dataskill-campaign-review/example.md) |
| Data and operations | [CSV audit](skills/dataskill-csv-audit/example.md) · [Reconciliation](skills/dataskill-reconcile/example.md) · [Inventory](skills/dataskill-inventory/example.md) |
| Design | [Slide storytelling](skills/dataskill-slide-studio/example.md) · [PowerPoint Morph](skills/dataskill-morph/example.md) · [Interface design](skills/dataskill-ui-craft/example.md) |
| Starting a business | [Idea validation](skills/dataskill-startup-validation/example.md) · [Vietnam registration](skills/dataskill-startup-legal-vn/example.md) · [Cash flow](skills/dataskill-startup-growth/example.md) |

[Browse the library](skills/) · [Task packs](packs/) · [Morph video](examples/DataSkill-Morph-10.mp4)

## Install your first skill

With Node.js and npx available, open a terminal in your project. Choose your tool below to install the meeting skill. For another task, replace `dataskill-meeting-minutes` with its [folder name](skills/).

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
<summary>Manual ZIP installation</summary>

Select **Code → Download ZIP**, extract the archive and copy the entire skill folder into your project.

- Antigravity / Codex → `.agents/skills/`
- Claude Code → `.claude/skills/`

</details>

Reopen your project if needed, check that your tool lists the skill and try the meeting example above with sample data.

## Updates and contributions

DataSkill is under active development. [Commit history](https://github.com/DataSkillVN/skills/commits/main/) tracks changes. Local copies need manual updates. Back up your edits before replacing them.

Have a recurring task? [Suggest a skill](https://github.com/DataSkillVN/skills/issues/new) with anonymized input and your desired result. [Report sensitive issues privately](SECURITY.md).

## Technical resources

This repository contains DataSkill Originals. The [JSON catalog](catalog/skills.json) lists names, versions and target tools. Each [pack](packs/) is a suggested selection for individual installation.

<details>
<summary>PowerPoint Morph & CSV</summary>

[Slides](examples/DataSkill-Morph-10.pptx) · [Autoplay](examples/DataSkill-Morph-10-Auto.ppsx) · [Simulated preview](examples/DataSkill-Morph-10.mp4)

In the Morph skill directory use a Python 3.10+ virtual environment. Use a new output name.

```bash
python -m pip install -r requirements.txt
python scripts/demo.py sample.pptx --word SKILL
```

Use a compatible PowerPoint slide show for playback. In the CSV skill directory run `python scripts/audit.py sample.csv --key id` with Python 3.10+.

</details>

<details>
<summary>Run repository checks from the project root (Bash)</summary>

```bash
venv_dir=$(mktemp -d)
python3 -m venv "$venv_dir"
source "$venv_dir/bin/activate"
python -m pip install -r skills/dataskill-morph/requirements.txt
python -B tools/check.py
```

</details>

Review scripts and permissions before running them. For business filings, verify current forms and rules with the relevant local authority.

[Contributing](CONTRIBUTING.md) · [Installer](https://github.com/vercel-labs/skills) · [MIT license](LICENSE)
