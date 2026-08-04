---
title: 测验：评估与可观测性 Evaluation & Observability
description: 本章配套测验：10 道选择题，覆盖任务成功率、轨迹评估、LLM-as-Judge 与评分细则、黄金数据集与回归测试、A/B 测试、失败模式分析、追踪与 Span、调试日志与 Token 成本分析，标注布鲁姆层级并附答案解析
---

# Quiz: 评估与可观测性 Evaluation & Observability

通过以下问题检验你对本章内容的掌握程度。每题只有一个正确答案，展开答案可以看到解析、考察概念与对应的布鲁姆层级。

---

#### 1. 任务成功率（Task Success Rate）被称为所有评估指标的"北极星"，它的定义是什么？

<div class="upper-alpha" markdown>
1. 智能体每天成功处理的请求总量
2. 在黄金数据集上，智能体正确完成任务的比例
3. 用户满意度调查的平均得分
4. 模型输出通过语法与格式检查的比例
</div>

??? question "Show Answer"
    正确答案是 **B**。任务成功率是在黄金数据集上智能体正确完成任务的比例，是最顶层的指标——用户只关心任务有没有完成。它的坑全在"正确完成"的判定（尽量程序化校验）、样本量（至少 50 个起步，重要结论 100 个以上）与口径冻结（成功定义写成文档，任何人拿到都能复现判定结果）。

    **Concept Tested:** Task Success Rate

    **Bloom's Level:** Remember

    **See:** [评估与可观测性 Evaluation & Observability](index.md)

---

#### 2. 黄金数据集（Golden Dataset）的三个构建来源，按本章给出的优先级排序是什么？

<div class="upper-alpha" markdown>
1. 人工构造 → 真实日志 → 对抗样本
2. 对抗样本 → 人工构造 → 真实日志
3. 真实日志（尤其失败案例）→ 人工构造 → 对抗样本
4. 三者优先级完全相同，随机组合即可
</div>

??? question "Show Answer"
    正确答案是 **C**。三个来源按优先级：真实日志价值最高——上线后从生产轨迹中挖掘的真实案例，尤其失败案例，代表用户的真实分布；其次是人工构造的典型案例，覆盖主干流程；再次是对抗样本（模糊指令、缺参数、越权请求），它们决定系统的下限而不是上限。黄金数据集是活资产：持续回流新失败案例，且要防污染。

    **Concept Tested:** Golden Dataset

    **Bloom's Level:** Remember

    **See:** [评估与可观测性 Evaluation & Observability](index.md)

---

#### 3. 智能体某次任务的结果正确，为什么本章仍主张评估它的执行轨迹（Trajectory Evaluation）？

<div class="upper-alpha" markdown>
1. 存在"坏轨迹配好结果"——蒙对答案或绕十步弯路侥幸成功，这种"运气正确"掩盖着随时会爆的缺陷
2. 轨迹评估在任何情况下都比结果评估成本更低
3. 结果评估对开放性输出完全无效，只能评估轨迹
4. 评估轨迹可以直接提高下一次运行的成功率
</div>

??? question "Show Answer"
    正确答案是 **A**。只看结果会误判两种情况：坏轨迹配好结果（运气正确，缺陷随时会爆），以及好轨迹配坏结果（决策全程合理，是工具返回了错误数据，责任在环境）。轨迹评估检查每步工具选择、参数正确性、死循环征兆、步数与 Token 消耗、错误恢复策略，把"系统不好"变成"第几步的什么需要修"。

    **Concept Tested:** Trajectory Evaluation

    **Bloom's Level:** Understand

    **See:** [评估与可观测性 Evaluation & Observability](index.md)

---

#### 4. 报销助手把一张团建餐饮发票误判为"不符合政策"。轨迹显示：OCR 正常、LLM 推理自洽，但第 2 步政策检索用了"差旅住宿标准"作查询词。按轨迹归因，应该修的是哪一步？

<div class="upper-alpha" markdown>
1. 第 4 步的输出结论生成逻辑
2. 第 3 步的金额比对推理
3. 第 1 步的 OCR 识别准确率
4. 第 2 步的费用类别判定与检索查询生成——比如先强制做一次"发票类别判定"，再按类别选择检索查询
</div>

??? question "Show Answer"
    正确答案是 **D**。这是"结果错误但链条部分合理"的典型：工具执行无异常、推理链条自洽，失败发生在第 2 步的检索环节——费用类别识别错了，导致用住宿条款去审餐饮发票。只看最终结果你会去改结论判定的提示词，看了轨迹才知道要修的是费用分类这一步。轨迹评估的价值就体现在这种归因精度上。

    **Concept Tested:** Trajectory Evaluation

    **Bloom's Level:** Apply

    **See:** [评估与可观测性 Evaluation & Observability](index.md)

---

#### 5. 你配置好的 LLM 判官准备上线批量评分。按本章要求，上线前必须完成的步骤是什么？

<div class="upper-alpha" markdown>
1. 把判官模型换成与被测系统完全相同的模型，保证理解力一致
2. 抽 30–50 个样本让人和判官分别打分计算一致率；不达标先改细则、加 few-shot 示例，而不是直接用它的分数做决策
3. 让判官给自己出一套题做自测，自评及格即可
4. 把评分细则里的所有权重视为相等，消除人为偏差
</div>

