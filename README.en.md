# DataSkill

**Free, open-source AI skills for Vietnamese teams and professionals.**

[Tiếng Việt](README.md) · [Website](https://dataskill.cloud.run/) · [Browse by field](catalog/industries.md) · [Recent changes](https://github.com/DataSkillVN/skills/commits/main/)

Explore the library by professional field. Each skill includes instructions and a worked example. Review both before installing it in Antigravity, Claude Code or Codex.

<!-- catalog:start -->

**36 skills** across **15 fields**

## Supported fields

Select a field to browse its skills. A skill may appear in several fields.

| [Education](catalog/industries.md#education) · 7 | [Information technology](catalog/industries.md#tech) · 4 | [Data analytics](catalog/industries.md#data) · 4 |
|---|---|---|
| [Research](catalog/industries.md#research) · 2 | [Design and creative](catalog/industries.md#creative) · 4 | [Marketing and communications](catalog/industries.md#marketing) · 7 |
| [Sales](catalog/industries.md#sales) · 9 | [Customer support](catalog/industries.md#support) · 7 | [Finance and accounting](catalog/industries.md#finance) · 4 |
| [Human resources](catalog/industries.md#hr) · 2 | [Legal](catalog/industries.md#legal) · 2 | [Management](catalog/industries.md#management) · 9 |
| [Office administration](catalog/industries.md#office) · 9 | [Logistics](catalog/industries.md#logistics) · 1 | [Startups](catalog/industries.md#startup) · 4 |

## Recently added

| Skill | Fields |
|---|---|
| [Build an editable slide narrative](skills/dataskill-slide-studio/SKILL.md) | Design and creative, Office administration, Education |
| [Review startup data flows in Vietnam](skills/dataskill-startup-data-vn/SKILL.md) | Startups, Legal, Information technology |
| [Plan runway and growth](skills/dataskill-startup-growth/SKILL.md) | Startups, Finance and accounting, Management |
| [Prepare Vietnam business registration and launch checks](skills/dataskill-startup-legal-vn/SKILL.md) | Startups, Legal, Management |
| [Validate a startup idea](skills/dataskill-startup-validation/SKILL.md) | Startups, Research, Sales |
| [Design a distinctive interface](skills/dataskill-ui-craft/SKILL.md) | Design and creative, Information technology |

[All skills](skills/) · [Skill packs](packs/)

<!-- catalog:end -->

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

Reopen your project if needed, check that your tool lists the skill and try the [included example](skills/dataskill-meeting-minutes/example.md) with sample data.

## Updates and contributions

DataSkill is under active development. [Commit history](https://github.com/DataSkillVN/skills/commits/main/) tracks changes. Local copies need manual updates. Back up your edits before replacing them.

[Suggest a skill](https://github.com/DataSkillVN/skills/issues/new) with anonymized input and your desired result. [Report sensitive issues privately](SECURITY.md).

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
