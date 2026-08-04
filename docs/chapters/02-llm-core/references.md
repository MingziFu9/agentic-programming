---
title: 参考文献：大语言模型核心 LLM Core
description: 与第 2 章直接相关的 10 条精选参考资料，含 Wikipedia 条目、经典教材与经过验证的在线资源
---

# 参考文献 References

以下 10 条资料按"百科条目 → 经典教材 → 在线资源"组织，每条附一句话说明它与本章内容的关系。

1. [Large language model](https://en.wikipedia.org/wiki/Large_language_model) - Wikipedia - 大语言模型的定义、训练谱系与能力概述，与本章"LLM、参数与推理"一节互为印证。

2. [Transformer (deep learning architecture)](https://en.wikipedia.org/wiki/Transformer_(deep_learning_architecture)) - Wikipedia - 主流 LLM 共同架构的权威综述，帮助理解"预测下一个 Token"这一机制的来源。

3. [Hallucination (artificial intelligence)](https://en.wikipedia.org/wiki/Hallucination_(artificial_intelligence)) - Wikipedia - 幻觉现象的定义、成因分类与缓解思路，对应本章对"模型为什么会编造事实"的机制解释。

4. Speech and Language Processing (3rd Edition) - Daniel Jurafsky, James H. Martin - Pearson - Jurafsky 与 Martin 以从分词、语言建模到 Transformer 的渐进式讲解著称，无需数学背景也能跟上，是 NLP 教学中被采用最广的表述路径。

5. Understanding Deep Learning - Simon J.D. Prince - MIT Press - Prince 以逐层拆解的原创图解讲解注意力机制与 Transformer，被普遍认为是对该主题最清晰的教材级阐释，适合想再深一步的读者。

6. [OpenAI Tokenizer](https://platform.openai.com/tokenizer) - OpenAI - 官方在线分词工具，把任意文本实时切成 Token，可亲手验证本章"中英文 Token 效率差异"的结论。

7. [tiktoken](https://github.com/openai/tiktoken) - OpenAI (GitHub) - 本章示例代码所用的 BPE 分词库，仓库含各编码方案的说明，是做 Token 成本实测的必备工具。

8. [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) - Jay Alammar - 被引用最广的 Transformer 可视化讲解，不碰矩阵推导也能建立注意力机制的工程直觉。

9. [Attention Is All You Need](https://arxiv.org/abs/1706.03762) - Vaswani et al., arXiv - Transformer 原始论文，本章"逐 Token 生成""注意力"等概念的源头文献，摘要与引言部分即可读懂主旨。

10. [OpenAI API Pricing](https://platform.openai.com/docs/pricing) - OpenAI - 官方按 Token 计费的实时价格表，是本章"输入输出分别计价"与成本估算练习的一手数据来源。
