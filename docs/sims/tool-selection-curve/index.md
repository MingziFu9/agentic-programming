---
title: 工具数量与选择准确率的关系
description: 工具数量与选择准确率的关系
status: built
library: Chart.js
bloom_level: TBD
---

# 工具数量与选择准确率的关系



<iframe src="main.html" width="100%" height="502"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 5: 工具使用与 MCP Tool Use & MCP](../../chapters/05-tool-use-mcp/index.md).

```text
Type: chart
**sim-id:** tool-selection-curve<br/>
**Library:** Chart.js<br/>
**Status:** Specified

**学习目标：** 分析（Analyzing）工具数量与描述区分度对工具选择成功率的影响，评估（Evaluating）动态加载工具子集这一工程对策的收益。

**画面与布局：** 画布宽 820px、高 500px，响应式适应窗口缩放。主区域为 Chart.js 折线图：横轴为可用工具数量（2–60），纵轴为工具选择成功率（教学示意曲线，非实测数据，已在图上明确标注）；两条曲线分别对应"描述清晰、互不重叠"与"描述含糊、功能重叠"两种工具集，配色呼应学习图谱 13 色。右侧面板显示当前参数下的读数与一句解读。

**交互控制：** 滑块一调节"任务域内相关工具占比"（模拟动态加载子集的效果，曲线整体右移）；滑块二切换描述质量档位（切换曲线）；悬停曲线上任一点，浮层显示该点的工具数与成功率读数；"对比"开关同时显示两个档位的曲线。

**行为：** 用户拖动"相关工具占比"滑块时，可以看到同样的总工具数下，成功率衰减被显著推迟——把"按域裁剪工具集"从口号变成可视化的收益；两条曲线之间的落差则直观呈现 description 质量的价值。

**实现要点：** 曲线用单调递减的示意函数生成（成功率随工具数对数衰减，描述质量与相关占比作为参数），页面上明确标注"教学示意，非实测数据"；Chart.js line 类型，开启 tooltip 与图例点击；窗口 resize 时调用 chart.resize()。
```

## Related Resources

- [Chapter 5: 工具使用与 MCP Tool Use & MCP](../../chapters/05-tool-use-mcp/index.md)
