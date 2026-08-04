---
title: Capstone 项目路线图
description: Capstone 项目路线图
status: built
library: Mermaid
bloom_level: TBD
---

# Capstone 项目路线图



<iframe src="main.html" width="100%" height="602"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 13: 综合实战项目 Capstone Project](../../chapters/13-capstone-project/index.md).

```text
Type: workflow-diagram
**sim-id:** capstone-roadmap<br/>
**Library:** Mermaid<br/>
**Status:** Specified

**学习目标：** 记忆（Remembering）Capstone 项目的七个环节及其顺序依赖，理解（Understanding）每个环节的交付物与出站标准。

**画面与布局：** Mermaid 横向流程图，画布响应式适应窗口缩放。主链路七个节点：需求分析 → 设计画布 → 工具清单 → 评估方案 → 安全审查 → 部署清单 → 演示与复盘。每个节点下挂一个"交付物"子节点（如需求分析下挂"任务规格与成功标准"）。评估方案与安全审查之间画一条回流虚线，标注"评估暴露风险时回炉"。配色复用学习图谱 13 色，主链路冷色、交付物暖色。

**交互控制：** 点击任一环节节点，侧栏面板展开该环节的交付物清单、出站标准（如"黄金集通过率过门槛才允许进入部署"）与对应本书章节号；悬停回流虚线显示其触发条件；"全部展开"按钮一次性显示七个环节的出站标准供对照。

**行为：** 用户逐节点点击后可看到完整证据链如何逐环累积；点击回流虚线时高亮评估与安全两个节点，强调二者在真实项目中是迭代关系而非单方向关卡。

**实现要点：** Mermaid flowchart LR；详情面板为侧栏 HTML div，随点击更新；回流虚线用 linkStyle 虚线样式；窗口 resize 时触发 Mermaid 重绘保持响应式。
```

## Related Resources

- [Chapter 13: 综合实战项目 Capstone Project](../../chapters/13-capstone-project/index.md)
