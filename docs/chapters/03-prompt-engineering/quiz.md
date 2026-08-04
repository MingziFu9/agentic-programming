---
title: 测验：提示词工程 Prompt Engineering
description: 检验你对指令设计、零样本/少样本提示、角色人设、输出格式控制、思维链、提示词链与提示词评估等本章核心概念的掌握程度
---

# 测验：提示词工程 Prompt Engineering

完成本章学习后，用这 10 道题检验你对提示词工程的掌握程度。每题只有一个正确答案，点击"查看答案"可以看到解析、考查概念与布鲁姆层级。

---

#### 1. 一份发给模型的完整输入，在工程上可解剖为哪五个组成部分？

<div class="upper-alpha" markdown>
1. 模型、参数、数据、算法、算力
2. 问候语、正文、结尾、签名、附件
3. 角色与身份、任务指令、上下文数据、示例、输出规格
4. 训练集、验证集、测试集、评估集、发布集
</div>

??? question "查看答案"
    The correct answer is **C**。提示词的五部分解剖是：角色与身份（模型以什么立场工作）、任务指令（要它做什么，是核心）、上下文数据（本次任务的动态信息）、示例（期望行为的示范）、输出规格（结果必须长什么样）。这个解剖视角的价值在于：出问题时能分清是哪一块坏了，而不是面对一锅粥无从改起。

    **Concept Tested:** Prompt Engineering

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 2. 零样本提示（Zero-Shot Prompting）与少样本提示（Few-Shot Prompting）的区别是？

<div class="upper-alpha" markdown>
1. 前者不给任何示例直接下达任务，后者附上几个"输入—期望输出"示范
2. 前者使用轻量档模型，后者使用旗舰档模型
3. 前者用于英文任务，后者用于中文任务
4. 前者每次只问一个问题，后者把多个问题合并成一次请求
</div>

??? question "查看答案"
    The correct answer is **A**。零样本提示不给任何示例、直接下达任务；少样本提示在提示词里附上几个"输入—期望输出"的示范，让模型照猫画虎。工程纪律是：零样本永远先做基线，跑出明确的失败模式后再决定是否补示例——因为示例的每个 Token 都在每次请求里重复计费，且示例质量差反而会带偏模型。

    **Concept Tested:** Zero-Shot Prompting / Few-Shot Prompting

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 3. 思维链（Chain-of-Thought, CoT）这种提示技术的做法是？

<div class="upper-alpha" markdown>
1. 把多个模型的输出串联起来投票
2. 将一份提示词拆成多个顺序执行的调用
3. 用思维导图格式重写系统提示词
4. 要求模型在给出最终答案之前，先显式生成中间推理步骤
</div>

??? question "查看答案"
    The correct answer is **D**。思维链要求模型先显式生成中间推理步骤再给答案。机制上，模型逐 Token 生成，先写出的推理文字会成为后续生成的上下文——相当于"把草稿打在明处"。它对多步推理类任务有效，但代价是输出 Token 带来的成本与延迟，且展示的"思考过程"可能是事后合理化的表演，不能当作审计依据。

    **Concept Tested:** Chain-of-Thought

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 4. 提示词版本管理（Prompt Versioning）的核心实践是？

<div class="upper-alpha" markdown>
1. 把提示词当作代码制品：存文件进 Git、带版本号与变更日志、变更走评审、可回滚
2. 把最新版提示词贴在团队群聊置顶，方便所有人随时查看
3. 为每份提示词申请软件著作权，明确知识产权归属
4. 每次修改提示词后重训模型，让模型记住新指令
</div>

??? question "查看答案"
    The correct answer is **A**。提示词版本管理把提示词当代码制品对待：模板文件进 Git 仓库作为唯一权威来源（不存聊天记录）、用语义化版本或日期戳命名、变更写清"为什么改"、diff 走评审、生产环境支持快速回滚。它解决"知道改了什么"，但解决不了"改得对不对"——后者要靠提示词评估。

    **Concept Tested:** Prompt Versioning

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 5. 按照指令设计（Instruction Design）的原则，下列哪条指令的写法最合格？

<div class="upper-alpha" markdown>
1. "把告警分析得专业一点，写得详细些"
2. "全面检查一下日志，看看有没有问题，顺便优化措辞"
3. "逐条检查日志，列出所有 ERROR 条目并按时间排序，每条附一行可能原因；未发现则输出'日志无异常'"
4. "你是顶级专家，请用你全部的能力处理这份日志"
</div>

??? question "查看答案"
    The correct answer is **C**。合格的指令要动词开头、对象明确、标准可校验，一条指令只要求一件事，约束必须带判据，并给出兜底路径。C 同时满足：动作具体（逐条检查、列出、排序）、判据明确（ERROR 条目、一行原因）、有兜底（"未发现则输出日志无异常"）。A 的"专业""详细"无判据，B 混杂多个要求且无定义，D 是角色堆砌。

    **Concept Tested:** Instruction Design

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 6. 为什么负向指令（Negative Instructions，"不要 X"式）的效果普遍弱于正向指令？

