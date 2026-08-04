---
title: 智能体循环交互模拟
description: 智能体循环交互模拟
status: built
library: p5.js
bloom_level: TBD
---

# 智能体循环交互模拟



<iframe src="main.html" width="100%" height="502"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 1: 智能体基础概念 Agent Foundations](../../chapters/01-agent-foundations/index.md).

```text
Type: microsim
**sim-id:** agent-loop-simulator<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 通过单步执行一个简化的智能体循环，理解（Understanding）感知、规划、行动、观察四个阶段如何交替推进，并分析（Analyzing）观察结果如何改变后续决策。

**画面与布局：** 画布宽 900px、高 500px，响应式适应窗口缩放。左侧为"环境"面板：一个模拟的文件系统，内含若干文件，其中一个文件藏有目标信息（每局随机位置）。右侧为"智能体"面板，显示四个阶段指示灯（Perceive → Plan → Act → Observe，循环排列成环形）与历史记录滚动区。

**交互控制：** "单步执行"按钮推进一个阶段；"自动播放"按钮以每秒一步的速度连续推进；"重置"按钮开始新一局。用户可通过下拉框切换智能体策略：随机搜索 vs 基于历史排除已查目录。

**行为：** 当策略为"随机搜索"时，智能体平均需要更多步数才能找到目标文件；切换为"基于历史排除"后，历史记录会高亮被利用的条目，用户可以直观看到"观察写入记忆"如何剪掉了重复劳动。找到目标文件后环形指示灯全部变为绿色并显示所用步数。

**实现要点：** p5.js 绘制环形阶段指示器与两个面板；历史记录用滚动文本区实现；resize 事件触发画布重排；所有阶段切换伴有颜色过渡动画（300ms）。
```

## Related Resources

- [Chapter 1: 智能体基础概念 Agent Foundations](../../chapters/01-agent-foundations/index.md)
