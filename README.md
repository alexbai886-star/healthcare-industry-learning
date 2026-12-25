# Healthcare Industry Learning Skill

**Turn weekly healthcare news into durable industry knowledge.**  
中文：[项目介绍与安装](README.zh-CN.md) · [Release review](docs/REVIEW.md)

**V1.0.0** · [Download the skill](https://github.com/alexbai886-star/healthcare-industry-learning/releases/download/v1.0.0/healthcare-industry-learning-v1.0.0.zip) · [Changelog](CHANGELOG.md)

A portable agent skill for business professionals, researchers and learners navigating healthcare and life sciences. It prioritizes verified developments and teaches the mechanisms behind them: where value is created, who pays, who bears risk, and what would invalidate a trend.

Author: Alex Bai · License: MIT.

## Quick start (Codex)

Extract the repository. In the extracted repository root, copy the complete skill folder into your project's skill directory (do not copy only SKILL.md):

```sh
mkdir -p .agents/skills
cp -R skills/healthcare-industry-learning .agents/skills/
```

If a folder with that name already exists, review it first rather than overwriting. For a standalone skill ZIP, extract the contained `healthcare-industry-learning/` folder directly into `.agents/skills/`. For user-wide scope, use `~/.agents/skills/`. Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force .agents/skills | Out-Null
Copy-Item -Recurse skills/healthcare-industry-learning .agents/skills/
```

Ask Codex: `Use $healthcare-industry-learning to research the past seven completed days in China and globally, write a concise evidence-based weekly report in English, and propose concept/trend updates.`

Use the skills picker or explicit invocation. If discovery differs in your installed client, consult its documentation. [OpenAI skill documentation](https://developers.openai.com/plugins/concepts/skills) · [OpenAI CLI manual installation paths](https://developers.openai.com/api/reference/cli).

## Outcome

- 5–8 independently verified events (or fewer with an explicit reason); coverage across five sectors.
- Evidence, mechanism, value-chain layer, stakeholders, trend, concept and source limitations.
- One or two cross-sector judgments; active recall questions; proposed knowledge updates.
- Optional structured evidence ledger; offline validation.

## What is included

```
skills/healthcare-industry-learning/
  SKILL.md            # agent instructions and triggers
  agents/openai.yaml # UI metadata
  references/        # sources, map, taxonomy, quality rubric, schemas
  assets/            # weekly Markdown template
  scripts/           # offline structural validator
docs/                # review, operation and compatibility
examples/            # marked synthetic report and ledger; sourced historical example
tests/               # deterministic offline regression tests
.github/workflows/   # CI for offline tests
LICENSE              # MIT
```

## Requirements and limits

Codex or another agent capable of reading skills; working web search plus source access for current news; Python 3.9+ with IANA timezone data only for optional ledger checks. No server, API key, private knowledge, scheduled task, or database is bundled. Agent platform/model quality and permissions affect results. A skill will not schedule itself; use your own approved automation and workspace. With no source access, it reports a research watchlist, not invented current news. Educational industry analysis only, not medical or investment advice.

Run tests from the repository root: `python3 -m unittest discover -s tests -v`. Run the example ledger: `python3 skills/healthcare-industry-learning/scripts/validate_ledger.py examples/synthetic-ledger.json --allow-synthetic`. Structural checks are not evidence verification.

See [workflow and workspace setup](docs/USAGE.md), [compatibility](docs/COMPATIBILITY.md), and [review checklist](docs/REVIEW.md). Do not upload private reports or patient data.
