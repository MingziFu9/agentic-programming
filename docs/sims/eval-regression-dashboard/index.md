---
title: 评估回归看板
description: 评估回归看板
status: built
library: Chart.js
bloom_level: TBD
---

# 评估回归看板



<iframe src="main.html" width="100%" height="502"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 13: 综合实战项目 Capstone Project](../../chapters/13-capstone-project/index.md).

```text
Type: chart
**sim-id:** eval-regression-dashboard<br/>
**Library:** Chart.js<br/>
**Status:** Specified

**学习目标：** 分析（Analyzing）智能体迭代过程中任务成功率、事实准确率、成本三类指标随版本变更的联动关系，评估（Evaluating）"改提示词""换模型"等变更的真实收益。

**画面与布局：** 画布 880×500，响应式适应窗口缩放。主图为多序列折线图，横轴为版本 v0.1–v1.0，纵轴为百分比；三条序列分别为主题覆盖率、事实准确率、单周成本（成本归一化到百分比刻度）。各版本节点上方标注该版本的变更内容（如 v0.4"重写工具描述"）。图例可点击切换序列显隐。

**交互控制：** 点击图例显示/隐藏对应序列；悬停任一版本节点，浮层显示该版本三项指标值与变更说明；点击节点，下方详情面板展开该版本变更的因果分析（如"v0.4 重写工具描述后覆盖率上升、成本下降——模型减少了误调用"）；"对比模式"开关并排显示 v0.1 与当前版本的雷达对比。

**行为：** 用户可观察到一个关键模式：v0.6"升级旗舰模型"使事实准确率微升但成本显著上升，而 v0.4"重写工具描述"以零成本换来更大收益——直观支撑"上下文与工具工程的收益常大于换模型"的复盘结论。

**实现要点：** Chart.js line 类型；九个版本的指标与变更说明内置为 JSON；成本序列用第二 y 轴或归一化处理；详情面板为 HTML div；resize 时调用 chart.resize()。
```

## Related Resources

- [Chapter 13: 综合实战项目 Capstone Project](../../chapters/13-capstone-project/index.md)
