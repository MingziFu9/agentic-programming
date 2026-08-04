---
title: Book Metrics
description: 全书内容与配套材料的量化指标
---

# Book Metrics

**统计日期**：2026-07-30 · **教材**：《智能体编程 Agentic Programming》

## Book Composition（内容构成）

| 指标 | 数量 |
|------|------|
| 章节数（Chapters） | 13 |
| 正文字数（CJK 字符） | 115,080 |
| 学习图谱概念（Concepts） | 200 |
| 概念依赖边（Edges） | 235 |
| 概念分类（Taxonomy） | 13 |
| 交互元素规格（MicroSim Specs） | 34 |

## Student-Facing Content（学习者配套）

| 指标 | 数量 |
|------|------|
| 术语表条目（Glossary Terms） | 200 |
| FAQ 问题（FAQ Questions） | 47 |
| 章节测验题（Quiz Questions） | 130（每章 10 题） |
| 章节参考文献（Annotated References） | 130（每章 10 条） |

## 等效页数

按中文技术图书每页约 800 字估算，正文 115,080 字 ≈ **144 页**（不含测验、术语表与 FAQ）。

## 开发阶段

- [x] 项目脚手架（init-textbook）
- [x] 课程描述（质量分 95/100）
- [x] 学习图谱（200 概念 DAG，质量分 88/100，零孤立节点）
- [x] 章节结构与内容（13 章，均 ≥8000 CJK 字）
- [x] 配套内容（术语表 / FAQ / 测验 / 参考文献）
- [ ] 交互元素实现（34 个规格待 microsim-generator 实现）
- [ ] 封面图与吉祥物（可选）
- [ ] 部署发布（mkdocs gh-deploy）
