# 医疗产业学习 Skill

**不是新闻聚合，而是通过每周真实事件建立医疗产业认知。**

作者：Alex Bai · MIT 许可证。

**V1.0.0 正式版** · [下载独立 Skill](https://github.com/alexbai886-star/healthcare-industry-learning/releases/download/v1.0.0/healthcare-industry-learning-v1.0.0.zip) · [更新记录](CHANGELOG.md) · [English README](README.md)

## 适合谁
医疗行业从业者、医药器械及医疗服务管理者、跨行业学习者、研究人员和内容创作者。无需医学专业背景；不是临床诊疗或投资建议工具。

## 如何使用
解压项目，在目标 Codex 项目根目录执行：
```bash
mkdir -p .agents/skills
cp -R skills/healthcare-industry-learning .agents/skills/
```
独立 Skill ZIP 解压后直接将完整文件夹放在 `.agents/skills/`。跨项目可用 `~/.agents/skills/`。已有同名技能不要直接覆盖。Windows PowerShell 用 `New-Item -ItemType Directory -Force .agents/skills` 和 `Copy-Item -Recurse skills/healthcare-industry-learning .agents/skills/`。不同 Codex 客户端如存在差异，以[官方安装说明](https://developers.openai.com/api/reference/cli)为准。

在 Codex 输入：
> 使用 $healthcare-industry-learning，整理最近7个完整自然日的医疗产业学习周报，兼顾中国与国际动态，优先政策监管、创新药、器械、医疗服务和企业资本。严格核对权威来源，输出中文，提出知识库增量建议。

其他示例：
- 使用此 Skill，解释本周三条医疗器械事件在产业链哪一层，分别涉及哪些利益相关方。
- 使用此 Skill，复盘最近四周医疗支付趋势，找支持证据与反例。
- 使用此 Skill，读取我提供的概念词典，先对新增术语去重并提交更新提案，不直接覆盖原文件。

## 每期输出
1. 5–8 条独立且可核实的当周重大事件；核验不足宁少勿滥。
2. 事实 → 产业意义 → 价值链 → 受影响者 → 长期趋势 → 术语 → 来源。
3. 1–2 个核心判断、知识增量候选和主动回忆问题。
4. 日期与事实核验限制、分领域搜索覆盖说明。

## 持续学习
随包提供产业地图、A–F 六类公共种子概念和 8 个趋势观察主题（T02 为候选），可逐周积累。并未包含作者过往完整66词条库、历史周报或任何内部公司资料。授权提供个人工作目录后，可在其中保存 Markdown 周报、证据 JSON、概念词典、趋势证据和变更提案；不要修改安装目录作为个人数据库。详见 [使用与运行](docs/USAGE.md)。

不需要额外平台账号来阅读模板；实时新闻必须依赖可用搜索和源文档。可选检查工具使用 Python 3.9+ 和时区数据。Skill 本身不会定时运行、自动联网、写入 GitHub 或公开你的资料。定时执行须由使用者另行配置和授权。
