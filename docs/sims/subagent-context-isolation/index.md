---
title: 子代理上下文隔离模拟
description: 子代理上下文隔离模拟
status: built
library: p5.js
bloom_level: TBD
---

# 子代理上下文隔离模拟



<iframe src="main.html" width="100%" height="522"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 9: 单智能体架构 Agent Architecture](../../chapters/09-agent-architecture/index.md).

```text
Type: microsim
**sim-id:** subagent-context-isolation<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 分析（Analyzing）宽探索子任务对主智能体上下文窗口的消耗，评估（Evaluating）子代理模式在上下文预算上的收益与代价。

**画面与布局：** 画布宽 900px、高 520px，响应式适应窗口缩放。左侧为主智能体上下文窗口（纵向容量条，刻度为 Token 预算），右侧为子代理上下文窗口（派生时出现）。顶部为任务面板："在 20 个文件中搜索目标函数"，每个文件的搜索将产生一段中间输出。

**交互控制：** 两个模式按钮："亲自执行"与"派生子代理"；"单步"按钮推进一次文件搜索；"重置"恢复初始状态。右侧另有"显示/隐藏 Token 计数"开关。

**行为：** "亲自执行"模式下，每次搜索的中间输出逐块堆进主上下文容量条，第 12 次左右容量条触顶变红，显示"窗口耗尽，触发压缩（第 7 章）"；"派生子代理"模式下，右侧出现子代理容量条接收全部中间输出，搜索完成后子代理窗口淡出，主上下文只新增一小块标注"结论：目标在 3 个文件中"。两模式下方的 Token 计数对比同步更新，用户直观看到隔离如何保住主窗口。

**实现要点：** p5.js 绘制容量条与文本块堆叠动画；搜索过程为预置脚本（20 步，每步中间输出长度固定）；子代理窗口的出现与销毁用 300ms 透明度过渡；resize 时重排两个面板。
```

## Related Resources

- [Chapter 9: 单智能体架构 Agent Architecture](../../chapters/09-agent-architecture/index.md)
