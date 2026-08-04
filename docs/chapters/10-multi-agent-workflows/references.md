---
title: 参考文献：多智能体与工作流 Multi-Agent & Workflows
description: 第 10 章精选参考文献——Wikipedia 概念条目、多智能体系统经典教材，以及 Anthropic 工作流模式文章、多智能体辩论与 CAMEL 论文、A2A 协议
---

# 参考文献 References

以下 10 条资料按"百科条目 → 经典教材 → 在线资源"组织，每条附一句话说明它与本章内容的关系。

1. [Multi-agent system](https://en.wikipedia.org/wiki/Multi-agent_system) - Wikipedia - 多智能体系统的定义、分类与协调机制综述，对应本章"各自独立 + 需要协调"的判断标准。

2. [Swarm intelligence](https://en.wikipedia.org/wiki/Swarm_intelligence) - Wikipedia - 群体智能去中心化协作的原理与经典算法（蚁群、粒子群），是本章 Swarm Intelligence 概念的来源领域。

3. [Consensus (computer science)](https://en.wikipedia.org/wiki/Consensus_%28computer_science%29) - Wikipedia - 分布式系统达成共识的可靠性问题与经典算法，为"多智能体意见不一致怎么办"提供理论对照。

4. An Introduction to MultiAgent Systems (2nd Edition) - Michael Wooldridge - Wiley - Wooldridge 给出了被广泛引用的智能体四属性定义（自主性、社会能力、反应性、主动性），是多智能体领域最标准的入门教材。

5. Multiagent Systems: Algorithmic, Game-Theoretic, and Logical Foundations - Yoav Shoham, Kevin Leyton-Brown - Cambridge University Press - 用博弈论统一分析多智能体的协调、通信与协议设计，其机制设计视角能帮你理解编排模式背后的激励结构。

6. [Building effective agents](https://www.anthropic.com/research/building-effective-agents) - Anthropic - 系统归纳路由、并行化、编排-工作者、评估-优化器等智能体工作流模式的标志性文章，本章四大工作流模式的分类直接取自该文。

7. [How we built our multi-agent research system](https://www.anthropic.com/engineering/built-multi-agent-research-system) - Anthropic - 复盘其 Research 功能的编排-工作者架构实践，含主代理规划、子代理并行检索与上下文隔离的工程经验，是多智能体落地的稀缺一手案例。

8. [Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://arxiv.org/abs/2305.14325) - arXiv - 提出用多智能体辩论提升事实性与推理质量的方法，是本章 Agent Debate 与共识机制一节的奠基论文。

9. [CAMEL: Communicative Agents for "Mind" Exploration of Large Scale Language Model Society](https://arxiv.org/abs/2303.17760) - arXiv - 角色扮演式双智能体协作框架的开创性工作，展示角色设定如何引导智能体分工对话，对应本章 Agent Roles 与通信设计。

10. [Agent2Agent (A2A) Protocol](https://github.com/a2aproject/A2A) - Linux Foundation - 由 Google 发起、现由 Linux 基金会托管的智能体间开放协议，规范任务、消息与产物的交换格式，是本章 Agent-to-Agent Protocol 概念的标准参照。
