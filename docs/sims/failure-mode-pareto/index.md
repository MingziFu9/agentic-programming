---
title: 失败模式帕累托分析图
description: 失败模式帕累托分析图
status: built
library: Chart.js
bloom_level: TBD
---

# 失败模式帕累托分析图



<iframe src="main.html" width="100%" height="522"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 11: 评估与可观测性 Evaluation & Observability](../../chapters/11-evaluation-observability/index.md).

```text
Type: chart
**sim-id:** failure-mode-pareto<br/>
**Library:** Chart.js<br/>
**Status:** Specified

**学习目标：** 分析（Analyzing）一组智能体失败案例的类别分布，应用（Applying）帕累托原则定位修复优先级，并评估（Evaluating）修复迭代后主因的漂移。

**画面与布局：** 画布宽 860px、高 520px，响应式适应窗口缩放。主图为柱状图（各类别失败频次，按降序排列）叠加累计百分比折线，80% 处画一条参考虚线；类别配色复用学习图谱 13 色。顶部为"第 1 轮 / 第 2 轮 / 第 3 轮"三个迭代切换按钮；右侧为洞察面板。

**交互控制：** 点击切换按钮更换迭代数据，柱形以 300ms 动画重排；悬停任一柱子显示该类别的典型失败案例摘要；点击柱子时洞察面板展开该类别的修复方向（对应正文分类表）。

**行为：** 用户可直观看到第 1 轮中"工具失败"独占过半，第 2 轮其频次下降而"检索/上下文失败"成为新主因——理解质量迭代是主因不断漂移的过程。

**实现要点：** 三轮数据内置为 JSON（教学示意数据，非真实测量）；累计百分比在前端计算；Chart.js 双轴（柱左轴、折线右轴）；resize 时调用 chart.resize()。
```

## Related Resources

- [Chapter 11: 评估与可观测性 Evaluation & Observability](../../chapters/11-evaluation-observability/index.md)
