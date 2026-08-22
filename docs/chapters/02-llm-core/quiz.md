---
title: 测验：大语言模型核心 LLM Core
description: 检验你对 Token、上下文窗口、温度与采样、幻觉、训练谱系、延迟定价与模型选型等本章核心概念的掌握程度
---

# 测验：大语言模型核心 LLM Core

完成本章学习后，用这 15 道题检验你对大语言模型核心概念的掌握程度。每题只有一个正确答案，点击"查看答案"可以看到解析、考查概念与布鲁姆层级。

---

#### 1. Token 在大语言模型中的角色是？

<div class="upper-alpha" markdown>
1. 模型厂商发放的 API 访问密钥
2. 一次请求允许的最大对话轮数
3. 模型训练时使用的GPU时长单位
4. 模型处理文本的基本单位，计费与容量限制都按它计算
</div>

??? question "查看答案"
    The correct answer is **D**。Token 是模型处理文本的基本单位，可以理解为"模型的字"。文本进入模型前先经分词（Tokenization）切成 Token 序列；厂商按 Token 计费，上下文窗口按 Token 限量。它与 API 密钥、对话轮数、算力单位完全是不同层面的概念。

    **Concept Tested:** Token

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 2. 关于上下文窗口（Context Window），下列哪项描述是准确的？

<div class="upper-alpha" markdown>
1. 它是模型单次请求能处理的 Token 总量上限，输入与输出共享这一个额度
2. 它是模型单次响应允许输出的最大 Token 数，与输入长度无关
3. 它是模型训练语料的总规模，训练结束后固定不变
4. 它是模型可以同时服务的用户会话数量上限
</div>

??? question "查看答案"
    The correct answer is **A**。上下文窗口是单次请求能处理的 Token 总量，关键之处在于输入与输出共享同一额度：128K 的窗口里输入塞进 120K，留给输出的就只剩 8K。本章开头"JSON 断在半截"的故障，根因正是团队没有给输出预留空间。窗口要当内存管理，而不是当硬盘使用。

    **Concept Tested:** Context Window

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 3. 首字延迟（Time to First Token, TTFT）指的是？

<div class="upper-alpha" markdown>
1. 模型生成最后一个 Token 所需的时间
2. 从发出请求到收到第一个 Token 的时间，主要由输入长度决定
3. 模型加载到显存中所需要的启动时间
4. 用户输入第一个字符到按下发送键的时间
</div>

??? question "查看答案"
    The correct answer is **B**。延迟要拆成两部分：首字延迟是从发出请求到收到第一个 Token 的时间，主要由输入长度决定——输入越长，模型"读题"越久；之后每个 Token 的产出速率是生成速度。TTFT 决定用户"感觉快不快"，这是流式输出能大幅降低等待感的原因。

    **Concept Tested:** Latency

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 4. 幻觉（Hallucination）的准确定义是？

<div class="upper-alpha" markdown>
1. 模型在温度过高时产生的乱码输出
2. 模型拒绝回答用户问题的行为
3. 模型生成看似合理、语气自信、但事实错误的内容
4. 模型逐字复述训练数据中的原文段落
</div>

??? question "查看答案"
    The correct answer is **C**。幻觉是模型生成看似合理、语气自信但事实错误的内容。它是结构性属性而非偶发 bug：模型的优化方向是"像"而不是"对"，遇到训练数据稀缺的领域时，它会凭统计印象造一个最像样的答案，而且它没有"怀疑"自己的机制。工程态度是设计让幻觉无法造成损失的系统。

    **Concept Tested:** Hallucination

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 5. 为什么让模型数"strawberry 里有几个 r"这类任务容易失败？

<div class="upper-alpha" markdown>
1. 模型按 Token 而非字母看待文本，"字母 r"不直接出现在它的输入视野里
2. 模型的词汇表中没有草莓相关的词汇
3. 这类问题的系统提示词写法有误，模型无法激活计数模式
4. 模型的上下文窗口太小，装不下整个单词
</div>

??? question "查看答案"
    The correct answer is **A**。人类按字母思考，模型按 Token 思考："strawberry"在分词后被切成几段，"字母 r"从来不在它的输入视野里直接出现。类似的还有比较长数字、精确还原无意义字符串等。理解分词后就不会把这类失败误判为"模型不行"，而是换个表述——比如让它先把字符串逐字符拆开再数。

    **Concept Tested:** Tokenization

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 6. 关于温度（Temperature）与 Top-P 采样（Top-P Sampling）的工程用法，本章给出的建议是什么？

<div class="upper-alpha" markdown>
1. 两个旋钮必须同时精细调节，才能得到稳定的输出
2. Top-P 只用于创意写作，温度只用于事实问答
3. 温度越高输出越保守，温度越低输出越发散
4. 两者都在削尾部候选，工程惯例是固定 Top-P、只用温度调节
</div>

