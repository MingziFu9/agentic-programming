---
title: 参考文献：工具使用与 MCP Tool Use & MCP
description: 与第 5 章直接相关的 10 条精选参考资料，含 Wikipedia 条目、经典教材与经过验证的在线资源
---

# 参考文献 References

以下 10 条资料按"百科条目 → 经典教材 → 在线资源"组织，每条附一句话说明它与本章内容的关系。

1. [Model Context Protocol](https://en.wikipedia.org/wiki/Model_Context_Protocol) - Wikipedia - MCP 的提出背景、架构组成与生态采纳情况，与本章 MCP 一节的 Server/Client/资源体系直接对应。

2. [JSON](https://en.wikipedia.org/wiki/JSON) - Wikipedia - JSON 数据格式及其 Schema 校验机制的综述，是本章工具 Schema 与参数 JSON 表述的格式基础。

3. [Idempotence](https://en.wikipedia.org/wiki/Idempotence) - Wikipedia - 幂等性的数学定义与工程含义，支撑本章"工具重试必须安全"的错误处理设计。

4. Designing Data-Intensive Applications - Martin Kleppmann - O'Reilly Media - Kleppmann 以把可靠性、幂等、重试等分布式系统难题讲成清晰思维模型著称，本章"工具错误处理与幂等性"一节的判断框架大量受益于它。

5. API Design Patterns - JJ Geewax - Manning - 作者系统整理了 API 设计的可复用模式（含幂等、分页、错误语义），是把内部 API 包装成"模型不会用错"的工具时最实用的模式手册。

6. [Model Context Protocol 官方站点](https://modelcontextprotocol.io) - Anthropic / MCP 社区 - MCP 官方文档与入门教程，含 Server 开发、Client 接入与传输方式的权威说明。

7. [MCP Specification](https://modelcontextprotocol.io/specification/2025-06-18) - MCP 社区 - 协议规范原文，Tools、Resources、Transport 的字段级定义以这份文档为准。

8. [Function calling guide](https://platform.openai.com/docs/guides/function-calling) - OpenAI - 官方函数调用指南，覆盖工具声明、并行调用与结构化输出的完整 API 细节，与本章四步往返链路一一对应。

9. [Tool use overview](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview) - Anthropic - Anthropic 官方工具使用文档，对工具描述写法与错误回传有细致的工程建议。

10. [JSON Schema](https://json-schema.org) - JSON Schema 社区 - JSON Schema 官方规范站点，本章工具参数模式（Tool Schema）的语法权威来源。
