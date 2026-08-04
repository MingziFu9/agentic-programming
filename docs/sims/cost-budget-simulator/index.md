---
title: 成本燃烧与预算熔断模拟器
description: 成本燃烧与预算熔断模拟器
status: built
library: Chart.js
bloom_level: TBD
---

# 成本燃烧与预算熔断模拟器



<iframe src="main.html" width="100%" height="482"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 12: 安全与运维 Safety & Operations](../../chapters/12-safety-operations/index.md).

```text
Type: chart
**sim-id:** cost-budget-simulator<br/>
**Library:** Chart.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）Token 计量与三级预算机制，分析（Analyzing）失控循环对累计成本曲线的影响以及每会话上限与全局日预算的拦截点。

**画面与布局：** 画布 860×480，响应式适应窗口缩放。主图为累计成本随时间（24 小时）的折线图：正常流量基线一条，叠加"失控循环"事件后的燃烧曲线一条，水平虚线为全局日预算阈值。下方控制面板：三个滑块——每小时会话数、平均每会话 Token 数（千）、自第 8 小时起注入的失控循环强度；一个"启用熔断"开关。成本为教学示意单位，非真实价格。

**交互控制：** 拖动滑块即时重算曲线；悬停曲线任一点显示该时刻的累计成本与会话数；"启用熔断"开关切换后，曲线在触及预算阈值处截断并标注熔断时刻；"重置"恢复默认参数。

**行为：** 未启用熔断时，调大失控强度后曲线在第 8 小时后陡增、穿透预算线并持续爬升；启用熔断后曲线在阈值处走平并标注"已熔断：任务转人工"。两种结局的成本差直观呈现预算熔断的价值。

**实现要点：** Chart.js line 类型；成本按滑块参数的分段函数实时模拟（教学模型，不绑定真实价格）；阈值线与熔断标注用 annotation 插件或自定义绘制；resize 时调用 chart.resize()。
```

## Related Resources

- [Chapter 12: 安全与运维 Safety & Operations](../../chapters/12-safety-operations/index.md)
