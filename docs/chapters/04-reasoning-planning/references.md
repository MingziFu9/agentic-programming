---
title: 参考文献：推理与规划 Reasoning & Planning
description: 与第 4 章直接相关的 10 条精选参考资料，含 Wikipedia 条目、经典教材与经过验证的在线资源
---

# 参考文献 References

以下 10 条资料按"百科条目 → 经典教材 → 在线资源"组织，每条附一句话说明它与本章内容的关系。

1. [Automated planning and scheduling](https://en.wikipedia.org/wiki/Automated_planning_and_scheduling) - Wikipedia - 经典 AI 规划（Planning）的问题定义与主要方法，为本章"规划视界"与 Plan-and-Execute 提供理论坐标。

2. [Means-ends analysis](https://en.wikipedia.org/wiki/Means-ends_analysis) - Wikipedia - 手段-目的分析：以"缩小当前状态与目标的差距"驱动子目标设置，是本章 Subgoal Setting 的思想源头。

3. [Automated reasoning](https://en.wikipedia.org/wiki/Automated_reasoning) - Wikipedia - 自动推理学科的全景条目，帮助区分本章讨论的 LLM 启发式推理与形式化推理的边界。

4. Automated Planning: Theory and Practice - Malik Ghallab, Dana Nau, Paolo Traverso - Morgan Kaufmann - 自动规划领域的标准教材，三位作者以把规划问题统一抽象为"状态、行动、目标"三元组的讲法著称，是理解规划视界与重规划的最佳系统化读物。

5. Human Problem Solving - Allen Newell, Herbert A. Simon - Prentice-Hall - Newell 与 Simon 在这本奠基之作中首创手段-目的分析与"问题空间"概念，现代智能体的任务分解与子目标机制都可追溯到这套框架。

6. [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) - Yao et al., arXiv - ReAct 原始论文，本章 Thought-Action-Observation 三元组的直接出处，含完整的提示词示例。

7. [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601) - Yao et al., arXiv - Tree-of-Thoughts 原始论文，对应本章"想多深：单链还是分支"这一旋钮的极端形态。

8. [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) - Shinn et al., arXiv - 反思（Reflection）机制的代表性论文，演示如何用自然语言自我批评驱动错误恢复。

9. [Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning](https://arxiv.org/abs/2305.04091) - Wang et al., arXiv - 先规划后执行的提示范式论文，是本章 Plan-and-Execute 模式在提示词层面的直接对应。

10. [Reasoning models guide](https://platform.openai.com/docs/guides/reasoning) - OpenAI - 官方推理模型使用指南，说明何时该把"思考"交给内置推理能力的模型，对应本章"谁来想"的第四个旋钮。