??? question "查看答案"
    The correct answer is **D**。温度和 Top-P 都在压缩低概率候选的出场机会，同时拧两个旋钮会让行为难以预测，惯例是固定 Top-P 为 1（或 0.95），只用温度调节。方向也要记对：温度越低分布越尖锐、输出越稳妥；温度越高分布越平、输出越发散。任务决定档位：信息抽取用低温，头脑风暴才用高温。

    **Concept Tested:** Temperature / Top-P Sampling

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 7. 为什么 Token 定价中输出的单价通常是输入的数倍？

<div class="upper-alpha" markdown>
1. 因为输出的文本质量更高，厂商按质量分级收费
2. 因为读输入可以并行处理，写输出必须逐字串行，算力占用完全不同
3. 因为输出 Token 经过了额外的安全审核环节
4. 因为输出部分不享受缓存折扣，所以账面价格更高
</div>

??? question "查看答案"
    The correct answer is **B**。不对称定价的根源在推理机制里：处理输入时整段文本可以并行计算，生成输出却必须逐词串行——每算一次只产出下一个片段，再拼回输入继续算。这同时解释了为什么长回复比长输入更拖总延迟。顺带一提，输入重复前缀通常有缓存折扣，方向与 D 说的相反。

    **Concept Tested:** Token Pricing

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 8. 预训练（Pretraining）与指令微调（Instruction Tuning）的关系是？

<div class="upper-alpha" markdown>
1. 两者是互相替代的训练路线，厂商只选其一
2. 指令微调在先、预训练在后，先学会对话再补充知识
3. 预训练产出"续写机器"式的基座模型，指令微调在此基础上让它学会听从指令回答问题
4. 预训练只教模型英文，指令微调负责教其他语言
</div>

??? question "查看答案"
    The correct answer is **C**。预训练让模型在海量文本上学"预测下一个 Token"，产出的基座模型（Base Model）本质是续写机器：你问它问题，它可能续写十个相关问题。指令微调用"指令—好回答"样本继续训练，让它学会把输入当成要执行的指令。工程推论：模型仓库里同名模型选 instruct 变体，并记住知识有截止时间。

    **Concept Tested:** Pretraining / Instruction Tuning

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 9. 你要为智能体的工具调用生成参数（如 API 的查询字段），错一个字符工具就报错。按本章的温度档位建议，应该选择？

<div class="upper-alpha" markdown>
1. 低温度（0 到 0.3），正确性优先
2. 中档温度（0.5 到 0.8），保持灵活
3. 高温度（0.8 到 1.2），鼓励探索参数组合
4. 随机温度，让每次调用的参数略有不同以分散风险
</div>

??? question "查看答案"
    The correct answer is **A**。任务决定温度档位：信息抽取、分类、工具调用的参数生成对正确性要求极高——参数错一个字符工具就报错——应选低温度（0 到 0.3）。中档温度适合报告写作与日常对话，高温度只用于头脑风暴与创意文案。还要注意：温度 0 也不保证跨请求绝对一致，断言输出性质而非全等的原则不变。

    **Concept Tested:** Temperature

    **Bloom's Level:** 应用 Apply

    **See:** [本章正文](./index.md)

---

#### 10. 开头案例中"API 账单是预估的八倍"，从成本结构分析，其根本机制是？

<div class="upper-alpha" markdown>
1. 团队误选了旗舰档模型，单价本身是预估的八倍
2. 输出单价高于输入单价，团队没有注意到这个差异
3. 三份完整工单在 20 轮循环中被重复支付，输入累积使总成本加速增长
4. 平台对并发请求收取了惩罚性费用，高峰期账单激增
</div>

??? question "查看答案"
    The correct answer is **C**。智能体是循环的：一个任务跑 20 轮，每轮请求都要为输入部分的每一个 Token 付费，而历史在累积、输入逐轮增长，总成本是这条增长曲线的积分。三份完整工单被塞进了每一轮，等于重复支付了 20 次。修复的关键不是换便宜模型，而是减少每轮重复输入——这比单价差异（B）的影响大得多。

    **Concept Tested:** Token Pricing / 智能体成本结构

    **Bloom's Level:** 分析 Analyze

    **See:** [本章正文](./index.md)

---

#### 11. 本章说"推理（Inference）是无状态的"，其含义是？

<div class="upper-alpha" markdown>
1. 模型在生成过程中不保存任何中间计算结果
2. 模型本身不"记得"你上次说过什么，每次请求都必须把需要的全部背景重新交给它
3. 模型的输出不受输入内容影响，每次都独立随机生成
4. 模型部署时不允许保存任何用户数据，否则违反合规要求
</div>

