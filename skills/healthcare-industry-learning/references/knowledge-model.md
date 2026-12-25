# Knowledge model / 知识沉淀

Keep the shipped starter vocabulary and trend index read-only. They are a compact public baseline, not a reproduction of any private learner's historical database. If a user supplies an existing taxonomy, preserve its codes and definitions, creating a crosswalk instead of renumbering.

## A–F concept taxonomy
A Policy and regulation / 政策监管; B Drugs and clinical research / 创新药与临床研究; C Devices and diagnostics / 医疗器械与诊断; D Care delivery and payment / 医疗服务与支付; E Corporate strategy and capital / 企业经营与资本; F Frontier tech and trends / 前沿技术与产业趋势.

Read `starter-concepts.csv` and `starter-trends.csv` in this directory. IDs prefixed SEED are deliberately provisional. Match normalized Chinese/English name, abbreviation and synonyms; distinguish related-but-different concepts. If a match exists, propose enrichment not duplication. If no store is present, propose candidate concepts without permanent IDs. Avoid implying a previously accumulated 66-term private dictionary is present.

## Suggested workspace (outside installed skill)
```
healthcare-learning/
  reports/YYYY-MM-DD.md
  evidence/YYYY-MM-DD.json
  knowledge/concepts.csv
  knowledge/trends.csv
  knowledge/trend-evidence.csv
  proposals/YYYY-MM-DD.md
```

Concept fields: id, category, term_zh, term_en, aliases, definition, common_misunderstanding, first_seen, last_reviewed, evidence_url, related_ids, status.
Trend fields: id, name, hypothesis, mechanism, leading_indicators, counter_signals, last_reviewed, status.
Trend evidence fields: trend_id, event_id, date, direction (supports/challenges/neutral), source_url, reason, limits.

## Updating and learning
Propose 3–6 concept updates max (fewer if appropriate); distinguish candidate vs existing, add source link and cross-reference. Track trend evidence without promoting single events to established trends. Assess monthly: supporting and contradictory events, what changed, what did not, next indicators. If storage explicitly authorized, write a new dated proposal/ledger/report, show diff before nontrivial changes, preserve history. No personal or proprietary data in a public repo.
