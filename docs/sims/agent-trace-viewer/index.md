---
title: 智能体执行轨迹查看器
description: 智能体执行轨迹查看器
status: built
library: p5.js
bloom_level: TBD
---

# 智能体执行轨迹查看器



<iframe src="main.html" width="100%" height="522"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 1: 智能体基础概念 Agent Foundations](../../chapters/01-agent-foundations/index.md).

```text
Type: microsim
**sim-id:** agent-trace-viewer<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）Agent Loop 的四阶段模型逐轮解读执行轨迹，并分析（Analyzing）死循环失败模式中重复动作的特征与 max_steps 的熔断作用。

**画面与布局：** 画布宽 920px、高 520px，响应式适应窗口缩放。左侧为循环状态面板：Perceive → Plan → Act → Observe 四阶段环形排列，当前阶段高亮；右侧为 Trace 滚动区，逐行追加"[step N] 动作 → 结果"格式的轨迹行。顶部为脚本选择下拉框：计算器任务（成功）与修测试任务（死循环）。

**交互控制：** "单步推进"按钮回放一轮；"自动播放"以每秒一轮连续回放；"重置"回到起点。悬停任一 Trace 行，浮层显示该轮决策的理由（如"选择 mul：因为上一步结果为 184"）。切换脚本时画布淡出并重载。

**行为：** 成功脚本中，三轮后四阶段指示灯全部变绿，Trace 末尾显示最终答案；死循环脚本中，从第 4 步起 Trace 行内容开始重复并逐行标红，第 10 步触发 max_steps 熔断，画面显示"步数耗尽：升级人工处理"——用户直观看到安全阀的价值。

**实现要点：** 两条轨迹内置为 JSON 数组（每轮含阶段、动作、参数、结果、理由五个字段）；Trace 区用滚动文本列表实现，超长行自动换行；阶段切换伴随 250ms 颜色过渡；resize 时重排两个面板。
```

## Related Resources

- [Chapter 1: 智能体基础概念 Agent Foundations](../../chapters/01-agent-foundations/index.md)