??? question "查看答案"
    The correct answer is **B**。无状态指模型本身不保留任何会话记忆："对话记忆"的实现没有任何魔法，靠的是每次请求都把系统指令、对话历史、检索到的资料、工具返回统统拼成一大段文本重新喂给模型——这正是上下文窗口一节的源头。选项 A 混淆了计算过程与会话记忆；C 错在输出当然由输入决定；D 是合规话题，与推理机制无关。

    **Concept Tested:** Inference

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 12. 关于系统提示词（System Prompt），下列哪项理解是准确的？

<div class="upper-alpha" markdown>
1. 它只在会话的第一轮请求中生效，之后模型就"记住"了它
2. 它是具有强制力的安全边界，涉及权限的判断写在里面就万无一失
3. 它对用户可见，主要用于向用户说明机器人的功能范围
4. 它由开发者设定、每轮请求都被完整重读，是调行为的第一控制接口，但只是约定而非法律
</div>

??? question "查看答案"
    The correct answer is **D**。系统提示词由开发者设定、对用户通常不可见，用来规定模型的身份、任务边界、语气与输出规则。因为推理无状态，它在每一轮请求里都被完整重读，每个字都占用窗口、产生费用。它是智能体的第一控制接口——改动模型或架构之前，调行为先改它；但它是约定不是法律，精心构造的用户输入仍可能突破它，涉及权限与资金的判断绝不能只写在提示词里。A 错在"只生效一次"，B 错在把约定当成安全边界，C 错在可见性。

    **Concept Tested:** System Prompt

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 13. 严格级的结构化输出（Schema 约束）能保证什么、不能保证什么？

<div class="upper-alpha" markdown>
1. 保证字段名、类型、必填项合规，但不保证"写完"——输出长度上限仍可能把 JSON 截断
2. 保证输出内容事实正确，但不保证字段名与类型合规
3. 保证 JSON 一定完整写完，但不保证字段名符合业务约定
4. 同时保证结构合规与内容完整，可以省掉解析侧的校验代码
</div>

??? question "查看答案"
    The correct answer is **A**。Schema 约束在采样层面直接禁止会产生非法结构的 Token，从机制上保证字段名、类型、必填项全部合规；但它保证"合规"不保证"写完"——Token 用尽时 JSON 照样断在半截。因此解析侧仍需做好两件事：解析失败要能识别并按需重试，以及为输出预留足够的 Token 预算。B 把幻觉问题与结构问题混为一谈，C 恰好说反，D 正是本章反对的偷懒姿态。

    **Concept Tested:** Structured Output

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 14. 本章为什么反对"用公开 benchmark 分数替代自己的评估"？

<div class="upper-alpha" markdown>
1. 因为公开榜单的分数普遍被厂商刷高，完全不可信
2. 因为跑一遍 benchmark 需要付费 API，成本太高不划算
3. 因为榜单测的是通用能力，而你的业务有自己的输入分布与自己的最难样例
4. 因为 benchmark 只测英文能力，对中文业务没有参考价值
</div>

??? question "查看答案"
    The correct answer is **C**。榜单测的是通用能力，你的业务有自己的输入分布、自己的最难样例——选型要回答的是"这个模型在我的任务上行不行"。本章给出的最小实践是：收集 20 个真实历史任务（含 5 个已知最难的），候选模型各跑一遍、人工比对，这个小实验花一下午，比读一周评测文章更能指导选型。A 的"完全不可信"过于绝对，B 与 D 都不是本章给出的理由。

    **Concept Tested:** Model Selection

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 15. 你的智能体包含两类步骤：高频的意图识别（每天数万次）与低频的最终综合汇报（每天几次、面向高管）。按本章"按步骤分级"的选型方法，最合理的组合是？

<div class="upper-alpha" markdown>
1. 全部步骤统一用旗舰档，保证整体质量不出任何差错
2. 意图识别用轻量档、综合汇报用旗舰档，按步骤难度匹配档位
3. 全部步骤统一用轻量档，把成本压到最低
4. 意图识别用旗舰档、综合汇报用轻量档，因为前者调用量更大
</div>

??? question "查看答案"
    The correct answer is **B**。智能体一个任务里的不同步骤难度差异巨大：意图识别输出空间小、能力要求低、量大要求便宜，轻量档足够可靠；面向高管的最终综合汇报低频高价值、质量优先，值得旗舰档。全局一档要么浪费预算（A），要么在关键步骤翻车（C）；D 把档位与难度完全配反——分级的依据是步骤的难度与出错代价，而不是调用量大小。

    **Concept Tested:** Model Capability Tiers

    **Bloom's Level:** 应用 Apply

    **See:** [本章正文](./index.md)
