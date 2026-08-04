---
title: 测验：智能体基础概念 Agent Foundations
description: 检验你对智能体定义、Agent Loop、环境画像、自主性层级、人在回路与非确定性等本章核心概念的掌握程度
---

# 测验：智能体基础概念 Agent Foundations

完成本章学习后，用这 10 道题检验你对智能体基础概念的掌握程度。每题只有一个正确答案，点击"查看答案"可以看到解析、考查概念与布鲁姆层级。

---

#### 1. 按照本章的定义，一个系统要被称为智能体（Intelligent Agent），必须同时具备哪三个要素？

<div class="upper-alpha" markdown>
1. 对话界面、大语言模型、插件市场
2. 感知环境、目标驱动、采取行动
3. 数据存储、API 接口、定时任务
4. 预训练模型、微调数据、推理服务
</div>

??? question "查看答案"
    The correct answer is **B**. 本章对智能体的定义是"能够感知其所处环境、为实现目标而自主采取行动的系统"，感知、目标、行动三要素缺一不可：只执行固定指令不算感知，硬编码流程不算目标驱动，只输出文字不算行动。其他选项罗列的都是实现手段或技术组件，而非定义层面的要素。

    **Concept Tested:** Intelligent Agent

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 2. 智能体循环（Agent Loop）的四个阶段按正确顺序依次是？

<div class="upper-alpha" markdown>
1. 规划 → 感知 → 观察 → 行动
2. 感知 → 行动 → 规划 → 观察
3. 感知 → 规划 → 行动 → 观察
4. 行动 → 观察 → 感知 → 规划
</div>

??? question "查看答案"
    The correct answer is **C**. Agent Loop 的骨架是：感知（Perceive）读取环境最新状态，规划（Plan）由 LLM 根据目标与状态决定下一步，行动（Act）执行决策，观察（Observe）接收行动结果并回到感知阶段，直到目标达成。这个顺序体现了"先看、再想、后做、再核对"的闭环结构。

    **Concept Tested:** Agent Loop

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 3. 智能体组件模型（Agent Component Model）把一个完整的智能体系统解剖为哪五个组件？

<div class="upper-alpha" markdown>
1. 模型、工具、记忆、规划、编排
2. 模型、数据、算法、算力、界面
3. 感知器、执行器、数据库、网络、日志
4. 提示词、工具、用户、环境、评估
</div>

??? question "查看答案"
    The correct answer is **A**. 组件模型的五组件是：模型（Model）作为决策核心，工具（Tools）定义行动空间，记忆（Memory）分短期与长期，规划（Planning）分解目标，编排（Orchestration）把四者组装进 Agent Loop。如果说 Agent Loop 是时间维度的骨架，组件模型就是空间维度的解剖图。

    **Concept Tested:** Agent Component Model

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 4. 非确定性（Non-Determinism）在智能体工程中的含义是？

<div class="upper-alpha" markdown>
1. 智能体的代码存在随机 bug，需要修复后才能上线
2. 智能体无法连接确定性系统，如关系型数据库
3. 智能体的运行速度无法被准确预测
4. 同样的输入可能产生不同的输出，源于 LLM 采样随机性与环境变化
</div>

??? question "查看答案"
    The correct answer is **D**. 非确定性指同样的输入可能产生不同的输出：LLM 的采样机制天然带有随机性，而智能体操作的环境本身也在变化。它不是缺陷，而是灵活性的来源，但它改变了测试（断言性质而非数值）、调试（依赖 Trace 回放）与信任（"大概率正确"而非"必然正确"）的方式。

    **Concept Tested:** Non-Determinism

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 5. 从工程角度看，智能体与聊天机器人（Chatbot）最本质的区别是什么？

<div class="upper-alpha" markdown>
1. 智能体使用更大的模型，聊天机器人使用更小的模型
2. 聊天机器人以生成回复为终点，智能体以达成目标为终点并通过工具作用于环境
3. 智能体有对话框界面，聊天机器人没有对话框界面
4. 聊天机器人只能单轮对话，智能体只能单轮执行
</div>

??? question "查看答案"
    The correct answer is **B**. 两者共用对话框界面，但内核完全不同：聊天机器人的核心是对话，会话结束任务即结束；智能体的核心是完成任务，对话只是交互手段之一，它在多轮循环中调用工具、观察结果、修正方向，并通过工具读写真实系统。模型大小与界面形态都不是本质区别。

    **Concept Tested:** Agent vs Chatbot

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 6. 为什么代码仓库被认为是编码智能体"最友好的环境"？

