---
title: 参考文献：记忆系统 Memory Systems
description: 第 8 章精选参考文献——Wikipedia 概念条目、认知心理学经典教材，以及 MemGPT、Generative Agents 等智能体记忆关键论文与工程资源
---

# 参考文献 References

以下 10 条资料按"百科条目 → 经典教材 → 在线资源"组织，每条附一句话说明它与本章内容的关系。

1. [Semantic memory](https://en.wikipedia.org/wiki/Semantic_memory) - Wikipedia - 介绍人类语义记忆（关于事实与概念的知识）的组织与提取机制，是本章"语义记忆存事实与偏好"分类的理论原型。

2. [Episodic memory](https://en.wikipedia.org/wiki/Episodic_memory) - Wikipedia - 讲解情景记忆如何记录带时间与情境的个人经历，对应本章"以史为鉴"的情景记忆检索设计。

3. [Memory consolidation](https://en.wikipedia.org/wiki/Memory_consolidation) - Wikipedia - 覆盖记忆从短期巩固为长期的认知科学原理，本章巩固流程（提取、比对、冲突处理、回写）借用了这套概念框架。

4. Cognitive Psychology and Its Implications (8th Edition) - John R. Anderson - Worth Publishers - Anderson 在 ACT 理论中对陈述性知识与程序性知识作出的经典区分，以及"知识编译"的习得路径，是本书语义记忆与程序记忆二分法的直接理论来源。

5. Human Memory: Theory and Practice (Revised Edition) - Alan Baddeley - Psychology Press - Baddeley 的"中央执行系统 + 语音环路 + 视空间模板"多成分工作记忆模型颠覆了单一短时存储观，为理解短期记忆的容量与分工提供了被引用最广的框架。

6. [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) - arXiv - 提出把 LLM 当作操作系统、用分页思想在有限上下文与外部存储之间换入换出记忆，与本章"上下文是工作台、记忆是仓库"的架构完全同构。

7. [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) - arXiv - 经典的记忆流（Memory Stream）+ 反思 + 检索设计，其"相关性 × 时效 × 重要性"加权打分正是本章记忆检索三信号公式的来源。

8. [A Survey on the Memory Mechanism of Large Language Model based Agents](https://arxiv.org/abs/2404.06501) - arXiv - 系统综述智能体记忆的写入、管理与读取设计空间，可与本章写入、检索、巩固、遗忘四环节对照查漏补缺。

9. [mem0](https://github.com/mem0ai/mem0) - GitHub - 开源智能体记忆层，提供带向量索引与命名空间的记忆增删改查接口，是本章 Memory Store"键值 + 向量"结构的生产化参照实现。

10. [Memory FAQ](https://help.openai.com/en/articles/8590148-memory-faq) - OpenAI 帮助中心 - ChatGPT 记忆功能的官方说明，展示用户可查看、可删除的记忆管理设计，对应本章用户画像与记忆隐私中"可见、可编辑"的实践。
