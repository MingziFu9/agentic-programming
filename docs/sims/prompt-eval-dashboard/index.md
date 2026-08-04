---
title: 提示词版本对比评估仪表盘
description: 提示词版本对比评估仪表盘
status: built
library: Chart.js
bloom_level: TBD
---

# 提示词版本对比评估仪表盘



<iframe src="main.html" width="100%" height="562"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 3: 提示词工程 Prompt Engineering](../../chapters/03-prompt-engineering/index.md).

```text
Type: chart
**sim-id:** prompt-eval-dashboard<br/>
**Library:** Chart.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）提示词评估闭环解读版本对比数据，并评估（Evaluating）"总分上升但硬案例退化"的变更是否应当上线。

**画面与布局：** 画布宽 900px、高 560px，响应式适应窗口缩放。左上为 Chart.js 分组柱状图：X 轴为 8 条黄金样例（含 2 条标记为"硬案例"），Y 轴为得分，v1 与 v2 各一组柱子，颜色复用学习图谱 13 色中的两色。右上为汇总面板：两版本的总分、格式合规率、硬案例通过率三个指标并排对比。下方为详情区。

**交互控制：** 点击柱状图中任一样例，详情区显示该样例的输入、两个版本各自的输出与评分理由；点击图例可隐藏/显示某一版本；汇总面板的"硬案例"指标卡可点击，点击后柱状图高亮两条硬案例、淡化其余样例。

**行为：** 内置数据设计为一个经典局面：v2 总分高于 v1，但两条硬案例中有一条从对变错。用户先被总分吸引，点击硬案例指标卡后发现退化，再在详情区看到 v2 在硬案例上的具体错误输出——完整经历一次"数据驱动的上线决策"。

**实现要点：** 8 条样例的输入、两版本输出与评分理由内置为 JSON；柱状图用 Chart.js Bar 类型，点击事件通过 getElementsAtEventForMode 获取样例索引；汇总指标由内置数据即时计算；resize 时调用 chart.resize()。
```

## Related Resources

- [Chapter 3: 提示词工程 Prompt Engineering](../../chapters/03-prompt-engineering/index.md)
