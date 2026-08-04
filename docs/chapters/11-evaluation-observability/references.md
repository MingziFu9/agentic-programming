---
title: 参考文献：评估与可观测性 Evaluation & Observability
description: 第 11 章精选参考文献——Wikipedia 概念条目、AI 工程与谷歌软件工程经典教材，以及 LLM-as-Judge 论文、HELM、OpenTelemetry 等评估与追踪资源
---

# 参考文献 References

以下 10 条资料按"百科条目 → 经典教材 → 在线资源"组织，每条附一句话说明它与本章内容的关系。

1. [Observability (software)](https://en.wikipedia.org/wiki/Observability_%28software%29) - Wikipedia - 可观测性从控制论到软件系统的概念演进，界定日志、指标、追踪三类信号，对应本章可观测性半场。

2. [Regression testing](https://en.wikipedia.org/wiki/Regression_testing) - Wikipedia - 回归测试的目的与策略，是本章"改提示词不能弄坏旧场景"的黄金集回归机制的理论背景。

3. [A/B testing](https://en.wikipedia.org/wiki/A/B_testing) - Wikipedia - 受控对比实验的设计与统计基础，对应本章 A/B Testing Agents 的比较评估方法。

4. AI Engineering: Building Applications with Foundation Models - Chip Huyen - O'Reilly Media - Huyen 把评估提升为 AI 工程的一等公民，其对 LLM-as-Judge 适用边界与评估流水线的梳理被业界广泛引用，是本主题公认最清晰的教材化处理。

5. Software Engineering at Google - Titus Winters, Tom Manshreck, Hyrum Wright - O'Reilly Media - 书中阐明的 Hyrum's Law（任何可观察行为都会被人依赖）解释了为什么非确定性系统更需要黄金集回归，本章回归测试策略深受其启发。

6. [openai/evals](https://github.com/openai/evals) - GitHub - OpenAI 开源的评估框架与注册式题库格式，是搭建本章黄金数据集与自动化回归的可复用脚手架。

7. [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) - arXiv - 系统研究 LLM 评委的偏差（位置偏差、冗长偏好、自我偏好）与缓解方法，是本章 LLM-as-Judge 与评分细则设计的方法论来源。

8. [Holistic Evaluation of Language Models (HELM)](https://crfm.stanford.edu/helm/) - Stanford CRFM - 斯坦福的整体评估框架与公开榜单，示范如何多维度、场景化地组织基准测试，对应本章 Benchmark Suites 一节。

9. [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) - Hamel Husain - 主张从错误分析出发搭建三层评估（代码断言、模型评委、人工评审）的实践长文，与本章"先看失败案例再定指标"的流程一致。

10. [OpenTelemetry](https://opentelemetry.io) - CNCF - 云原生可观测性开放标准，定义 Trace、Span 与上下文传播规范，本章追踪与 Trace Spans 概念可直接映射到其实现。
