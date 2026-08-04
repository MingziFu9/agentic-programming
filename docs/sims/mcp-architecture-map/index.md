---
title: MCP 架构交互地图
description: MCP 架构交互地图
status: built
library: vis-network
bloom_level: TBD
---

# MCP 架构交互地图



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 5: 工具使用与 MCP Tool Use & MCP](../../chapters/05-tool-use-mcp/index.md).

```text
Type: infographic
**sim-id:** mcp-architecture-map<br/>
**Library:** vis-network<br/>
**Status:** Specified

**学习目标：** 记忆（Remembering）MCP 的三个角色与两种传输方式，理解（Understanding）能力发现与调用的消息流向，分析（Analyzing）本地 stdio 与远程 HTTP 传输的适用场景差异。

**画面与布局：** 画布宽 900px、高 540px，响应式适应窗口缩放。vis-network 拓扑图：左侧为 Host 节点（IDE 智能体），内部嵌两个 MCP Client 节点；中间连线区分传输方式——实线标注 stdio，连向本地 Git Server 与文件系统 Server，虚线标注 Streamable HTTP，连向远程工单系统 Server；每个 Server 节点下挂其暴露的原语小节点（Tools/Resources/Prompts），配色呼应学习图谱 13 色。右侧面板显示当前选中元素的详情。

**交互控制：** 点击任一节点，面板显示该角色或原语的定义、责任边界与一个实例；点击连线，面板对比该传输方式的部署形态、鉴权能力与适用场景；"模拟握手"按钮按顺序高亮"启动 → 握手 → 拉取能力清单 → 工具进入模型可用集"的消息流；"重置视角"恢复全景。

**行为：** 用户沿握手动画观察后，切换点击 stdio 与 HTTP 两条连线，直观对比"本地子进程"与"远程服务"两种形态；点击某 Server 下的 Tool 节点时，面板显示该工具最终以函数调用形态呈现给模型，呼应本章前半的函数调用链路。

**实现要点：** vis-network 关闭物理布局、固定坐标保证构图稳定；节点颜色复用学习图谱 13 色分类；消息流动画用边的依次高亮实现（每步 600ms）；详情面板为 HTML div，随窗口缩放自适应。
```

## Related Resources

- [Chapter 5: 工具使用与 MCP Tool Use & MCP](../../chapters/05-tool-use-mcp/index.md)
