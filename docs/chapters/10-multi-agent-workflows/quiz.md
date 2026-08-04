---
title: 测验：多智能体与工作流 Multi-Agent & Workflows
description: 本章配套测验：10 道选择题，覆盖路由、顺序流水线、并行化、评估-优化器四大工作流模式，编排-工作者、监督者、层级团队、对等网络、黑板五种编排架构，以及通信、辩论与共识机制，标注布鲁姆层级并附答案解析
---

# Quiz: 多智能体与工作流 Multi-Agent & Workflows

通过以下问题检验你对本章内容的掌握程度。每题只有一个正确答案，展开答案可以看到解析、考察概念与对应的布鲁姆层级。

---

#### 1. 路由模式（Router Pattern）的核心机制是什么？

<div class="upper-alpha" markdown>
1. 把任务分解为固定的串行步骤，逐步执行
2. 让多个智能体对同一任务投票取共识
3. 生成器产出结果，评估器打分反馈，循环修订直到达标
4. 用一个分类器步骤先判断输入的类别，再把任务分发到对应的专用处理分支
</div>

??? question "Show Answer"
    正确答案是 **D**。路由模式用分类器（一次轻量 LLM 调用或确定性规则）先判断输入类别，再分发到专用处理分支。选项 A 是顺序流水线，选项 B 是并行化的投票形态，选项 C 是评估-优化器。路由的价值不只是分发，更是隔离：每个专用智能体只携带本领域的工具与知识，行动空间收敛直接降低出错面。

    **Concept Tested:** Router Pattern

    **Bloom's Level:** Remember

    **See:** [多智能体与工作流 Multi-Agent & Workflows](index.md)

---

#### 2. 并行化模式（Parallelization Pattern）的两种常见形态是什么？

<div class="upper-alpha" markdown>
1. 流水线与路由
2. 分片（sectioning）与投票（voting）
3. 编排与监督
4. 辩论与裁决
</div>

??? question "Show Answer"
    正确答案是 **B**。并行化把任务拆成可同时执行的子任务再由聚合步骤合并结果，两种形态：分片——同一任务的不同切片并行处理（如五个竞品的监控同时跑），服务于速度；投票——同一任务并行跑多次取共识（如三个智能体独立审查同一段代码），服务于质量与可靠性。

    **Concept Tested:** Parallelization Pattern

    **Bloom's Level:** Remember

    **See:** [多智能体与工作流 Multi-Agent & Workflows](index.md)

---

#### 3. 顺序流水线（Sequential Pipeline）与编排-工作者模式（Orchestrator-Workers）都能分解任务，二者的关键区别是什么？

<div class="upper-alpha" markdown>
1. 流水线的步骤是预设固定的；编排-工作者的任务分解是运行时动态决定的，可根据中间结果追加或修改子任务
2. 流水线只能用确定性代码实现，编排-工作者只能用 LLM 实现
3. 流水线不能并行执行，编排-工作者必须并行执行
4. 流水线没有中心节点，编排-工作者有两个中心节点
</div>

??? question "Show Answer"
    正确答案是 **A**。流水线把任务分解为固定的串行步骤，每步输出作为下一步输入，步骤之间用确定性代码衔接；编排-工作者设置一个中心编排智能体，在运行时动态分解任务、分派工作者，看到中间结果后可以追加、修改子任务。前者是八成的业务任务的默认起点，后者适合深度研究这类分解无法预设的场景。

    **Concept Tested:** Orchestrator-Workers

    **Bloom's Level:** Understand

    **See:** [多智能体与工作流 Multi-Agent & Workflows](index.md)

---

#### 4. 客服入口要把"账单问题""技术故障""退款请求"三类用户消息分流到专用智能体。用路由模式实现时，下列哪种做法最能体现本章强调的收益？

<div class="upper-alpha" markdown>
1. 给每个专用智能体挂上全部三个领域的工具，保证它什么都能处理
2. 用最贵的旗舰模型做分类，保证分类准确率万无一失
3. 每个专用智能体只携带本领域的工具与知识；分类环节用便宜的小模型，处理环节再用旗舰模型
4. 让用户先自己在菜单里选好类别，再进入对话流程
</div>

??? question "Show Answer"
    正确答案是 **C**。路由的两个核心收益：一是隔离——技术故障智能体根本不需要看到账单系统的 API，行动空间收敛直接降低出错面；二是成本分级——判断类别用便宜的小模型，处理环节再用旗舰模型，成本结构立刻健康。选项 A 拆掉了隔离价值，选项 B 把成本花在了最不该花的地方，选项 D 用人工代替了路由。

    **Concept Tested:** Router Pattern

    **Bloom's Level:** Apply

    **See:** [多智能体与工作流 Multi-Agent & Workflows](index.md)

---

#### 5. 评估-优化器（Evaluator-Optimizer）循环容易"原地打转"，本章强调的防打转设计是什么？

<div class="upper-alpha" markdown>
1. 让生成器和评估器使用同一份提示词，保持口径一致
2. 评估标准必须是可检查的客观条目，反馈具体到问题位置，并设置最大迭代次数作为保险丝
3. 每轮迭代更换一次评估器模型，避免偏见累积
4. 不设循环上限，直到评估器满意为止
</div>

??? question "Show Answer"
    正确答案是 **B**。评估-优化器的关键设计决策：评估标准必须是可检查的客观条目（"第三段的竞品名称与第一段不一致"），而不是"写得好一点"这种主观愿望——反馈越具体修订效率越高，反馈越空泛循环越容易原地打转。同时必须配套最大迭代次数这道保险丝，与第 1 章的 `max_steps` 同理。

    **Concept Tested:** Evaluator-Optimizer

    **Bloom's Level:** Understand

    **See:** [多智能体与工作流 Multi-Agent & Workflows](index.md)

