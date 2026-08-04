---
title: 上下文工程全景地图
description: 上下文工程全景地图
status: built
library: vis-network
bloom_level: TBD
---

# 上下文工程全景地图



<iframe src="main.html" width="100%" height="562"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 7: 上下文工程 Context Engineering](../../chapters/07-context-engineering/index.md).

```text
Type: infographic
**sim-id:** context-engineering-map<br/>
**Library:** vis-network<br/>
**Status:** Specified

**学习目标：** 记忆（Remembering）上下文工程的四大策略（组装、压缩、隔离、持久化）及各自的子技术，理解（Understanding）各技术针对的失效模式，应用（Applying）为给定症状选择正确的对策。

**画面与布局：** 画布宽 940px、高 560px，响应式适应窗口缩放。中心节点为"上下文工程"，四个策略节点环绕（组装/分层、压缩、隔离、持久化），每个策略向外连接其子技术节点（如压缩→历史截断/摘要/工具输出裁剪/提示词压缩）；另一侧为三个失效模式节点（遗忘与漂移、中间迷失、上下文投毒），用虚线边连接到能缓解它们的技术。节点颜色复用学习图谱 13 色。

**交互控制：** 点击任一节点，右侧信息栏显示一句话定义、对应本章小节与一条经验法则；点击失效模式节点时，所有能缓解它的技术节点同步高亮；底部"症状诊断"按钮随机给出一个症状描述（如"智能体忘记了用户开场定的规矩"），用户点击认为对症的技术，系统判定并解析。

**行为：** 策略节点默认折叠子技术，点击展开；症状诊断答对的节点变绿、答错标红并闪烁正确节点；虚线边在相关节点悬停时加粗。

**实现要点：** vis-network 固定坐标布局、分层展开；节点文案与诊断题库内置为 JSON；信息栏为 HTML div 自适应宽度；resize 时重绘。
```

## Related Resources

- [Chapter 7: 上下文工程 Context Engineering](../../chapters/07-context-engineering/index.md)
