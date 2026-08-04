---
title: ReAct 循环轨迹回放器
description: ReAct 循环轨迹回放器
status: built
library: p5.js
bloom_level: TBD
---

# ReAct 循环轨迹回放器



<iframe src="main.html" width="100%" height="522"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 4: 推理与规划 Reasoning & Planning](../../chapters/04-reasoning-planning/index.md).

```text
Type: microsim
**sim-id:** react-trace-explorer<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）思考-行动-观察三元组模型逐拍解读 ReAct 执行轨迹，并分析（Analyzing）观察结果如何改变下一轮思考的内容。

**画面与布局：** 画布宽 920px、高 520px，响应式适应窗口缩放。顶部为三元组环形指示器（Thought → Action → Observation，首尾相接），当前所处阶段高亮并放大。中部左侧为"上下文面板"，显示截至当前轮次模型可见的全部历史；右侧为"环境面板"，显示模拟数据库中的真实数据（仅当发生查询时才被揭示）。底部为轨迹滚动区。

**交互控制：** "下一拍"按钮推进一个阶段（Thought→Action→Observation 循环）；"自动播放"以每拍 800ms 连续推进；"重置"回到起点。悬停任一轮次的 Thought 气泡，浮层显示该思考引用了此前哪几条 Observation（用连线标出）。提供"隐藏 Thought"开关，用于演示不显式记录思考时轨迹可读性的损失。

**行为：** 推进到 Action 拍时，环境面板中对应数据行闪烁后被"取回"到上下文面板；推进到 Thought 拍时，新思考气泡从已揭示的 Observation 处生长出连线。用户直观看到：每一轮思考的内容都由上一轮观察决定——没有观察，思考无从落地。

**实现要点：** 轨迹数据内置为 JSON 数组（每拍含阶段、文本、引用的历史条目 id）；环形指示器用 p5.js 弧线与三角形箭头绘制；连线用贝塞尔曲线；阶段切换伴随 250ms 颜色过渡；resize 时重排三面板。
```

## Related Resources

- [Chapter 4: 推理与规划 Reasoning & Planning](../../chapters/04-reasoning-planning/index.md)
