---
title: 参考文献：上下文工程 Context Engineering
description: 与第 7 章直接相关的 10 条精选参考资料，含 Wikipedia 条目、经典教材与经过验证的在线资源
---

# 参考文献 References

以下 10 条资料按"百科条目 → 经典教材 → 在线资源"组织，每条附一句话说明它与本章内容的关系。

1. [Attention (machine learning)](https://en.wikipedia.org/wiki/Attention_(machine_learning)) - Wikipedia - 注意力机制的通用综述，帮助理解"上下文窗口里的每个 Token 都在争夺注意力"这一底层约束。

2. [Serial-position effect](https://en.wikipedia.org/wiki/Serial-position_effect) - Wikipedia - 心理学中的序列位置效应（首因与近因效应），是本章 Lost-in-the-Middle 失效模式在人类认知中的镜像。

3. [Chunking (psychology)](https://en.wikipedia.org/wiki/Chunking_(psychology)) - Wikipedia - 人类工作记忆的分块机制，为本章"压缩与分层"策略提供了直观的认知科学类比。

4. AI Engineering: Building Applications with Foundation Models - Chip Huyen - O'Reilly Media - Huyen 以把提示词、上下文与推理优化的工程权衡整理成系统决策框架著称，本章"组装、压缩、隔离、持久化"四策略与之高度呼应。

5. Build a Large Language Model (From Scratch) - Sebastian Raschka - Manning - Raschka 以从零手写代码逐层搭出注意力与 KV Cache 的讲法著称，想真正理解 KV Cache 为什么省算力，这是最清晰的教材级推导。

6. [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) - Liu et al., arXiv - "中间迷失"效应的原始研究论文，用实验量化证明了关键信息放在上下文中段时性能显著下降。

7. [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) - Anthropic - Anthropic 官方对上下文工程的系统阐述，覆盖压缩、隔离、即时检索等策略，与本章四大策略直接对应。

8. [LLMLingua: Compressing Prompts for Accelerated Inference of Large Language Models](https://arxiv.org/abs/2310.05736) - Jiang et al., arXiv - 提示词压缩的代表性研究，演示如何在保留关键信息的前提下大幅缩减 Token 占用。

9. [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) - Packer et al., arXiv - 用操作系统内存分层思想管理上下文的论文，是本章上下文持久化与分层思想的重要来源。

10. [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot) - Chroma Research - 系统实测"上下文越长、表现越差"的技术报告，为本章批判上下文填充（Context Stuffing）提供了实验证据。
