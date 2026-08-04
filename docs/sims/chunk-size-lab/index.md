---
title: 分块大小对检索结果的影响实验
description: 分块大小对检索结果的影响实验
status: built
library: p5.js
bloom_level: TBD
---

# 分块大小对检索结果的影响实验



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 6: 检索增强生成 Retrieval-Augmented Generation](../../chapters/06-rag/index.md).

```text
Type: microsim
**sim-id:** chunk-size-lab<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）分块策略对给定文档进行切分，分析（Analyzing）不同分块大小对检索命中精度与上下文完整性的影响，并评估（Evaluating）给定知识库的合理块大小。

**画面与布局：** 画布宽 920px、高 540px，响应式适应窗口缩放。左侧为"文档面板"：一篇模拟的差旅制度文档（含标题、段落与一张住宿标准表），按当前块大小用不同底色交替显示切分边界，配色复用学习图谱 13 色中的中性色系。右侧上方为"检索结果面板"：固定查询"北京出差住宿标准"，显示当前切分下被命中的块（高亮边框）及其命中理由；右侧下方为指标条，显示命中块的"语境完整度"与"噪声占比"两个示意评分。

**交互控制：** 底部滑块调整块大小（64–1024 字符连续可调）；"重叠"滑块调整重叠比例（0–30%）；"切换策略"按钮在"定长切分"与"结构感知切分"间切换。点击任一文档块，右侧显示该块的完整内容与它会被嵌入成的向量示意。

**行为：** 拖小块大小时，用户可看到住宿标准表被劈开、命中块只剩数字没有城市，"语境完整度"评分下降；拖大块大小时，命中块混入无关段落，"噪声占比"上升；切换到结构感知切分后，表格整块保留，两个评分同时改善——用户直观理解权衡曲线与结构的价值。

**实现要点：** p5.js 绘制两个面板与滑块；文档与两种切分算法内置（定长切分与按标题切分各约 20 行 JS）；命中逻辑用预计算的关键词命中表模拟，避免真实嵌入计算；窗口 resize 时重排面板与滑块位置。
```

## Related Resources

- [Chapter 6: 检索增强生成 Retrieval-Augmented Generation](../../chapters/06-rag/index.md)
