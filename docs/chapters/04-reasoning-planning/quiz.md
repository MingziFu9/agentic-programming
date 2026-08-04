---
title: 测验：推理与规划 Reasoning & Planning
description: 检验你对 ReAct 模式、任务分解、Plan-and-Execute、规划视界、Tree-of-Thoughts、反思与错误恢复、推理模型等本章核心概念的掌握程度
---

# 测验：推理与规划 Reasoning & Planning

完成本章学习后，用这 10 道题检验你对智能体推理与规划的掌握程度。每题只有一个正确答案，点击"查看答案"可以看到解析、考查概念与布鲁姆层级。

---

#### 1. ReAct 模式的循环节拍——思考-行动-观察（Thought-Action-Observation）三元组——各环节的职责是？

<div class="upper-alpha" markdown>
1. 思考负责调用工具，行动负责分析局面，观察负责生成最终答案
2. 思考分析当前局面与打算，行动发起工具调用，观察把真实结果写回上下文
3. 思考生成最终报告，行动执行用户指令，观察记录系统日志
4. 思考、行动、观察分别由三个独立的模型各管一段
</div>

??? question "查看答案"
    The correct answer is **B**。三元组的分工是：Thought 用自然语言分析"我还缺什么信息、下一步做什么、为什么"；Action 发起一次工具调用，把打算变成对环境的真实操作；Observation 是工具返回的真实结果，写回上下文成为下一轮思考的事实基础。它是 Agent Loop 的一种具体实现——把"规划"显式化为自然语言 Thought。

    **Concept Tested:** Thought-Action-Observation / ReAct Pattern

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 2. 规划视界（Planning Horizon）由哪三个因素决定？

<div class="upper-alpha" markdown>
1. 模型的参数量、上下文窗口大小、API 速率限制
2. 任务的优先级、团队的人手、项目的截止日期
3. 提示词长度、示例数量、输出格式复杂度
4. 环境动态性、预测可靠性、重规划成本
</div>

??? question "查看答案"
    The correct answer is **D**。规划视界——一个计划值得向未来延伸多远——由三个因素决定：环境变化越快，远期假设失效越快，视界必须越短；对任务结构了解越深，计划可以伸得越远；Replan 本身消耗 Token 与时间，频繁重规划的长计划不如短计划。经验法则：视界不要超过你能可靠预测的范围。

    **Concept Tested:** Planning Horizon

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 3. 相比纯思维链（Chain-of-Thought），ReAct 能抑制幻觉的机制是什么？

<div class="upper-alpha" markdown>
1. 每一步思考都建立在工具返回的真实观察之上，而不是闭门造车
2. ReAct 使用更高档位的模型，幻觉天然更少
3. ReAct 强制要求模型用英文思考，减少了翻译引入的错误
4. ReAct 禁止使用多步推理，链条短了幻觉自然少
</div>

??? question "查看答案"
    The correct answer is **A**。纯思维链的结构性弱点是闭门造车：整个推理发生在模型内部，一环基于错误前提，后续每步都在错误上继续构建，链条越长幻觉放大越严重。ReAct 把推理与行动交织，Observation 是来自真实世界的事实而非模型的记忆，每个 Thought 都有了现实校验的锚点。链条并没有被取消，只是被接上了地面。

    **Concept Tested:** ReAct Pattern

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 4. 一个合格的子目标（Subgoal）必须满足什么条件？

<div class="upper-alpha" markdown>
1. 必须能在一个 Token 内描述清楚，便于模型记忆
2. 必须由人工编写，模型生成的子目标一律不可信
3. 自带完成判据，完成后能客观判定成败
4. 必须与其他子目标完全串行，不允许任何并行
</div>

??? question "查看答案"
    The correct answer is **C**。任务分解的三条硬标准是：可验证——每个子任务完成后能客观判定成败（"核完一张表"可判定，"了解一下情况"不可判定）；粒度合适——小到几次工具调用能推进，大到不必为每个动作开管理会议；依赖显式——先后与并行关系画出来。子目标设定的核心就是为执行设立自带完成判据的中间里程碑。

    **Concept Tested:** Task Decomposition / Subgoal Setting

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 5. 关于推理模型（Reasoning Models）的工程用法，下列哪项判断与本章一致？

<div class="upper-alpha" markdown>
1. 所有任务都应开启最高思考预算档位，质量永远优先
2. 数学、复杂代码与多约束规划任务适合推理模型；简单抽取任务开高档位只会更慢更贵
3. 使用推理模型时，提示词里必须保留"让我们一步步思考"来激活推理能力
4. 推理模型内部的思考过程可以直接作为审计依据
</div>

??? question "查看答案"
    The correct answer is **B**。推理模型用推理时计算（Test-Time Compute）换准确率：在数学与逻辑密集、复杂代码、多约束规划任务上有质的差距；但格式转换、信息抽取、简单问答开高档位只增加延迟与账单。提示词侧应删掉"一步步思考"、改为讲清条件与验收标准；且其内部思考仍不可当审计依据——审计靠 Trace 与工具日志。

    **Concept Tested:** Reasoning Models

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 6. 你要做一个批量数据迁移智能体：源表结构固定、迁移规则明确、全程约两百张表。按本章的规划模式选型，最合适的是？

