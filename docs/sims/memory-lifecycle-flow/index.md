---
title: 记忆生命周期流转图
description: 记忆生命周期流转图
status: built
library: Mermaid
bloom_level: TBD
---

# 记忆生命周期流转图



<iframe src="main.html" width="100%" height="562"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 8: 记忆系统 Memory Systems](../../chapters/08-memory-systems/index.md).

```text
Type: workflow-diagram
**sim-id:** memory-lifecycle-flow<br/>
**Library:** Mermaid<br/>
**Status:** Specified

**学习目标：** 理解（Understanding）记忆写入、检索、巩固、遗忘四个环节的数据流向与触发时机，并分析（Analyzing）各环节策略失误对智能体行为的连锁影响。

**画面与布局：** 画布自适应窗口宽度，高度约 560px，响应式重排。Mermaid 流程图：左侧节点"Agent Loop（每轮决策）"，向右两条边分别连到"检索（决策前注入上下文）"与"短期记忆/会话状态"；下方"会话结束"触发"巩固"节点，巩固与"长期记忆（Memory Store）"之间双向边标注"写入 / 比对"；长期记忆向右连"遗忘"节点，标注四种触发（TTL / 衰减 / LRU / 显式删除）。节点配色复用学习图谱 13 色。

**交互控制：** 点击任一节点，右侧信息面板显示该环节的一句话定义、常用机制、典型反模式与对应本章节小节号；悬停任一条边，浮层显示该数据流携带的内容（如"候选记忆条目（原子化、带重要性）"）。顶部提供"高亮数据流"开关，按一次完整生命周期（检索→决策→写回→巩固→遗忘）依次高亮相关边。

**行为：** 点击节点时该节点描边加粗并伴随 200ms 高亮动画；信息面板内容即时切换。用户沿着高亮数据流走一遍，能把四个环节串成一条完整的信息生命周期，而不是四个孤立的名词。

**实现要点：** Mermaid flowchart TD 布局；节点点击通过 mermaid 的 click 回调或外层事件委托实现；信息面板为 HTML div，随窗口缩放自适应；高亮动画用 CSS class 切换实现。
```

## Related Resources

- [Chapter 8: 记忆系统 Memory Systems](../../chapters/08-memory-systems/index.md)
