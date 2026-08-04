---
title: 参考文献：单智能体架构 Agent Architecture
description: 第 9 章精选参考文献——Wikipedia 概念条目、数据密集型系统与生产稳定性经典教材，以及 LangGraph、Temporal 等运行时与框架官方资源
---

# 参考文献 References

以下 10 条资料按"百科条目 → 经典教材 → 在线资源"组织，每条附一句话说明它与本章内容的关系。

1. [Finite-state machine](https://en.wikipedia.org/wiki/Finite-state_machine) - Wikipedia - 状态、转移与动作的形式化定义，是本章把 Agent Loop 改造为显式状态机的数学基础。

2. [Event loop](https://en.wikipedia.org/wiki/Event_loop) - Wikipedia - 事件循环"等待-分发-处理"的通用结构，对应本章智能体运行时调度模型调用、工具执行与用户输入的方式。

3. [Application checkpointing](https://en.wikipedia.org/wiki/Application_checkpointing) - Wikipedia - 检查点保存与恢复技术概览，支撑本章"进程重启后会话可恢复"的 Checkpointing 设计。

4. Designing Data-Intensive Applications - Martin Kleppmann - O'Reilly Media - Kleppmann 以"日志即事实源"统一讲解复制、分区与流处理，其事件日志与衍生数据的讲法是理解检查点与状态恢复最清晰的入门，配图被业界大量转载。

5. Release It! (2nd Edition) - Michael T. Nygard - Pragmatic Bookshelf - Nygard 普及了 Circuit Breaker 等稳定性模式与"面向故障设计"的思想，正对本章开篇"上线第一周"暴露的超时、中断与恢复问题。

6. [LangGraph 官方文档](https://langchain-ai.github.io/langgraph/) - LangChain - 图编排、持久化检查点、中断恢复与子图（子代理）的参考实现，本章图编排与 Checkpointing 概念可直接对照其 API 学习。

7. [12-Factor Agents](https://github.com/humanlayer/12-factor-agents) - HumanLayer - 面向生产级智能体的十二条工程原则（显式掌控上下文、状态与错误处理等），为代码优先的 Agent Runtime 设计提供可执行清单。

8. [Temporal 官方文档](https://docs.temporal.io) - Temporal - 持久化执行（Durable Execution）平台，通过重放事件历史实现崩溃恢复，是本章检查点与中断恢复思想的基础设施级实现。

9. [Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events) - MDN Web Docs - 浏览器端 SSE 的标准 API 说明，是实现本章流式响应（逐 token 推送）最常用的前端接入方式。

10. [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) - OpenAI - 轻量级智能体框架，内置会话、流式输出与追踪，可作为本章框架选型一节的对照样本。
