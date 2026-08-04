---
title: 测验：单智能体架构 Agent Architecture
description: 本章配套测验：10 道选择题，覆盖运行时与事件循环、状态机与图编排、子代理与 Agent-as-Tool、流式响应、中断处理、检查点与框架选型，标注布鲁姆层级并附答案解析
---

# Quiz: 单智能体架构 Agent Architecture

通过以下问题检验你对本章内容的掌握程度。每题只有一个正确答案，展开答案可以看到解析、考察概念与对应的布鲁姆层级。

---

#### 1. 与第 1 章的玩具循环相比，生产级智能体运行时（Agent Runtime）在"状态管理"上的关键补强是什么？

<div class="upper-alpha" markdown>
1. 用全局变量替代函数参数传递历史
2. 把 history 列表的长度上限调大
3. 引入状态机与持久化检查点，崩溃后可恢复
4. 为每次循环分配独立进程
</div>

??? question "Show Answer"
    正确答案是 **C**。玩具循环把全部状态放在内存里的 `history` 列表中，进程一重启就归零；生产运行时把智能体建模为状态机，并在关键节点把状态持久化为检查点，崩溃后可以从最近一步恢复。选项 A、B 仍是纯内存方案，选项 D 用多进程解决的是并发而非状态持久化问题。

    **Concept Tested:** Agent Runtime

    **Bloom's Level:** Remember

    **See:** [单智能体架构 Agent Architecture](index.md)

---

#### 2. 事件循环（Event Loop）的核心工作机制是什么？

<div class="upper-alpha" markdown>
1. 维护事件队列，循环取出事件并分发处理；异步任务不阻塞队列，完成后以新事件回到队列
2. 为每个会话创建一个独立线程，线程内同步执行
3. 按固定时间片轮询每个会话，依次推进一步
4. 把所有事件攒成批，定时统一处理
</div>

??? question "Show Answer"
    正确答案是 **A**。事件循环是运行时的调度心脏：进程维护事件队列，循环取出事件分发给对应处理逻辑，模型调用、工具请求等异步任务不阻塞队列，完成后以新事件回到队列。Python 生态的标配是 `asyncio`——单线程内通过协程实现协作式并发，一个进程挂起成千上万个会话，谁的等待结束就唤醒谁。

    **Concept Tested:** Event Loop

    **Bloom's Level:** Remember

    **See:** [单智能体架构 Agent Architecture](index.md)

---

#### 3. 智能体处于 WAITING_HUMAN 状态时，模型决定继续调用工具。状态机会怎样响应，这体现了什么价值？

<div class="upper-alpha" markdown>
1. 照常执行这次调用，但记录一条警告日志
2. 交给提示词里写的规则去劝阻模型
3. 自动把这次调用排入队列，等审批通过后再执行
4. 直接拒绝这次非法转移——合法性约束由代码保证，不靠提示词叮嘱
</div>

??? question "Show Answer"
    正确答案是 **D**。智能体状态机用转移表声明每个状态的合法出口，转移前先查表校验，非法转移直接抛异常。`WAITING_HUMAN` 状态下模型不该继续调工具，状态机直接拒绝，而不是靠提示词叮嘱——这是状态机带来的三个能力之一：合法性约束（另两个是可观测性与可恢复性）。

    **Concept Tested:** Agent State Machine

    **Bloom's Level:** Understand

    **See:** [单智能体架构 Agent Architecture](index.md)

---

#### 4. 检查点（Checkpointing）与第 8 章的记忆（Memory）经常被混淆，关于二者分工的正确说法是什么？

<div class="upper-alpha" markdown>
1. 检查点管跨会话知识，记忆管会话内状态
2. 检查点管"这次任务做到哪了"，任务完成即失去价值；记忆管"跨任务沉淀了什么"，价值随时间累积
3. 两者是同一份数据的两个副本，功能完全等价
4. 检查点只存模型参数，记忆只存用户偏好
</div>

??? question "Show Answer"
    正确答案是 **B**。检查点把智能体的完整执行状态（状态机当前状态、会话历史、中间结果）在关键节点持久化，管的是会话内的连续性，任务完成即失去价值；记忆管跨会话的知识沉淀，价值随时间累积。前者是审批挂起、崩溃恢复的地基，后者是"越用越聪明"的来源。

    **Concept Tested:** Checkpointing

    **Bloom's Level:** Understand

    **See:** [单智能体架构 Agent Architecture](index.md)

---

#### 5. 智能体在"等主管审批"时挂起 30 分钟，连接被网关掐断，审批通过后任务无法继续。用本章机制的正确解法是什么？

<div class="upper-alpha" markdown>
1. 进入 WAITING_HUMAN 时保存检查点并释放整个进程；审批回调到达后加载检查点，状态机原地复活继续执行
2. 让进程每 5 秒发一次心跳包，维持连接不断开
3. 把审批等待时长硬编码为不超过 30 分钟
4. 要求网关把超时时间调大到 2 小时
</div>

??? question "Show Answer"
    正确答案是 **A**。检查点让挂起从"占着连接等"变成"存盘下班，随叫随到"：进入 `WAITING_HUMAN` 状态时保存检查点，整个进程释放；审批回调到达后从存储里加载检查点，状态机原地复活。选项 B、C、D 都在"维持进程在线"的思路里打转，没有解决进程占用资源的根本问题。

    **Concept Tested:** Checkpointing

    **Bloom's Level:** Apply

    **See:** [单智能体架构 Agent Architecture](index.md)