---

#### 6. 周报任务要监控五家竞品的官网与定价页，彼此独立、无共享状态，串行执行一次要 40 分钟。改用并行化的分片形态后，墙钟时间理论上变成多少？

<div class="upper-alpha" markdown>
1. 五份时间之和的一半
2. 与串行相同，因为 LLM 调用总次数没变
3. 固定为 8 分钟
4. 约等于五份中最长的一份——并行把"五份之和"压成"最长一份"
</div>

??? question "Show Answer"
    正确答案是 **D**。五家竞品的监控是完美的分片并行：彼此独立、无共享状态，可以同时开跑，最后由聚合步骤合并结果。墙钟时间从"五份之和"变成"最长的一份"（加上很小的聚合开销）。选项 B 混淆了计算总量与墙钟时间——并行不减少调用次数，减少的是等待时间。

    **Concept Tested:** Parallelization Pattern

    **Bloom's Level:** Apply

    **See:** [多智能体与工作流 Multi-Agent & Workflows](index.md)

---

#### 7. 对等网络（Peer-to-Peer Agents）中智能体数量从 3 个增加到 10 个后，协调开销急剧膨胀、系统几乎不可用。其根本原因是什么？

<div class="upper-alpha" markdown>
1. 没有中央指挥，潜在通信对数随节点数平方增长；且没有"最终拍板的人"，分歧必须靠共识机制解决
2. 对等网络不允许使用向量数据库，检索只能靠全量扫描
3. 每个智能体的上下文窗口太小，装不下全局目标
4. 对等网络不支持任何形式的并行执行
</div>

??? question "Show Answer"
    正确答案是 **A**。对等网络没有单点故障、扩展灵活，但协调开销随节点数平方增长——每新增一个成员，潜在的通信对数都在膨胀；而且没有最终拍板的人，分歧必须靠共识机制收口。因此纯对等架构多用于三到五个、能力互补的小型团队，规模上去后几乎总会重新引入某种形式的监督者。

    **Concept Tested:** Peer-to-Peer Agents

    **Bloom's Level:** Analyze

    **See:** [多智能体与工作流 Multi-Agent & Workflows](index.md)

---

#### 8. 你的智能体要调用另一家公司团队开发的智能体协作完成任务。关于通信机制的选择，本章的建议是什么？

<div class="upper-alpha" markdown>
1. 团队内部也必须先实现 A2A 协议，保证未来兼容
2. 让对方把智能体的系统提示词发给你，直接拼接进你的上下文
3. 团队内部用框架自带的消息机制即可；跨进程、跨语言、跨组织协作时，A2A 这类标准协议的价值才显现
4. 双方共享同一个数据库表，通过轮询表记录交换指令
</div>

??? question "Show Answer"
    正确答案是 **C**。Agent-to-Agent 协议（A2A）与 MCP 形成"MCP 管工具、A2A 管同事"的分工，核心是 Agent Card 能力名片与异步任务生命周期。但协议解决的是互操作，不是智能——团队内部用框架自带的消息机制即可，别急着上协议；只有当智能体需要跨进程、跨语言、跨组织协作时，标准协议的价值才显现。

    **Concept Tested:** Agent-to-Agent Protocol

    **Bloom's Level:** Apply

    **See:** [多智能体与工作流 Multi-Agent & Workflows](index.md)

---

#### 9. 关于共识机制（Consensus Mechanisms），本章提醒读者必须建立的清醒认识是什么？

<div class="upper-alpha" markdown>
1. 多数投票可以提高答案的正确率上限
2. 共识提升的是可靠性而非正确率上限——若所有实例共享同一模型的同一偏见，投票只会更自信地错
3. 加权投票中的权重可以由架构师凭经验直接指定
4. 裁判裁决适合所有开放性产出场景，应作为默认共识规则
</div>

??? question "Show Answer"
    正确答案是 **B**。共识机制（多数投票、加权投票、裁判裁决、置信度升级）把多视角转化为可靠性，但不能突破正确率上限——如果所有智能体共享同一个模型的同一种偏见，投票只会更自信地错。因此参与共识的实例最好用不同的提示词、不同的上下文，甚至不同的模型，让"独立"名副其实。选项 C 的权重需要评估数据标定，不能拍脑袋。

    **Concept Tested:** Consensus Mechanisms

    **Bloom's Level:** Understand

    **See:** [多智能体与工作流 Multi-Agent & Workflows](index.md)

---

#### 10. 黑板架构（Blackboard Architecture）在生产系统中必须配哪三条纪律，否则黑板会变成"垃圾场"？

<div class="upper-alpha" markdown>
1. 写入 schema、版本标记、过期清理
2. 全程加密、访问口令、每日备份
3. 消息队列、负载均衡、自动扩容
4. 人工审核、双人复核、周报同步
</div>

??? question "Show Answer"
    正确答案是 **A**。黑板是所有智能体共享的协调媒介，特别适合机会式协作，但代价是容易变成垃圾场：没有写入规范和清理机制，过期假设与矛盾结论越堆越多，反而误导后续读者。生产系统里的黑板必须配三条纪律：写入 schema（结构受控）、版本标记（变更有迹可循）、过期清理（腐化内容定期移除）。

    **Concept Tested:** Blackboard Architecture

    **Bloom's Level:** Remember

    **See:** [多智能体与工作流 Multi-Agent & Workflows](index.md)
