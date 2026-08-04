---
title: 记忆分拣台——这条信息该进哪种记忆
description: 记忆分拣台——这条信息该进哪种记忆
status: built
library: p5.js
bloom_level: TBD
---

# 记忆分拣台——这条信息该进哪种记忆



<iframe src="main.html" width="100%" height="522"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 8: 记忆系统 Memory Systems](../../chapters/08-memory-systems/index.md).

```text
Type: microsim
**sim-id:** memory-type-sorter<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）短期、语义、情景、程序四种记忆形态的定义，对真实工作场景中的信息条目进行分类，并分析（Analyzing）分类错误对检索策略的影响。

**画面与布局：** 画布宽 880px、高 520px，响应式适应窗口缩放。顶部为条目卡片区，一次展示一张信息卡片（如"用户说：以后周报都只要结论""3月12日用方案B解决了慢查询""本轮对话已收集到订单号"）。下方为四个接收箱：短期记忆、语义记忆、情景记忆、程序记忆，颜色复用学习图谱 13 色中的四色。

**交互控制：** 用户点击或拖拽卡片到某个接收箱作答；系统立即判定对错并显示一句话理由；答错时卡片弹回并高亮正确接收箱。"下一张"按钮推进，共 10 张卡片，覆盖易混淆案例（如"本轮已确认的口径"是短期记忆中的会话状态，"用户确认的口径定义"写入后是语义记忆）。结束后显示得分与错题回顾。

**行为：** 每次判定伴随 250ms 颜色反馈（绿/红）；错题在回顾区可点击，展开显示"为什么不是你以为的那类"。通过易混条目的对比，建立"会话内 vs 跨会话""事实 vs 事件 vs 方法"的分类直觉。

**实现要点：** p5.js 实现卡片拖拽与碰撞检测；题库内置为 JSON 数组（字段：text、answer、rationale、distractor_note）；resize 事件触发画布与卡片重排；得分与进度条绘制在画布顶部。
```

## Related Resources

- [Chapter 8: 记忆系统 Memory Systems](../../chapters/08-memory-systems/index.md)
