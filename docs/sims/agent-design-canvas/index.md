---
title: 智能体设计画布交互版
description: 智能体设计画布交互版
status: built
library: p5.js
bloom_level: TBD
---

# 智能体设计画布交互版



<iframe src="main.html" width="100%" height="602"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 13: 综合实战项目 Capstone Project](../../chapters/13-capstone-project/index.md).

```text
Type: infographic
**sim-id:** agent-design-canvas<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）设计画布的九个栏目为一个真实任务完成架构决策，并评估（Evaluating）每个栏目的常见填写错误。

**画面与布局：** 画布 960×600，响应式适应窗口缩放。主体为 3×3 九宫格，每格标有栏目名称（目标、干系人、环境画像、自主性、工作流、组件、行动空间、风险护栏、评估指标），格子颜色复用学习图谱 13 色中的九色。右侧为详情面板，初始显示画布的使用说明。

**交互控制：** 点击任一格子，右侧面板显示该栏目的定义、填写要点、一个填写正确的"客户之声"示例与一个常见错误示例（如"自主性"栏的错误示例是只写'全自动'三个字而无分级依据）；"填空模式"开关把九宫格切换为空白模板，供读者对照自己的项目逐格口述练习。

**行为：** 逐格点击后，面板底部出现"画布完整度"进度条，九格全部查看后显示"画布完成"，强化"九个决策缺一不可"的认知。

**实现要点：** p5.js 绘制九宫格与 hover 高亮；详情面板为 HTML div 随点击更新；九个栏目的文案内置为 JSON；resize 时按宽度在"左右布局"与"上下布局"间切换。
```

## Related Resources

- [Chapter 13: 综合实战项目 Capstone Project](../../chapters/13-capstone-project/index.md)
