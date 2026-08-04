---
title: 执行轨迹瀑布图查看器
description: 执行轨迹瀑布图查看器
status: built
library: p5.js
bloom_level: TBD
---

# 执行轨迹瀑布图查看器



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 11: 评估与可观测性 Evaluation & Observability](../../chapters/11-evaluation-observability/index.md).

```text
Type: microsim
**sim-id:** trace-waterfall-viewer<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 理解（Understanding）Trace 与 Span 的树状结构，应用（Applying）瀑布图定位执行瓶颈与失败环节。

**画面与布局：** 画布宽 960px、高 540px，响应式适应窗口缩放。主区为横向瀑布图：每行一个 Span，横向条形表示起止时间，按缩进体现父子嵌套；LLM Span、Tool Span、Retriever Span 用学习图谱 13 色中的三色区分，含错误的 Span 标红。顶部为脚本选择（"成功任务"与"工具报错后恢复任务"两条内置轨迹）。

**交互控制：** 悬停任一 Span 显示浮层（名称、属性、耗时、Token 数）；点击 Span 在右侧面板展开完整属性（提示词摘要、工具参数、返回值摘要）；"单步回放"按时间轴逐个点亮 Span；"缩放"滑块调整时间轴比例。

**行为：** 在"工具报错后恢复任务"脚本中，用户能看到标红的 Tool Span 之后紧跟一次重试 LLM Span 与成功的 Tool Span——直观理解轨迹如何完整记录故障与恢复过程，支撑失败模式分析。

**实现要点：** 两条轨迹内置为嵌套 JSON；时间轴按最大时长归一化；面板为 HTML 覆盖层；resize 时重算条形宽度并重绘。
```

## Related Resources

- [Chapter 11: 评估与可观测性 Evaluation & Observability](../../chapters/11-evaluation-observability/index.md)
