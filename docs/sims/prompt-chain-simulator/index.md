---
title: 提示词链与巨型提示词对比模拟
description: 提示词链与巨型提示词对比模拟
status: built
library: p5.js
bloom_level: TBD
---

# 提示词链与巨型提示词对比模拟



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 3: 提示词工程 Prompt Engineering](../../chapters/03-prompt-engineering/index.md).

```text
Type: microsim
**sim-id:** prompt-chain-simulator<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）提示词链模式拆解一个多职责任务，并分析（Analyzing）链式结构在故障定位、分级用模上的优势。

**画面与布局：** 画布宽 920px、高 540px，响应式适应窗口缩放。顶部为模式切换开关：巨型提示词 / 三步链。主区域左侧为流水线视图：巨型模式下只有一个大圆角矩形；链式模式下为"分类→校验→抽取→校验→起草"五个横向排列的节点。右侧为输出面板与一条内置的"故障注入"下拉框（分类误判、抽取缺字段、无故障）。

**交互控制：** 点击"运行"按钮，当前模式开始执行，节点逐个高亮并显示输出摘要。选择"分类误判"故障后再运行：巨型模式下输出面板直接给出一份错误报告，无节点可定位；链式模式下第一个校验节点变红、流程中止并提示"分类结果非法"。用户可切换模式反复对比，也可点击任一节点查看该步的提示词摘要与建议模型档位。

**行为：** 用户在巨型模式下看到"错误被静默地变成了一份格式完美的报告"，在链式模式下看到同一错误被校验关卡当场拦下——直观理解校验关卡与故障隔离的价值；查看节点提示词摘要时，理解"每步职责单一"如何让提示词本身也变得短小可维护。

**实现要点：** 各步骤输出内置为 JSON 脚本（含正常与故障两组数据）；节点用 p5.js 圆角矩形与连线绘制，状态以颜色编码（灰=待执行、蓝=执行中、绿=通过、红=拦截）；动画过渡 250ms；resize 时重排节点布局。
```

## Related Resources

- [Chapter 3: 提示词工程 Prompt Engineering](../../chapters/03-prompt-engineering/index.md)
