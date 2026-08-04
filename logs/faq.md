# FAQ Generator Session Log

Date: 2026-08-01
Skill: faq-generator（.kimi-code/skills/faq-generator/SKILL.md）
Executor: kimi-code subagent

## Inputs Read

- `docs/course-description.md`（quality_score 95，受众/先修/布鲁姆目标齐备）
- `docs/learning-graph/concept-list.md`（200 concepts）
- `docs/learning-graph/learning-graph.csv`（依赖关系，用于中心度计算）
- `docs/glossary.md`（200 条术语，ISO 11179 定义）
- `docs/chapters/01..13/index.md`（13 章全文，合计约 5,100 行）
- `.kimi-code/skills/faq-generator/references/faq-template.md`
- `docs/about.md`、`docs/chapters/index.md`、`docs/index.md`、`mkdocs.yml`（只读，未修改）

## Content Completeness Score: 100/100

课程描述 25/25、学习图谱 25/25、术语表 15/15、词数 20/20、章节概念覆盖 15/15。
分数 ≥60，无需用户干预，直接生成。

## Design Decisions

- **题目规模：** 47 题（技能规范成功标准要求 ≥40，任务要求 ≥30；按规范六分类比例缩减后取 47）
- **分类结构（规范六类）：** Getting Started 6 / Core Concepts 13 / Technical Details 11 / Common Challenges 6 / Best Practices 7 / Advanced Topics 4
- **布鲁姆分布：** Remember 11 / Understand 14 / Apply 11 / Analyze 7 / Evaluate 3 / Create 1（与目标 20/30/25/15/7/3 的总绝对偏差 6.8%，≤10% 优秀档）
- **章节覆盖：** 13 章全部至少被 2 道题引用
- **链接策略：** 源相对路径（如 `chapters/06-rag/index.md`），与 `docs/index.md` 既有约定一致，MkDocs 可校验、零锚点。任务示例中的 `../chapters/...` 写法从 `docs/faq.md` 无法解析到 `docs/chapters/...`（会解析到仓库根目录外），故未采用——此偏差已向主代理报告
- **写作风格：** 中文正文 + 英文术语、"你"称呼、工程师口吻、无 emoji、数字均引自章节原文（教学示意口径）

## Outputs

| File | Size | Content |
|------|------|---------|
| `docs/faq.md` | ~43 KB | 47 题 FAQ，六分类，frontmatter 含 title/description |
| `docs/learning-graph/faq-chatbot-training.json` | ~70 KB | 47 条 RAG 训练记录（id/category/bloom/difficulty/concepts/keywords/source_links/has_example/word_count） |
| `docs/learning-graph/faq-quality-report.md` | ~6 KB | 质量报告，总分 90/100 |
| `docs/learning-graph/faq-coverage-gaps.md` | ~5 KB | 77 个未覆盖概念按中心度分级（7 高 / 12 中 / 58 低） |
| `docs/learning-graph/gen-faq-json.py` | ~21 KB | 生成+校验脚本（仓库惯例：生成脚本存放于 docs/learning-graph/） |

## Validation (gen-faq-json.py, exit 0)

- 47 题、六分类、frontmatter 齐备 ✓
- 零锚点链接；57 个相对链接目标文件全部存在 ✓
- 无 TODO/TBD/占位符 ✓；列表/表格前空行 ✓
- 示例率 19/47 (40%) ✓；链接率 47/47 (100%) ✓；平均长度 224 词（136–286）✓
- 概念覆盖 123/200 (62%) ✓（≥60% 达标线）

## Issues Encountered

1. **解析器分类漂移 bug（已修复）：** `parse_faq` 延迟追加题目时使用了已被下一个 H2 更新的分类变量，导致每个分类的最后一题被归入下一分类（Getting Started 6→5、Advanced Topics 4→5）。修复为在看到 H3 时即刻捕获分类，重新生成后分类计数正确。
2. **示例率初测 30%（已修复）：** 初版 14/47 含示例，低于 40% 目标；为 5 道题补充章节中的真实案例（华东区销售查询、编造错误码、审批挂起、打地鼠事故、写手-审稿人契约），复测 19/47。
3. **单词条超 300 词（已修复）：** faq-020 补示例后 304 词，精简四步描述与示例后回落至 100–300 区间。

## Not Done / Follow-ups

- `mkdocs.yml` 导航未更新（按任务约束由主代理统一处理）：需将 `faq.md` 加入 nav（建议靠近 Glossary），质量报告与缺口报告可挂到 `Learning Graph:` 下
- 未运行 `mkdocs build`（按任务约束）
- 后续可按 `faq-coverage-gaps.md` 的建议扩充题目至 60+，将覆盖率提升至 70%+
