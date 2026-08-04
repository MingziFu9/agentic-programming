---
title: 上下文投毒传播模拟
description: 上下文投毒传播模拟
status: built
library: p5.js
bloom_level: TBD
---

# 上下文投毒传播模拟



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 7: 上下文工程 Context Engineering](../../chapters/07-context-engineering/index.md).

```text
Type: microsim
**sim-id:** context-poisoning-lab<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 分析（Analyzing）错误信息进入上下文后的传播路径，评估（Evaluating）写入前校验、来源标注、矛盾警报三道防线对投毒的阻断效果。

**画面与布局：** 画布宽 920px、高 540px，响应式适应窗口缩放。左侧为"信息源"面板：三个候选事实卡片（一条过期价格、一条可信规格、一条含注入指令的网页文本），各带来源与时间戳。中间为"上下文窗口"竖条，已写入的条目按序排列，被投毒的条目显示为红色。右侧为"下游推理链"面板：基于当前上下文依次生成换算、折扣、报价三个推理步骤。

**交互控制：** 点击信息源卡片选择"写入上下文"；顶部三个防线开关（写入前校验 / 来源标注 / 矛盾警报）可任意组合；"运行推理"按钮执行下游三步推理并显示最终报价；"重置"清空上下文。

**行为：** 不启用防线时写入过期价格，下游三步全部基于错价、最终报价标红；开启"写入前校验"后，过期条目在写入时被拦截并给出理由；开启"来源标注"后，下游推理步骤显示"该数据来自 14 个月前的缓存页，置信度低"并降级使用；用户可对比各防线组合的拦截率。

**实现要点：** p5.js 绘制三面板；信息源、防线规则与推理脚本内置为 JSON；推理链为预生成文本按当前上下文条件选择分支；防线开关改变拦截逻辑与提示文案；resize 时重排三栏。
```

## Related Resources

- [Chapter 7: 上下文工程 Context Engineering](../../chapters/07-context-engineering/index.md)