<div class="upper-alpha" markdown>
1. 反应式规划（Reactive Planning），每步纯按最新观察即时决定
2. Tree-of-Thoughts，对每张表做全量分支搜索
3. 纯思维链，一次性推理出全部迁移步骤后照做
4. Plan-and-Execute：先生成覆盖全程的计划逐步执行，发现实质偏差时重规划
</div>

??? question "查看答案"
    The correct answer is **D**。静态、结构化任务——环境稳定、任务结构可预测——适合 Plan-and-Execute，长计划能摊薄每步的决策开销，偏差时再 Replan。反应式规划适合动态、探索性任务，用在长周期任务上正是开篇"原地打转"事故的根源；ToT 适合解空间大且中间态可评估的问题，两百张表全量成树会让 Token 失控；纯思维链则缺乏对真实环境的校验。

    **Concept Tested:** Plan-and-Execute

    **Bloom's Level:** 应用 Apply

    **See:** [本章正文](./index.md)

---

#### 7. 你要为报告生成智能体加一个反思（Reflection）环节。下列哪种设计最可能真正提升质量？

<div class="upper-alpha" markdown>
1. 生成报告后，用脚本核对文中引用的数字与数据源是否一致，不一致则带校验证据让模型修订
2. 生成报告后，追问模型"你确定吗？请再仔细检查一遍"，直到它确认无误
3. 生成报告后，把报告原样再发给模型三次，取出现次数最多的版本
4. 提高反思循环的轮数上限，让模型有充足的时间自我完善
</div>

??? question "查看答案"
    The correct answer is **A**。有效的反思循环必须有接地（Grounding）的外部校验信号：代码任务的测试输出、数据任务的校验器、工具的结构化错误。让模型对着自己的答案问"你确定吗"，它没有获得任何新信息、只是在重新采样，常常把对的改成错的。批评要基于校验证据生成，预算要有限——轮数上限救不了没有外部信号的反思。

    **Concept Tested:** Reflection / Self-Critique

    **Bloom's Level:** 应用 Apply

    **See:** [本章正文](./index.md)

---

#### 8. 客服智能体按"订单号"查询物流连续三次返回空结果。按错误恢复（Error Recovery）的分类与处方，正确的处理是？

<div class="upper-alpha" markdown>
1. 瞬时错误：原地等待并指数退避重试同一查询
2. 目标性错误：立即停止，告知用户任务无解
3. 策略错误：换查询方式（如改按手机号查）或回溯检查点重新决策
4. 不属于任何错误类型，应直接由模型推断物流状态并回复用户
</div>

??? question "查看答案"
    The correct answer is **C**。连续空结果、校验失败、重复动作是策略错误的典型信号——方向或方法可能走错了，处方是换策略、换工具、回溯到上一个检查点重新决策。瞬时错误（超时、限流）才用退避重试；目标性错误（权限不足、需求矛盾）才停止升级。尤其不能选 D：查不到数据时凭推断作答，正是第 2 章讲的"编造状态"型幻觉。

    **Concept Tested:** Error Recovery

    **Bloom's Level:** 应用 Apply

    **See:** [本章正文](./index.md)

---

#### 9. 回顾本章开篇事故：报表核查智能体在第 2 张表发现微小差异后反复重查，四十分钟只核完 3 张表。从"思考结构"角度分析，根因是？

<div class="upper-alpha" markdown>
1. 模型的数学能力不足，无法判断两个数字是否相等
2. 缺乏任务分解与子目标清单，智能体只看得见眼前、看不见全程
3. max_steps 参数设置过小，循环被过早熔断
4. 工具调用速度太慢，大部分预算耗在了等待上
</div>

??? question "查看答案"
    The correct answer is **B**。这个智能体从来没有一份"核查清单"：不知道总共要核 12 张表，也没有"这张核完就划掉"的概念，只是对最新一条观察做即时反应。它缺的不是能力，而是任务分解——有了清单，发现差异只会记进清单继续往下走。这也说明为什么大多数生产系统落在光谱中间：先定粗粒度子目标清单，每项内部用反应式小循环推进。

    **Concept Tested:** Task Decomposition / Reactive Planning

    **Bloom's Level:** 分析 Analyze

    **See:** [本章正文](./index.md)

---

#### 10. Tree-of-Thoughts 在 24 点游戏这类问题上收益巨大，但本章建议工程上"只对关键决策点做局部分支"。其根本原因是？

<div class="upper-alpha" markdown>
1. 思维树只能处理数字类游戏，无法泛化到文本任务
2. 分支搜索会污染上下文窗口，导致模型忘记原始任务
3. 思维树的实现代码过于复杂，维护成本高于收益
4. 模型调用次数随树节点数膨胀，全任务成树会让 Token 开销达到单链的数十倍
</div>

??? question "查看答案"
    The correct answer is **D**。ToT 的收益来自多分支探索——对"单步错、全盘错"且中间状态可评估的问题是数量级提升；但账单同样可观：k 个分支、深度 d 的树，调用次数随节点数膨胀。务实的折中是局部使用：方案设计阶段出 3 个候选互相评估，选定后回到单链执行——"多方案对比再执行"本质上就是深度为 1 的微型 ToT。

    **Concept Tested:** Tree-of-Thoughts

    **Bloom's Level:** 分析 Analyze

    **See:** [本章正文](./index.md)
