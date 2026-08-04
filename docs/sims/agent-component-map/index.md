---
title: 智能体组件模型交互图
description: 智能体组件模型交互图
status: built
library: vis-network
bloom_level: TBD
---

# 智能体组件模型交互图



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 1: 智能体基础概念 Agent Foundations](../../chapters/01-agent-foundations/index.md).

```text
Type: infographic
**sim-id:** agent-component-map<br/>
**Library:** vis-network<br/>
**Status:** Specified

**学习目标：** 记忆（Remembering）智能体组件模型的五个组件，理解（Understanding）各组件在 Agent Loop 中的角色与相互的数据流向。

**画面与布局：** 中心节点为"Agent Loop"，五个组件节点环绕分布：Model（顶部）、Tools（右）、Memory（左）、Planning（左上）、Orchestration（底部）。有向边标注数据流，例如 Planning → Model 标注"计划"，Model → Tools 标注"调用"，Tools → Memory 标注"写入结果"。

**交互：** 点击任一组件节点，右侧信息栏显示该组件的一句话定义、对应本书章节号、一个具体例子（如 Tools 的例子为"Web Search Tool"）；悬停边时显示该数据流的说明。提供"高亮数据流"开关，打开后按 Perceive → Plan → Act → Observe 的顺序依次高亮相关边。

**实现要点：** vis-network 物理布局关闭，使用固定坐标保证构图稳定；节点颜色复用本书学习图谱的 13 色分类；信息栏为 HTML div，随窗口缩放自适应。
```

## Related Resources

- [Chapter 1: 智能体基础概念 Agent Foundations](../../chapters/01-agent-foundations/index.md)
