---
title: FAQ Quality Report
description: 《智能体编程 Agentic Programming》FAQ 的质量度量报告——题目规模、布鲁姆分布、答案质量、概念覆盖率与改进建议。
---

# FAQ Quality Report

Generated: 2026-08-01

## Overall Statistics

- **Total Questions:** 47
- **Overall Quality Score:** 90/100
- **Content Completeness Score:** 100/100
- **Concept Coverage:** 62% (123/200 concepts)

## Content Completeness Assessment (Step 1)

| Input | Result | Score |
|-------|--------|-------|
| Course description | 完整（标题/受众/先修/布鲁姆目标齐备，quality_score 95） | 25/25 |
| Learning graph CSV | 200 概念、依赖无环、连通良好 | 25/25 |
| Glossary | 200 条术语（≥100 为 excellent） | 15/15 |
| Total word count | 13 章正文约 5,100 行（远超 10,000 词目标） | 20/20 |
| Concept coverage in chapters | 200/200 概念均有归属章节 | 15/15 |
| **Total** | | **100/100** |

## Category Breakdown

| Category | Questions | 主要 Bloom 层级 | Avg Word Count |
|----------|-----------|----------------|----------------|
| Getting Started | 6 | Remember / Understand | 169 |
| Core Concepts | 13 | Remember / Understand / Apply / Analyze | 216 |
| Technical Details | 11 | Remember / Understand / Apply / Analyze | 232 |
| Common Challenges | 6 | Understand / Apply / Analyze | 240 |
| Best Practices | 7 | Understand / Apply / Analyze / Evaluate | 241 |
| Advanced Topics | 4 | Analyze / Evaluate / Create | 262 |
| **Total** | **47** | | **224** |

## Bloom's Taxonomy Distribution

Actual vs Target（目标为技能规范的全局分布）:

| Level | Actual | Target | Deviation |
|-------|--------|--------|-----------|
| Remember | 23.4% (11) | 20% | +3.4% ✓ |
| Understand | 29.8% (14) | 30% | -0.2% ✓ |
| Apply | 23.4% (11) | 25% | -1.6% ✓ |
| Analyze | 14.9% (7) | 15% | -0.1% ✓ |
| Evaluate | 6.4% (3) | 7% | -0.6% ✓ |
| Create | 2.1% (1) | 3% | -0.9% ✓ |

Total absolute deviation: 6.8%（≤10% 为优秀档）→ Bloom's Score: 25/25

## Answer Quality Analysis

- **Examples:** 19/47 (40%) - Target: 40%+ ✓
- **Links:** 47/47 (100%) - Target: 60%+ ✓（共 57 个链接，全部指向已存在文件）
- **Anchor links:** 0 - 硬性要求：禁止 `#` 锚点 ✓
- **Avg Length:** 224 words - Target: 100-300 ✓（区间 136–286）
- **Complete Answers:** 47/47 (100%) ✓（均可独立阅读，无"仅见某章"式答案）
- **Duplicates:** 0 ✓

Answer Quality Score: 25/25

## Concept Coverage

**Covered (123 concepts):** 见 `faq-chatbot-training.json` 中各题的 `concepts` 字段并集。

**Not Covered (77 concepts):** 详见 [FAQ Coverage Gaps](faq-coverage-gaps.md)。高中心度缺口包括 Agent Architecture、API Integration、Inference、Prompt Templates、Task Decomposition、Agent Runtime、Orchestrator-Workers。

Coverage Score: 20/30（60–69% 档）

## Organization Quality

- Logical categorization: ✓（六类标准分类，与学习进程对齐）
- Progressive difficulty: ✓（入门→核心→细节→挑战→实践→进阶）
- No duplicates: ✓（脚本校验无重复/近重复问题）
- Clear questions: ✓（均为具体、可搜索的问句，以问号结尾）

Organization Score: 20/20

## Overall Quality Score: 90/100

- Coverage: 20/30
- Bloom's Distribution: 25/25
- Answer Quality: 25/25
- Organization: 20/20

## Validation Results（脚本校验）

由 `docs/learning-graph/gen-faq-json.py` 执行，全部通过：

- frontmatter 含 title 与 description ✓
- 六分类结构、47 题与元数据一致 ✓
- 零锚点链接；57 个相对链接目标文件全部存在 ✓
- 列表/表格前空行检查通过 ✓
- 无 TODO/TBD/占位符残留 ✓
- 元数据中的概念全部存在于学习图谱（123/200 命中） ✓

## Recommendations

### High Priority

1. 为高中心度缺口概念补充题目：Agent Architecture（6 个依赖者）、API Integration（3）、Inference、Prompt Templates、Task Decomposition、Agent Runtime、Orchestrator-Workers（各 2）
2. 将题目数从 47 扩充至 60+，可把概念覆盖率提升到 70% 以上

### Medium Priority

1. 为 Remember 层级略高的分布（+3.4%）补充 1–2 道 Apply/Create 题
2. 为中优先级缺口（Environment、Session State、State Machine、Task Success Rate、Token Cost Analysis 等 12 个概念）补充题目

### Low Priority

1. 58 个叶子概念可在后续版本随章节习题一并覆盖
2. 定期用读者真实提问回填 Getting Started 分类

## Suggested Additional Questions

基于缺口分析，下一批可补充：

1. "智能体运行时（Agent Runtime）和 Agent Loop 是什么关系？"（Core Concepts，对应 Agent Runtime / Agent Architecture）
2. "把内部 API 包装成工具时应遵循哪些原则？"（Best Practices，对应 API Integration）
3. "推理（Inference）的三个工程事实是什么？"（Technical Details，对应 Inference）
4. "任务分解的产出需要满足哪三条硬标准？"（Core Concepts，对应 Task Decomposition）
5. "编排-工作者模式（Orchestrator-Workers）的单点风险如何缓解？"（Technical Details，对应 Orchestrator-Workers）
6. "提示词模板（Prompt Templates）为什么要纳入版本管理？"（Technical Details，对应 Prompt Templates）
7. "任务成功率（Task Success Rate）的判定口径为什么要冻结？"（Technical Details，对应 Task Success Rate）
8. "Token 成本热点通常藏在系统的哪个环节？"（Common Challenges，对应 Token Cost Analysis）
9. "会话状态（Session State）和对话历史有什么区别？"（Technical Details，对应 Session State / Environment 相邻主题）
10. "部署清单（Deployment Checklist）里为什么必须写退出条件？"（Best Practices，对应 Deployment Checklist）
