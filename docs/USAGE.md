# Usage / 使用指南

## Run modes
- Weekly / 每周：default previous seven completed local calendar dates, e.g., on 2026-12-25 in Asia/Shanghai, 2026-12-18 to 2026-12-24 inclusive.
- Historical / 历史：state explicit dates; use contemporaneous evidence and note later corrections separately.
- Concept / 概念：define and place a term, give a misconception and cross-links.
- Trend / 趋势：compare dated support and counterevidence, not a guess based on headlines.
- Offline / 离线：analyze supplied source documents only or provide a research watchlist.

## Store learning in a workspace
Create a separate project folder, ask the agent to place report Markdown under reports/, evidence ledger under evidence/, and change proposal under proposals/. Initialize your own concepts.csv/trends.csv by copying public starter data if desired; ensure backups and user approval before modifying existing files. See the skill's knowledge-model reference. Use a consistent timezone and date format.

Ask: “Use this skill for the week of [start] to [end], China/global, Chinese, beginner level. Read existing knowledge files, do not overwrite them, and write a proposed diff.”

## Schedule
For a weekly Friday run, configure your chosen agent scheduler with the same request and authorized data/search/workspace access. Set timezone explicitly; do not embed secret tokens in scripts or commit them. Verify the first scheduled execution and its evidence ledger; an unavailable search service must produce a disclosed incomplete report. This release includes no scheduler or API integration.

## Interpret verification
The validator only checks JSON fields, basic dates, counts and evidence-type consistency. You must read and check source content, clinical/transaction/regulatory status, independence, and caveats. Before sharing publicly, use the manual rubric and remove private or restricted material.
