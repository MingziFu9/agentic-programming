---
title: Lost-in-the-Middle U 形曲线实验
description: Lost-in-the-Middle U 形曲线实验
status: built
library: Chart.js
bloom_level: TBD
---

# Lost-in-the-Middle U 形曲线实验



<iframe src="main.html" width="100%" height="522"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 7: 上下文工程 Context Engineering](../../chapters/07-context-engineering/index.md).

```text
Type: chart
**sim-id:** lost-in-the-middle-curve<br/>
**Library:** Chart.js<br/>
**Status:** Specified

**学习目标：** 理解（Understanding）中间迷失效应的 U 形分布，分析（Analyzing）关键信息位置对模型利用率的影响，评估（Evaluating）给定上下文布局中关键约束的摆放位置。

**画面与布局：** 画布宽 880px、高 520px，响应式适应窗口缩放。上方为 Chart.js 折线图：横轴为"关键信息在上下文中的相对位置（0%–100%）"，纵轴为"回忆率示意值"，曲线呈 U 形，颜色复用学习图谱 13 色中的强调色。下方为一条横向的"上下文条"，用色块标出系统提示词、历史、检索结果、当前输入四个区段。

**交互控制：** "上下文总长度"滑块（4k–128k Token）切换三条预置曲线（短/中/长上下文），展示凹陷随长度加深；在上下文条上点击或拖动一枚"关键约束"标记，折线图上同步高亮该位置对应的回忆率读数；"复述约束"开关在上下文条末尾增加一份约束副本，显示两端高回忆率如何被同时利用。

**行为：** 拖动标记到中段时读数明显下探；打开"复述约束"开关后，末尾出现第二个高读数点——用户直观理解"末尾复述"这一缓解手段的原理。

**实现要点：** Chart.js line 类型，三条 U 形曲线数据内置为 JSON（教学示意值，非测量数据）；上下文条用 Canvas 绘制并与图表联动；滑块与开关事件在 200ms 内完成重绘；resize 时调用 chart.resize() 并重排上下文条。
```

## Related Resources

- [Chapter 7: 上下文工程 Context Engineering](../../chapters/07-context-engineering/index.md)
