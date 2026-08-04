---
title: 多智能体编排拓扑对照图
description: 多智能体编排拓扑对照图
status: built
library: vis-network
bloom_level: TBD
---

# 多智能体编排拓扑对照图



<iframe src="main.html" width="100%" height="562"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 10: 多智能体与工作流 Multi-Agent & Workflows](../../chapters/10-multi-agent-workflows/index.md).

```text
Type: infographic
**sim-id:** multi-agent-topology-map<br/>
**Library:** vis-network<br/>
**Status:** Specified

**学习目标：** 理解（Understanding）编排-工作者、监督者、层级团队、对等网络、黑板架构五种拓扑的控制权分布，并分析（Analyzing）各架构的单点故障风险与协调开销。

**画面与布局：** 画布宽 920px、高 560px，响应式适应窗口缩放。顶部为五个架构切换按钮；中部为 vis-network 拓扑图，节点为智能体（编排者/监督者用深色，工作者用浅色），有向边为指令流，虚线边为结果回流；右侧为信息面板。

**交互控制：** 点击切换按钮更换拓扑，节点与边以 300ms 动画重排；点击任一节点，信息面板显示该角色在架构中的职责与故障影响（"若此节点宕机……"）；悬停边时显示该信息流向的说明；"播放一次任务"按钮按拓扑动画演示一次任务从分解到汇总的完整信息流。

**行为：** 切换到对等网络时，用户能看到边数明显多于其他架构，直观理解协调开销的平方增长；点击编排者节点时面板强调其单点故障属性，与表格结论形成互证。

**实现要点：** 五种拓扑内置为五组节点-边 JSON；vis-network 关闭物理模拟、使用固定坐标；信息面板为 HTML div；窗口 resize 时调用 network.redraw()。
```

## Related Resources

- [Chapter 10: 多智能体与工作流 Multi-Agent & Workflows](../../chapters/10-multi-agent-workflows/index.md)
