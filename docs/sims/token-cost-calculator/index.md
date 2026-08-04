---
title: 智能体任务成本计算器
description: 智能体任务成本计算器
status: built
library: Chart.js
bloom_level: TBD
---

# 智能体任务成本计算器



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 2: 大语言模型核心 LLM Core](../../chapters/02-llm-core/index.md).

```text
Type: chart
**sim-id:** token-cost-calculator<br/>
**Library:** Chart.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）Token 定价公式估算多轮智能体任务的成本曲线，并评估（Evaluating）"减少每轮重复输入"与"换低价模型"两种优化手段的效果差异。

**画面与布局：** 画布宽 880px、高 540px，响应式适应窗口缩放。左侧为 Chart.js 图表区：柱状图显示逐轮成本（输入成本与输出成本堆叠），折线图叠加显示累计成本。右侧为控制面板，含五个滑块：轮次数（1–40）、首轮输入 Token（500–20000）、每轮新增输入（0–5000）、每轮输出 Token（100–2000），以及一个"模型档位"下拉框（旗舰/中档/轻量，对应三组教学示例单价，界面明确标注"示例价格，非真实定价"）。

**交互控制：** 拖动任一滑块，图表实时重算并重绘；切换模型档位时单价标签同步更新。提供一个"对比模式"开关：打开后图表叠加第二条累计成本线，对应"每轮新增输入减半"的假设情景，两条曲线的差距直观展示减少重复输入的杠杆效果。

**行为：** 用户把每轮新增输入拉大时，能直观看到累计成本线加速上翘；打开对比模式后，两条曲线随轮次拉开的差距，让用户对"输入累积是成本主谋"建立量化直觉；切换轻量档位则展示单价下降对总成本的影响相对平缓——两种优化手段的优劣不言自明。

**实现要点：** 成本公式与前文 Python 示例一致（输入×输入单价 + 输出×输出单价）；示例单价内置为三组 JSON 常量；柱状图与折线图使用 Chart.js 混合图表类型；滑块事件防抖 100ms 后触发重算；resize 时调用 chart.resize()。
```

## Related Resources

- [Chapter 2: 大语言模型核心 LLM Core](../../chapters/02-llm-core/index.md)
