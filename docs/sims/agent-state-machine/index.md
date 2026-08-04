---
title: 智能体状态机交互图
description: 智能体状态机交互图
status: built
library: vis-network
bloom_level: TBD
---

# 智能体状态机交互图



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 9: 单智能体架构 Agent Architecture](../../chapters/09-agent-architecture/index.md).

```text
Type: infographic
**sim-id:** agent-state-machine<br/>
**Library:** vis-network<br/>
**Status:** Specified

**学习目标：** 理解（Understanding）智能体状态机的六个状态与合法转移，应用（Applying）状态机模型判断给定事件序列中哪些转移合法、哪些应被拒斥。

**画面与布局：** 画布宽 880px、高 540px，响应式适应窗口缩放。vis-network 有向图：六个状态节点横向环形排列（RECEIVING、PLANNING、ACTING、WAITING_HUMAN、DONE、FAILED），有向边标注触发事件（如"决定调工具""审批通过""工具返回"）。DONE 与 FAILED 用终态样式（双边框），WAITING_HUMAN 用醒目颜色强调人为介入点。节点配色复用学习图谱 13 色。

**交互控制：** 点击任一状态节点，右侧信息面板显示该状态的职责描述、合法出口列表与一个真实场景（如 WAITING_HUMAN 的场景为"批量删除前挂起等待审批卡片回调"）；点击任一条边，浮层显示触发该转移的事件与典型来源（用户输入 / 模型决策 / 工具回调 / 审批系统）。顶部"演示模式"按钮按一段真实轨迹依次高亮状态转移。

**行为：** 演示模式下，状态节点随轨迹逐个高亮并伴随 300ms 过渡动画，边上同步显示事件标签，用户可以直观看到"审批挂起"如何形成 WAITING_HUMAN 的岔路以及批准后如何回到主循环。

**实现要点：** vis-network 关闭物理布局、使用固定坐标保证构图稳定；转移表内置为 JSON（与正文代码同构）；信息面板为 HTML div 随窗口缩放自适应；演示轨迹为预定义事件序列。
```

## Related Resources

- [Chapter 9: 单智能体架构 Agent Architecture](../../chapters/09-agent-architecture/index.md)
