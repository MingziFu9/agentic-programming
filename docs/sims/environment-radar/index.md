---
title: 三种任务环境的属性雷达图
description: 三种任务环境的属性雷达图
status: built
library: Chart.js
bloom_level: TBD
---

# 三种任务环境的属性雷达图



<iframe src="main.html" width="100%" height="522"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 1: 智能体基础概念 Agent Foundations](../../chapters/01-agent-foundations/index.md).

```text
Type: chart
**sim-id:** environment-radar<br/>
**Library:** Chart.js<br/>
**Status:** Specified

**学习目标：** 分析（Analyzing）代码仓库、股票交易、客服工单三类任务环境在可观测性、动态性、动作确定性上的差异，并评估（Evaluating）环境属性对智能体设计的约束。

**画面与布局：** 画布宽 800px、高 520px，响应式适应窗口缩放。左侧为 Chart.js 雷达图，三个轴分别为"可观测性""动态性""动作确定性"，刻度 1–5（教学示意评分，非测量数据）；三条数据序列分别对应三种环境，颜色复用学习图谱 13 色中的三色。右侧为说明面板，初始显示图例与阅读方法。

**交互控制：** 顶部三个切换按钮（代码仓库 / 股票交易 / 客服工单），点击后高亮对应序列、淡化其余两条，并在右侧面板显示该环境各维度的评分理由；"全部显示"按钮恢复三序列对比。悬停雷达图任一顶点，浮层显示该环境在该维度上的得分与一句话解释。

**行为：** 切换场景时雷达图以 300ms 动画过渡，用户可以直观看到"股票交易"的动态性顶点明显外凸、而"代码仓库"的确定性顶点外凸，从而把环境画像与设计约束建立起视觉关联。

**实现要点：** Chart.js Radar 类型；评分数据内置为三个 JSON 对象，每个维度附带 rationale 字段供面板与 tooltip 使用；保留图例点击的默认行为，用于临时隐藏序列；窗口 resize 时调用 chart.resize()。
```

## Related Resources

- [Chapter 1: 智能体基础概念 Agent Foundations](../../chapters/01-agent-foundations/index.md)