<div class="upper-alpha" markdown>
1. 因为代码仓库中的文件都很小，容易装入上下文窗口
2. 因为代码仓库不需要任何工具就能被智能体读写
3. 因为它近乎完全可观测、低动态、动作高度确定，三属性的组合对智能体最有利
4. 因为编码智能体只能工作在代码仓库中，无法处理其他环境
</div>

??? question "查看答案"
    The correct answer is **C**. 用可观测性、动态性、确定性三属性给环境画像：代码仓库近乎完全可观测（文件可完整读取）、低动态（没人改时代码不会自己变）、动作高度确定（读同一文件永远得到同样内容）。这与股票交易（部分可观测、极端动态、结果不确定）形成鲜明对照，也解释了编码智能体为何最早在生产环境站稳。

    **Concept Tested:** Environment

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 7. 在设计人在回路（Human-in-the-Loop）的审批关卡时，"审批 30 分钟无响应则任务转入人工队列"这一超时策略针对的是什么问题？

<div class="upper-alpha" markdown>
1. 审批人操作不熟练，需要系统代为审批
2. 智能体执行速度太慢，需要用超时来催办
3. 审批卡片格式不友好，需要自动简化内容
4. 默认放行是审批关卡最常见的失效方式，关卡的价值在于"没人理就停"
</div>

??? question "查看答案"
    The correct answer is **D**. 一个能落地的审批关卡包含动作分级、审批通道、超时策略、审计留痕四要素。超时策略的关键设计是"无人响应即停止或转人工"，而不是默认放行——默认放行会让关卡形同虚设，是其最常见的失效方式。关卡的意义恰恰在于把停顿本身当作安全状态。

    **Concept Tested:** Human-in-the-Loop

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 8. 智能体工作流（Agentic Workflow）在工程上解决的核心矛盾是什么？

<div class="upper-alpha" markdown>
1. 在纯智能体的过高自由度与纯脚本的灵活度不足之间取得平衡
2. 在大模型的高成本与小模型的低质量之间取得平衡
3. 在英文提示词与中文用户之间做语言转换
4. 在多个智能体之间分配算力资源，避免单点过载
</div>

??? question "查看答案"
    The correct answer is **A**. 纯粹的智能体自由度过高、难以管控，纯粹的脚本遇到意外只会失败。Agentic Workflow 在需要判断的地方嵌入智能体、在路径明确的地方使用固定流程，是"自由度"与"可控性"的工程化折中，也是大多数生产系统的真实形态。模型成本与算力分配属于其他维度的权衡。

    **Concept Tested:** Agentic Workflow

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 9. 你的团队要让智能体直接修改生产数据库中的客户记录。按照本章"自主性级别与错误可逆性匹配"的经验法则，最合适的自主性级别是？

<div class="upper-alpha" markdown>
1. L4 长期自主，因为数据库操作需要持续运行
2. L3 目标级自主，给它目标后让它自主规划执行
3. L1 确认后执行，每个关键动作前征求人确认
4. L0 辅助建议，智能体只应该输出 SQL 供人参考
</div>

??? question "查看答案"
    The correct answer is **C**. 本章的经验法则是：让自主性级别与错误的可逆性匹配。发一封可撤回的内部邮件，L2 足够；而直接修改生产数据库属于高风险的写操作，错误代价大且可能不可逆，"再强的模型也只配 L1"——每个关键动作前都要有人确认。L0 只给建议则无法完成"修改"这一任务本身。

    **Concept Tested:** Agent Autonomy

    **Bloom's Level:** 应用 Apply

    **See:** [本章正文](./index.md)

---

#### 10. 一个编码智能体修 bug 时陷入"跑测试失败 → 改代码 → 再跑 → 同样失败 → 把代码改回去"的死循环（Looping）。从组件视角分析，最可能的根因是？

<div class="upper-alpha" markdown>
1. 记忆组件没有沉淀"这条路试过且失败了"，导致同一策略被反复尝试
2. 模型组件的参数规模太小，无法理解测试报错信息
3. 工具组件数量太多，模型选错工具的概率上升
4. 编排组件的 max_steps 参数设置得过大，循环跑得太久
</div>

??? question "查看答案"
    The correct answer is **A**. 死循环的典型根因是历史记录里没有沉淀失败信息，智能体因而反复横跳于同一批动作；另一可能是任务无解而它不会认输。防线包括 max_steps 硬上限、重复动作检测与"同一策略失败 N 次必须换路"的规则。max_steps 过大只是让损失扩大，并非根因；模型规模与工具数量也不是这一模式的直接原因。

    **Concept Tested:** Agent Loop 失败模式（Looping）

    **Bloom's Level:** 分析 Analyze

    **See:** [本章正文](./index.md)