<div class="upper-alpha" markdown>
1. 模型要避免 X 得先表征 X，禁令反而强化了 X 的显著性，且没说该做什么
2. 模型的训练数据中从不出现否定句，因此无法理解禁令
3. 负向指令会被平台的安全过滤机制直接删除
4. 负向指令占用的 Token 是正向指令的两倍，成本上不划算
</div>

??? question "查看答案"
    The correct answer is **A**。负向指令弱的原因有三：模型要避免 X 得先在内部表征 X，禁令反而强化了 X 的显著性；禁令只说"不"、没说"该做什么"，留下的真空由模型自由填补；禁令堆多了互相稀释权重。改写法则是"负转正"，如"不要啰嗦"改为"不超过 300 字"。涉及权限与资金的安全禁令则绝不能只写在提示词里。

    **Concept Tested:** Negative Instructions

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 7. 角色提示（Role Prompting，如"你是一名资深 SRE"）的真实作用机制是？

<div class="upper-alpha" markdown>
1. 为模型临时加载该领域的专业知识库
2. 提高模型的推理温度，让输出更有专家风范
3. 触发模型的权限提升，使其可以调用更多工具
4. 调用训练语料中该类专家的表达模式，校准词汇、关注点与文体，但不赋予新知识
</div>

??? question "查看答案"
    The correct answer is **D**。角色提示并不赋予模型新知识，它做的是调用已有的表达模式——把模型的词汇、关注点与文体校准到训练语料里这类专家的典型样子。因此它对"怎么写"（风格、详略、视角）影响显著，对"写什么"（事实、逻辑）影响有限。指望角色让模型变成它不懂领域的专家，是幻觉的另一个入口。

    **Concept Tested:** Role Prompting / Persona Design

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 8. 做上下文注入（Context Injection）时，为什么要把稳定内容（指令）放前、变动内容（数据）放后？

<div class="upper-alpha" markdown>
1. 模型只读取提示词的前半部分，后半部分会被忽略
2. 相同的前缀能吃到平台的缓存折扣，降低多轮请求的成本
3. 变动内容放在末尾可以防止模型产生幻觉
4. 这是各家 API 的硬性协议要求，顺序错了请求会被拒绝
</div>

??? question "查看答案"
    The correct answer is **B**。平台对"短时间内重复出现的相同输入前缀"提供缓存折扣。智能体的提示词是运行时拼装的，把固定的指令放前、每轮都变的数据放后，前缀就能在多轮请求间保持稳定、持续命中缓存——在 Agent Loop 里这笔折扣相当可观。另外两条注入纪律是：数据一律放进分隔符围起的数据区，注入前做清洗与长度裁剪。

    **Concept Tested:** Context Injection

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 9. 团队评审时发现系统提示词里写着"不要遗漏重要告警，不要写得啰嗦"。按"负转正"法则，最合适的改写是？

<div class="upper-alpha" markdown>
1. 保留原文，但把两条禁令加粗标红以示重要
2. 改为"请竭尽全力做到既全面又简洁"
3. 改为"每条 ERROR 级告警必须出现在报告中；报告正文不超过 300 字"
4. 直接删除这两条，约束越少模型发挥越好
</div>

??? question "查看答案"
    The correct answer is **C**。"负转正"要求把每条禁令翻译成可校验的正向要求："不要遗漏重要告警"改为"每条 ERROR 级告警必须出现，无则写明"；"不要啰嗦"改为"正文不超过 300 字"。A 只是强化禁令形式，失效机制不变；B 换了说法但仍然没有判据；D 放弃了本该存在的约束，会引入新的不确定性。

    **Concept Tested:** Negative Instructions

    **Bloom's Level:** 应用 Apply

    **See:** [本章正文](./index.md)

---

#### 10. 某次提示词改版后评估显示：50 条样例的平均分从 82 涨到 88，但 5 条最难样例里有 2 条从对变错。按本章的评估方法论，这次变更应如何决策？

<div class="upper-alpha" markdown>
1. 应当上线，因为平均分上升了 6 分，收益明确
2. 不应上线，"平均分涨但最难样例挂"的变更在生产上往往是倒退
3. 应当上线，难样例本来就会错，不必纳入评估
4. 无法决策，因为 50 条样例的规模太小，评估结果不可信
</div>

??? question "查看答案"
    The correct answer is **B**。评估纪律要求按维度对比决策，而不是看总分拍脑袋：要看改好在哪些样例、改坏在哪些样例。最难样例对应的是生产上代价最高的场景，"平均分涨了但最难样例挂了"的变更往往是倒退。这与第 2 章模型选型"用最难样例定下限"的思路一脉相承——评估集的价值恰恰在硬案例上。

    **Concept Tested:** Prompt Evaluation

    **Bloom's Level:** 分析 Analyze

    **See:** [本章正文](./index.md)
