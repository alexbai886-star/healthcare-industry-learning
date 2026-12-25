# Compatibility / 兼容性

| Environment | Design compatibility | Verification |
|---|---|---|
| Codex project skill | entire directory under .agents/skills/; name & description frontmatter | official docs and skill validator |
| Codex user skill | entire directory under ~/.agents/skills/ | official docs; runtime installation not performed |
| ChatGPT Skills | compatible instruction layout in principle | actual import UX not tested |
| Other agent skill runners | SKILL.md and Markdown/CSV resources are portable | installation/triggering untested; follow each platform docs |
| Manual AI prompt workflow | supply SKILL.md + explicitly needed referenced files | feasible manually; persistence/search depends on platform |
| Offline Python checker | Python 3.9+, standard library and IANA tzdata | unit-test fixture and failure scenarios |
| Real-time weekly run | requires authorized source retrieval and evidence verification | not guaranteed by package, must test with live sources |

Reference: OpenAI documentation [Skills](https://developers.openai.com/plugins/concepts/skills), [manual scope paths](https://developers.openai.com/api/reference/cli), [skill evaluations](https://developers.openai.com/blog/eval-skills). Checked during preparation on 2026-12-25. These are platform design references, not a claim that every host supports the same workflow.

The repository has no external service or paid dependency. The optional Python checker uses zoneinfo (Python 3.9+); if a Windows system lacks timezone data, install tzdata or use UTC. The checker does not access the network. No claim of universal installation or factual accuracy can be made from structural tests.

## V1.0.0 verification

- Codex CLI project discovery returned the installed skill as enabled. Desktop picker, implicit routing and user-wide installation were not tested.
- On macOS with Python 3.9.6, all 20 offline tests passed. The synthetic ledger requires explicit opt-in.
- A seven-day Chinese briefing covered six events across five sectors. Seven original documents were opened. Manual review scored 90/100. See the rubric in the skill references.
- An isolated test harness replayed concept aliases and trend evidence. The skill provides instructions for persistence and does not include a database engine.
