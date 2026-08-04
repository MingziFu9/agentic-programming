# Learning Graph Generator Session Log

- **Skill**: learning-graph-generator v0.05
- **Date**: 2026-07-28
- **Textbook**: 智能体编程 Agentic Programming
- **Runner**: Kimi Code CLI（技能定义来自 dmccreary/claude-skills 仓库）

## Input

- `docs/course-description.md`（quality_score: 95，超过 85 阈值，跳过重复评估以节省 token）

## Steps Executed

1. 复制技能脚本到 `docs/learning-graph/`（analyze-graph.py、csv-to-json.py、taxonomy-distribution.py、add-taxonomy.py、learning-graph-schema.json）
2. 生成 200 个概念标签 → `concept-list.md`（英文 Title Case，≤32 字符，覆盖课程描述全部 20 个主题；数据源脚本 `gen-concepts.py` 为唯一事实来源）
3. 生成依赖图 → `learning-graph.csv`（3 列）
4. 运行 analyze-graph.py 首轮校验：发现 2 个孤立节点（12 Non-Determinism、68 JSON Schema）与 4 个连通分量
5. 修复：补充 14 条有教学依据的依赖边（如 Tool Schema→JSON Schema、Function Calling→Output Formatting、KV Cache→Latency），重跑校验通过
6. 设计 13 类概念分类 → `concept-taxonomy.md`，并回写 CSV 第 4 列 TaxonomyID
7. 生成 `taxonomy-names.json`、`color-config.json`（按技能 24 色板顺序）、`metadata.json`
8. 运行 csv-to-json.py → `learning-graph.json`（200 nodes / 235 edges / 13 groups，classifierName 均为可读名称，无 WARN）
9. 运行 taxonomy-distribution.py → `taxonomy-distribution.md`（各类别 4.5%–9.5%，均低于 30%）
10. 由 index-template.md 生成 `index.md`，更新 `mkdocs.yml` 导航

## Tool Versions

- analyze-graph.py（技能包 v0.05 自带）
- csv-to-json.py（技能包 v0.05 自带，v0.04+ 配色逻辑）
- taxonomy-distribution.py（技能包 v0.05 自带）
- Python 3.9.7（Anaconda），全程 PYTHONUTF8=1（工作路径含中文）

## Quality Summary

- 概念总数 200；基础概念 7；平均依赖 1.22；最长依赖链 8
- DAG 无环、无自依赖、0 孤立节点、1 个连通分量
- 终端节点 103（51.5%，高于 40% 参考线——多为专门化概念的自然终点，可接受）
- 分类分布均衡，无超 30% 类别
- **总体质量分：88/100**（扣分点：终端节点比例偏高、平均依赖数偏低，后续可在章节生成阶段按实际引用关系补充跨章边）

## Next Step

运行 `book-chapter-generator` 规划章节结构。运行前建议人工审阅 `concept-list.md` 与 `concept-taxonomy.md`。
