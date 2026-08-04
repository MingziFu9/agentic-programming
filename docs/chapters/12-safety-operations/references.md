---
title: 参考文献：安全与运维 Safety & Operations
description: 第 12 章精选参考文献——Wikipedia 概念条目、安全工程与 LLM 安全经典教材，以及 OWASP LLM Top 10、间接提示注入论文与护栏框架
---

# 参考文献 References

以下 10 条资料按"百科条目 → 经典教材 → 在线资源"组织，每条附一句话说明它与本章内容的关系。

1. [Prompt injection](https://en.wikipedia.org/wiki/Prompt_injection) - Wikipedia - 直接与间接提示注入的定义、典型案例与防御思路综述，是本章威胁模型的入口读物。

2. [Principle of least privilege](https://en.wikipedia.org/wiki/Principle_of_least_privilege) - Wikipedia - 最小权限原则的经典表述，对应本章工具权限设计与人工确认关卡的理论依据。

3. [Defense in depth (computing)](https://en.wikipedia.org/wiki/Defense_in_depth_%28computing%29) - Wikipedia - 纵深防御的多层控制思想，正是本章"提示词约束 + 程序关卡 + 运维兜底"叠加防御的架构原型。

4. Security Engineering: A Guide to Building Dependable Distributed Systems (3rd Edition) - Ross Anderson - Wiley - Anderson 以"安全是经济学问题"的分析框架闻名，用激励与对抗视角解释系统为何失败，是建立威胁建模直觉最有影响力的教材。

5. The Developer's Playbook for Large Language Model Security - Steve Wilson - O'Reilly Media - 作者作为 OWASP LLM Top 10 项目负责人，给出提示注入、敏感信息泄露等风险的逐项防御手册，与本章防御纵深一节的控制项几乎一一对应。

6. [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) - OWASP - 大模型应用十大风险清单，提示注入与敏感信息泄露位列前茅，是本章威胁枚举与安全审查的行业标准基线。

7. [Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection](https://arxiv.org/abs/2302.12173) - arXiv - 首次系统演示间接提示注入如何攻陷真实 LLM 集成应用，本章开篇"一封改写行为的邮件"正是这类攻击。

8. [Prompt injection attacks against GPT-3](https://simonwillison.net/2022/Sep/12/prompt-injection/) - Simon Willison - 命名并持续追踪提示注入问题的标志性博文，厘清"指令与数据混淆"的根因，是理解本章威胁不可绕过的一手材料。

9. [Adversarial Attacks on LLMs](https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/) - Lilian Weng - 系统梳理越狱、提示注入与投毒的攻击技术谱系，可与本章越狱与数据外泄两节对照阅读。

10. [NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails) - GitHub - NVIDIA 开源的可编程护栏框架，用 Colang 定义输入、输出与对话流规则，是本章 Guardrails 概念的可运行参照实现。