??? question "Show Answer"
    正确答案是 **B**。判官上线前必须用人工标注校准：抽 30–50 个样本让人和判官分别打分，计算一致率——经验上低于八成时，先改细则、加 few-shot 示例，而不是把不可靠的判官分数当作决策依据。判官本身也需要被评估，这是新手最容易漏掉的一环。选项 A 反而会引入"自我偏好"偏差。

    **Concept Tested:** LLM-as-Judge

    **Bloom's Level:** Apply

    **See:** [评估与可观测性 Evaluation & Observability](index.md)

---

#### 6. 回归测试（Regression Testing）中，为什么每个样本要跑 3–5 次取多数结果，而不是跑一次？

<div class="upper-alpha" markdown>
1. 智能体输出是非确定的，单次运行没有统计意义；不多次采样，回归报告里全是噪声
2. 多跑几次可以摊薄 API 的单次调用价格
3. 模型有缓存机制，第一次运行的结果不可信
4. 多数运行能让模型逐渐"学会"正确答案
</div>

??? question "Show Answer"
    正确答案是 **A**。回归测试是传统 CI 思想在智能体领域的移植，但执行上有两处不同，第一处就是多次采样：因为非确定性，每个样本跑 3–5 次取多数结果或平均成功率，否则回归报告里全是噪声。第二处是阈值告警而非全绿——目标是"成功率不低于基线、单样本成本不超过上限"，可以"黄"，但不能比昨天更差。

    **Concept Tested:** Regression Testing

    **Bloom's Level:** Understand

    **See:** [评估与可观测性 Evaluation & Observability](index.md)

---

#### 7. A/B 测试跑满两周：新模型成功率从 82% 升到 88%，但平均延迟从 8 秒涨到 20 秒、单均 Token 成本翻倍、"等不及转人工"的比例明显上升。按本章原则，合理的决策是什么？

<div class="upper-alpha" markdown>
1. 成功率是北极星指标，立即全量上线新模型
2. 立即下线新模型，并且以后不再尝试升级
3. 保留旧模型处理常规单据，只在被判为"复杂单据"的分支上使用新模型
4. 延长实验直到成本自己降下来
</div>

??? question "Show Answer"
    正确答案是 **C**。智能体 A/B 测试的指标必须是三维的——质量、延迟、Token 成本缺一不可，且护栏指标（投诉率、人工接管率）要先于质量指标检查。本例中"转人工比例上升"是护栏恶化。正确结论是：评估数据的价值不在证明新东西好，而在告诉你它好在哪个子集上——常规单据留旧模型，复杂分支才上新模型。

    **Concept Tested:** A/B Testing Agents

    **Bloom's Level:** Apply

    **See:** [评估与可观测性 Evaluation & Observability](index.md)

---

#### 8. 为什么可观测性（Observability）对智能体系统比对传统软件更生死攸关？

<div class="upper-alpha" markdown>
1. 智能体系统的服务器数量更多，日志量更大
2. 智能体的代码行数通常比传统软件多一个量级
3. 传统软件本身不需要可观测性
4. 非确定性让"复现"基本失效——生产故障几乎不可能原样重演，唯一依靠就是当时记录下的完整现场
</div>

??? question "Show Answer"
    正确答案是 **D**。传统 bug 可以本地复现、打断点调试；智能体的生产故障——"上周三下午它给客户回了句莫名其妙的话"——几乎不可能原样重演，你唯一的依靠就是当时记录下的完整现场。没有可观测性，评估无米下锅，调试全靠占卜。传统三支柱（日志、指标、追踪）都适用，但每根柱子的内容都变了。

    **Concept Tested:** Observability

    **Bloom's Level:** Analyze

    **See:** [评估与可观测性 Evaluation & Observability](index.md)

---

#### 9. 关于 Trace 与 Span 的关系，哪种说法正确？

<div class="upper-alpha" markdown>
1. Trace 是整次任务的结构化调用树，Span 是树上一个有始有终、有名称有属性的操作节点
2. Span 是整次任务的调用树，Trace 是树上的节点
3. Trace 记录日志，Span 记录指标，二者互不相干
4. Trace 只记录失败任务，Span 只记录成功任务
</div>

??? question "Show Answer"
    正确答案是 **A**。追踪把一次任务从开始到结束的所有操作记录为一棵结构化调用树：Trace 是这棵树的整体，Span 是树上的节点——一段有始有终、有名称、有属性的操作。一次智能体执行的典型 Span 树：根 Span 是整次任务，下面嵌套 LLM Span（模型名、Token 数）、Tool Span（参数、耗时）与 Retriever Span。

    **Concept Tested:** Trace Spans

    **Bloom's Level:** Remember

    **See:** [评估与可观测性 Evaluation & Observability](index.md)

---

#### 10. 日志与追踪的分工是什么，二者靠什么缝合在一起？

<div class="upper-alpha" markdown>
1. 日志记录单次任务，追踪记录系统整体；靠时间戳缝合
2. 追踪回答"这次任务经历了什么"，日志回答"系统整体此刻在发生什么"；靠 trace_id 缝合
3. 两者记录同样的内容，保留其中一个即可
4. 日志给机器看，追踪给人看；靠用户 ID 缝合
</div>

??? question "Show Answer"
    正确答案是 **B**。追踪回答"这次任务经历了什么"（单次任务的调用树），日志回答"系统整体此刻在发生什么"（系统级事件流）。两者通过 `trace_id` 缝合——每条日志必须带 trace_id，否则日志与轨迹是两张皮，跨模块排查时对不上号。日志纪律还包括结构化优先（JSON 行）与级别区分度（生产开 INFO，排查时对单个 trace 临时开 DEBUG）。

    **Concept Tested:** Debug Logging

    **Bloom's Level:** Understand

    **See:** [评估与可观测性 Evaluation & Observability](index.md)
