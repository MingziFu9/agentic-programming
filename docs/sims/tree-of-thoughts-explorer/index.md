---
title: 思维树搜索过程交互图
description: 思维树搜索过程交互图
status: built
library: vis-network
bloom_level: TBD
---

# 思维树搜索过程交互图



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 4: 推理与规划 Reasoning & Planning](../../chapters/04-reasoning-planning/index.md).

```text
Type: infographic
**sim-id:** tree-of-thoughts-explorer<br/>
**Library:** vis-network<br/>
**Status:** Specified

**学习目标：** 理解（Understanding）思维树"生成-评估-扩展-剪枝"的迭代机制，分析（Analyzing）分支数 k 与搜索深度对求解成功率及 Token 开销的权衡。

**画面与布局：** 画布宽 900px、高 540px，响应式适应窗口缩放。主区域为 vis-network 树状图：根节点为题目"4 6 8 8 → 24"，每层节点为一个中间算式状态，节点颜色表示评估分（绿=有戏、黄=一般、灰=已剪枝），配色呼应学习图谱 13 色。右侧面板上半部显示当前选中节点的算式与评估理由，下半部为计数器：已生成节点数、已剪枝数、估算 Token 开销（按节点数线性估算的教学示意值）。

**交互控制：** "生成候选"按钮为当前选中节点展开 k 个子节点（k 由顶部滑块 2–5 调节）；"评估并剪枝"按钮按内置评分为子节点着色并剪掉低分支；"自动搜索"按广度优先策略连续执行直至找到解或步数耗尽。点击任一节点在右侧面板查看详情；"重置"换一道随机题目。

**行为：** 调大 k 时求解更快（更少回溯），但计数器中的 Token 开销明显攀升；调小 k 时可能多次回溯甚至失败。用户通过对照"成功率"与"开销"两个读数，直观建立分支数与成本的权衡直觉。

**实现要点：** 题目与算式空间内置为小型 JSON 状态机（合法运算预枚举），评估函数用启发式（当前结果与 24 的距离分档）；vis-network 关闭物理布局、按层级固定坐标；剪枝动画为节点淡出 300ms；Token 计数器为教学示意，页面上标注"非真实计费"。
```

## Related Resources

- [Chapter 4: 推理与规划 Reasoning & Planning](../../chapters/04-reasoning-planning/index.md)
