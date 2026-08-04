---
title: 规划模式选型决策树
description: 规划模式选型决策树
status: built
library: Mermaid
bloom_level: TBD
---

# 规划模式选型决策树



<iframe src="main.html" width="100%" height="562"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 4: 推理与规划 Reasoning & Planning](../../chapters/04-reasoning-planning/index.md).

```text
Type: workflow-diagram
**sim-id:** planning-mode-picker<br/>
**Library:** Mermaid<br/>
**Status:** Specified

**学习目标：** 评估（Evaluating）给定任务的特征（环境动态性、解空间可评估性、校验信号、推理密度），并应用（Applying）选型规则得出合适的规划模式组合。

**画面与布局：** 画布宽 860px、高 560px，响应式适应窗口缩放。主体为 Mermaid 流程图：起点"描述你的任务"分出四个判断节点（环境动态性高？→ 解空间大且中间态可评估？→ 有无接地校验信号？→ 失败多为推理深度不足？），各分支终点为推荐的模式组合卡片，节点配色呼应学习图谱 13 色。右侧（窄屏时为下方）为说明面板，初始显示阅读方法。

**交互控制：** 每个判断节点可点击"是/否"按钮推进路径，已走路径高亮为绿色；点击任一终点卡片，说明面板显示该模式组合的一句话理由、开销等级与本章对应小节号；"重置"清空路径重新开始。悬停任一判断节点，浮层显示该判断依据的具体含义与示例任务。

**行为：** 沿"高动态环境→是"路径，终点推荐"ReAct 短视界+熔断"；沿"静态结构化→解空间可评估→是"路径，终点追加"关键点微型 ToT"。四条主路径覆盖上表全部组合，用户通过亲手走路径把选型规则内化为决策流程。

**实现要点：** 用 Mermaid flowchart 定义节点与分支，外层容器接管点击事件实现路径高亮；路径与推荐文案内置为 JSON 映射；说明面板为 HTML div，随窗口缩放自适应；悬停浮层用自定义 tooltip 实现。
```

## Related Resources

- [Chapter 4: 推理与规划 Reasoning & Planning](../../chapters/04-reasoning-planning/index.md)
