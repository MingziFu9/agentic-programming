---
title: 函数调用四步往返时序图
description: 函数调用四步往返时序图
status: built
library: Mermaid
bloom_level: TBD
---

# 函数调用四步往返时序图



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 5: 工具使用与 MCP Tool Use & MCP](../../chapters/05-tool-use-mcp/index.md).

```text
Type: workflow-diagram
**sim-id:** function-calling-flow<br/>
**Library:** Mermaid<br/>
**Status:** Specified

**学习目标：** 记忆（Remembering）函数调用往返的四个步骤，理解（Understanding）每一步的控制权归属与数据形态，分析（Analyzing）校验与审批应插入的位置。

**画面与布局：** 画布宽 880px、高 540px，响应式适应窗口缩放。主体为 Mermaid 时序图：三条泳道（用户、模型 API、你的编排层/工具），消息箭头依次表示"声明工具+提问 → 返回调用请求 → 执行函数 → 回传结果 → 最终答复"。模型泳道用冷色、编排层泳道用暖色（配色呼应学习图谱 13 色），直观呈现控制权边界。右侧面板显示当前选中步骤的详情。

**交互控制：** 点击任一消息箭头或泳道节点，右侧面板显示该步骤的说明、示例数据片段（如工具调用对象的 JSON）与"这里能做什么/不能做什么"清单；"播放"按钮按顺序高亮整条链路（每步停留 1 秒）；"显示风险点"开关高亮第 3 步前后适合插入校验、审批、沙箱的位置。

**行为：** 用户点击第 2 步箭头时，面板展示模型返回的 tool_calls 结构并强调"这只是请求，尚未执行"；点击第 3 步时，面板列出可插入的工程控制点。用户由此建立"模型动口、编排层动手"的控制权直觉。

**实现要点：** Mermaid sequenceDiagram 定义泳道与消息；点击事件通过外层容器代理到步骤详情映射（内置 JSON）；风险点高亮用 CSS class 切换；说明面板为 HTML div，随窗口缩放自适应。
```

## Related Resources

- [Chapter 5: 工具使用与 MCP Tool Use & MCP](../../chapters/05-tool-use-mcp/index.md)
