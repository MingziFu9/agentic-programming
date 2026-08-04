---
title: 温度与 Top-P 采样模拟器
description: 温度与 Top-P 采样模拟器
status: built
library: Chart.js
bloom_level: TBD
---

# 温度与 Top-P 采样模拟器



<iframe src="main.html" width="100%" height="522"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 2: 大语言模型核心 LLM Core](../../chapters/02-llm-core/index.md).

```text
Type: microsim
**sim-id:** temperature-sampling-lab<br/>
**Library:** Chart.js<br/>
**Status:** Specified

**学习目标：** 理解（Understanding）温度对候选 Token 概率分布的重塑作用，应用（Applying）Top-P 截断规则判断哪些候选被保留，并分析（Analyzing）不同任务应选择的采样参数档位。

**画面与布局：** 画布宽 880px、高 520px，响应式适应窗口缩放。左侧为 Chart.js 横向柱状图，展示同一上下文下 10 个候选 Token（如"因为""所以""但是""也许""突然"等）的当前概率，颜色复用学习图谱 13 色。右侧上方为控制面板：温度滑块（0.1–2.0，步进 0.1）、Top-P 滑块（0.05–1.0，步进 0.05）、"采样一次"与"连续采样 20 次"按钮。右侧下方为结果条，逐个拼接被采中的 Token，组成一句话。

**交互控制：** 拖动温度滑块，柱状图实时重排：低温时最高概率候选一根独大，高温时各柱趋于等高。拖动 Top-P 滑块，被截断的候选柱立即变灰并标注"已排除"。点击"采样一次"，按当前分布在未排除候选中随机选中一个，结果条追加该 Token 并高亮对应柱；"连续采样 20 次"自动重复，便于对比低温（输出几乎不变）与高温（输出乱跳）的差异。

**行为：** 用户在低温下连续采样会看到结果条反复出现同一串 Token，直观理解"低温求稳"；切到高温再采样，结果条每次走向不同，理解"高温发散"；再把 Top-P 调小，观察高温下的离谱候选被灰掉，理解两个旋钮的等效与差异。

**实现要点：** 内置一组固定的原始 logits（教学示意数据），温度按 softmax 重算概率，Top-P 按排序截断并重归一化；采样用加权随机实现；窗口 resize 时调用 chart.resize() 并重排控制面板。
```

## Related Resources

- [Chapter 2: 大语言模型核心 LLM Core](../../chapters/02-llm-core/index.md)