---

#### 6. 主智能体要派生子代理在 20 个文件里做宽探索搜索。按照 Agent 即工具模式（Agent-as-Tool Pattern）的接口设计要点，下列做法正确的是？

<div class="upper-alpha" markdown>
1. 让子代理直接读取主对话历史，省去写任务描述的麻烦
2. 把子代理的完整执行轨迹原样返回给主智能体，保证信息不丢失
3. 工具参数自包含（子代理看不到主对话），返回值是提炼后的结构化结论而非过程
4. 给子代理挂上主智能体的全部工具，让它自由发挥
</div>

??? question "Show Answer"
    正确答案是 **C**。子代理看不到主对话历史，所以参数必须带齐背景、目标与输出格式——这是 Agent-as-Tool 与普通工具最大的设计差异；返回值必须是提炼后的结构化结论，把完整轨迹塞回来等于亲手拆掉上下文隔离。选项 A、B 都破坏了隔离，选项 D 违背了最小行动空间原则。

    **Concept Tested:** Agent-as-Tool Pattern

    **Bloom's Level:** Apply

    **See:** [单智能体架构 Agent Architecture](index.md)

---

#### 7. 用户点了发送后页面转圈 40 秒，以为卡死就关掉了，其实智能体在后台正常推进。从流式响应（Streaming Responses）的两条流来看，这个案例最缺的是哪一条，为什么？

<div class="upper-alpha" markdown>
1. 内容流——Token 生成一个推一个，用户能立即看到文字
2. 内容流——它能缩短模型的真实生成时间
3. 事件流——它能替代内容流渲染最终答案
4. 事件流——实时推送"正在查询订单系统"等进度事件，解决黑箱焦虑，让用户知道进程活着且在推进
</div>

??? question "Show Answer"
    正确答案是 **D**。该案例的症结不是模型生成慢，而是 40 秒里界面没有任何进展信号——这是事件流要解决的"黑箱焦虑"。内容流解决的是感知延迟，适合答案文本逐字涌现的场景；但任务还在工具调用阶段时没有内容可推，只有"正在查询订单系统"这类进度事件能告诉用户它在干活。两条流互补，工程实现常用 SSE 或 WebSocket。

    **Concept Tested:** Streaming Responses

    **Bloom's Level:** Analyze

    **See:** [单智能体架构 Agent Architecture](index.md)

---

#### 8. 你的场景是长任务：要暂停恢复、要审批断点、崩溃后必须从断点续跑。按本章的框架选型清单，应优先考察哪一派框架？

<div class="upper-alpha" markdown>
1. 轻量抽象派——"Agent + Runner"薄封装，上手快
2. 图编排派（如 LangGraph）——检查点、人为断点、时间旅行式回放是一等公民
3. 角色扮演派——多角色对话协作开箱即用
4. 低代码平台——拖拽编排，小时级出原型
</div>

??? question "Show Answer"
    正确答案是 **B**。选型清单里"状态与恢复要求"一条：长任务、挂起等人工，检查点是硬需求，直接筛掉不支持的框架。图编排派把控制流显式建模为状态图，"一步的边界"明确，自动检查点、人为断点、可视化回放才有可能。轻量抽象派适合快速落地单/少智能体，角色扮演派的重心在多智能体原型，低代码在测试与检查点上普遍薄弱。

    **Concept Tested:** Framework Selection

    **Bloom's Level:** Apply

    **See:** [单智能体架构 Agent Architecture](index.md)

---

#### 9. 为什么生产系统的中断处理（Interrupt Handling）几乎总是选择协作式中断，而不是响应更快的抢占式中断？

<div class="upper-alpha" markdown>
1. 智能体不是纯函数，循环中每一步都可能已产生副作用；抢占式终止会留下谁也说不清的中间态
2. 协作式中断的响应速度更快
3. 抢占式中断在操作系统层面不可实现
4. 协作式中断不需要任何额外代码
</div>

??? question "Show Answer"
    正确答案是 **A**。中断难做的根源在于智能体循环中的每一步都可能已经对外产生副作用——刚发了一半的邮件、刚执行了一半的退款，进程一死就留下说不清的中间态。协作式中断在安全点（状态机转移前）检查标志、体面收尾：危险操作前先存检查点，中断后进入收尾态向用户报告"做到哪了"，而不是直接消失。

    **Concept Tested:** Interrupt Handling

    **Bloom's Level:** Understand

    **See:** [单智能体架构 Agent Architecture](index.md)

---

#### 10. 本章列出的"单智能体的极限（Single-Agent Limits）"四个可观测信号是哪一组？

<div class="upper-alpha" markdown>
1. 成本超标、延迟超标、投诉增加、准确率下降
2. 模型幻觉、提示注入、数据泄露、密钥外泄
3. 工具过载、上下文膨胀、角色冲突、串行瓶颈
4. 死循环、无效重试、参数错误、检索为空
</div>

??? question "Show Answer"
    正确答案是 **C**。单智能体极限的四个信号：工具过载（工具表几十个时选错概率上升）、上下文膨胀（提示词与记忆挤占窗口，每样都懂一点每样都不精）、角色冲突（互相打架的人设导致行为漂移）、串行瓶颈（无依赖的子任务被迫排队）。出现两个以上就该重新考虑架构——但对症药大多仍在单智能体内部，用完才轮到多智能体。

    **Concept Tested:** Single-Agent Limits

    **Bloom's Level:** Remember

    **See:** [单智能体架构 Agent Architecture](index.md)
