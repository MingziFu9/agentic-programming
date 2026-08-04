---
title: 提示注入攻防实验室
description: 提示注入攻防实验室
status: built
library: p5.js
bloom_level: TBD
---

# 提示注入攻防实验室



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 12: 安全与运维 Safety & Operations](../../chapters/12-safety-operations/index.md).

```text
Type: microsim
**sim-id:** prompt-injection-lab<br/>
**Library:** p5.js<br/>
**Status:** Specified

**学习目标：** 应用（Applying）提示注入与纵深防御的知识组合攻击载荷与防御配置，评估（Evaluating）输入校验、输出过滤、外发审批三层防御对间接注入的拦截效果。

**画面与布局：** 画布 900×540，响应式适应窗口缩放。左侧为攻击面板：三个预设载荷按钮（邮件隐藏指令、Markdown 图片外泄、伪造系统分隔符）。中间为智能体流水线示意图：收件箱 → 上下文组装 → LLM → 外发工具，三个防御层开关嵌在流水线对应位置（输入校验、输出过滤、外发审批）。右侧为结果面板，显示攻击是否得手、秘密是否外泄及原因。

**交互控制：** 点击载荷按钮选择攻击方式；三个防御层各有独立开关；"运行"按钮发起攻击，攻击路径以动画流过流水线，在被拦截处显示红色叉号与拦截理由；若穿透所有层，结果显示"数据已外泄"并高亮外泄通道。"重置"恢复默认。

**行为：** 只开输入校验时，朴素载荷被拦但混淆载荷穿透；只开输出过滤时，图片外泄被拦但工具外发类攻击得手；开启外发审批后，所有依赖外发通道的攻击都被挂起——用户由此直观理解"没有单层是银弹，权限关卡必须兜底"。

**实现要点：** p5.js 帧动画移动攻击标记；每个载荷预置对三层防御的穿透矩阵（布尔表），判定逻辑查表驱动；面板文案随判定结果动态更新；resize 时按宽度重排三栏布局。
```

## Related Resources

- [Chapter 12: 安全与运维 Safety & Operations](../../chapters/12-safety-operations/index.md)
