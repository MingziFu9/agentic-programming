---
title: 工作流模式拼装沙盒
description: 工作流模式拼装沙盒
status: built
library: p5.js
bloom_level: TBD
---

# 工作流模式拼装沙盒



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 10: 多智能体与工作流 Multi-Agent & Workflows](../../chapters/10-multi-agent-workflows/index.md).

```text
Type: microsim
**sim-id:** workflow-pattern-playground<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）路由、顺序流水线、并行化、评估-优化器四种模式拼装任务流程，并分析（Analyzing）不同组合对总延迟与输出质量的影响。

**画面与布局：** 画布宽 960px、高 540px，响应式适应窗口缩放。左侧面板为"构件库"：四个可拖入的构件（Router、Pipeline 步骤、Parallel 分支、Evaluator 循环），配色复用学习图谱 13 色中的四色。中部为"编排画布"，构件以节点形式排布并用有向边连接。右侧面板实时显示两条指标曲线：模拟总延迟与模拟质量分。

**交互控制：** 点击构件库中的构件将其追加到画布末尾；点击画布上的节点可在弹出层中编辑参数（如并行分支数、评估循环上限）；"运行模拟"按钮按当前拓扑播放一次执行动画；"预设场景"下拉框可一键加载"周报系统""客服分流"两个示例拓扑。

**行为：** 运行时节点依次亮起，并行分支同时亮起，评估-优化器循环以回环箭头动画呈现迭代；右侧指标曲线随拓扑变化实时更新——用户能直观看到"把串行收集改成并行后延迟骤降"以及"评估循环超过 3 次后质量分不再提升"两种效应。

**实现要点：** 拓扑用邻接表存储，延迟与质量用预设的每构件参数累加模拟（教学示意数值，非真实测量）；动画用帧计数器驱动；resize 时按比例重排三个面板。
```

## Related Resources

- [Chapter 10: 多智能体与工作流 Multi-Agent & Workflows](../../chapters/10-multi-agent-workflows/index.md)
