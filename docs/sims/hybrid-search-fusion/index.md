---
title: 混合检索与 RRF 融合可视化
description: 混合检索与 RRF 融合可视化
status: built
library: Chart.js
bloom_level: TBD
---

# 混合检索与 RRF 融合可视化



<iframe src="main.html" width="100%" height="522"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 6: 检索增强生成 Retrieval-Augmented Generation](../../chapters/06-rag/index.md).

```text
Type: chart
**sim-id:** hybrid-search-fusion<br/>
**Library:** Chart.js<br/>
**Status:** Specified

**学习目标：** 理解（Understanding）向量检索与关键词检索的互补性，应用（Applying）RRF 公式手算融合排名，分析（Analyzing）平滑常数 k 与两路权重对最终结果的影响。

**画面与布局：** 画布宽 900px、高 520px，响应式适应窗口缩放。上方三根横向条形图面板并排：左为"向量路排名"、中为"关键词路排名"、右为"RRF 融合结果"，六根条分别对应六个模拟文档（含错误码文档、政策文档等），颜色复用学习图谱 13 色。每根条悬停显示该文档在对应列表中的名次与得分贡献。

**交互控制：** "k 值"滑块（10–100）实时重算 RRF；"路权重"滑块调整两路的加权比例；点击任一文档名，三个面板同步高亮该文档的位置变化，右侧浮层展示它的得分计算过程（每路的 1/(k+r) 逐项列出）。

**行为：** 用户拖动 k 值时观察排名何时发生翻转；点击"错误码文档"可以看到它在关键词路第 1、向量路第 4，融合后通常仍居首位——直观理解"字面精确"与"语义相关"如何互补。

**实现要点：** Chart.js horizontal bar；六个文档的两路排名与说明文字内置为 JSON；k 与权重变化时在 requestAnimationFrame 内重算并 chart.update()；resize 时调用 chart.resize()。
```

## Related Resources

- [Chapter 6: 检索增强生成 Retrieval-Augmented Generation](../../chapters/06-rag/index.md)
