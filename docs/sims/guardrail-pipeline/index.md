---
title: 智能体纵深防御管道
description: 智能体纵深防御管道
status: built
library: Mermaid
bloom_level: TBD
---

# 智能体纵深防御管道



<iframe src="main.html" width="100%" height="602"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 12: 安全与运维 Safety & Operations](../../chapters/12-safety-operations/index.md).

```text
Type: workflow-diagram
**sim-id:** guardrail-pipeline<br/>
**Library:** Mermaid<br/>
**Status:** Specified

**学习目标：** 理解（Understanding）纵深防御中输入校验、指令层级、输出过滤、动作权限四个层级各自拦截的威胁类型，并分析（Analyzing）单层失效时其余层级如何兜底。

**画面与布局：** Mermaid 横向流程图，画布响应式适应窗口缩放。主链路节点：用户/外部内容 → L1 输入校验 → L2 指令层级（系统提示词）→ LLM 生成 → L3 输出过滤 → L4 动作权限关卡 → 工具执行/用户可见输出。每个 L 节点下挂一个"拦截对象"子节点（如 L1 下挂"注入特征、超长输入"，L4 下挂"不可逆/对外动作"）。护栏层用暖色，主链路用冷色，配色复用学习图谱 13 色。

**交互控制：** 点击任一护栏层节点，侧栏详情面板展开该层的定义、拦截的威胁与典型失效方式（如"L2 是提示词，可能被注入绕过"）；"模拟攻击"按钮触发一条红色攻击路径从入口流入，逐层显示被拦截或穿透的动画；每个 L 节点旁有开关可单独禁用该层。

**行为：** 四层全开时，攻击路径在 L1 即被拦停；逐层关闭后，攻击穿透到更深处才被拦截；当只保留 L4 时，攻击在权限关卡被"审批挂起"拦停，面板提示"权限关卡是最后且必须的一道防线"，直观呈现纵深防御的必要性。

**实现要点：** Mermaid flowchart LR；攻击路径用红色虚线与 linkStyle 动画；详情面板为侧栏 HTML div，随节点点击更新内容；窗口 resize 时触发 Mermaid 重绘以保持响应式。
```

## Related Resources

- [Chapter 12: 安全与运维 Safety & Operations](../../chapters/12-safety-operations/index.md)
