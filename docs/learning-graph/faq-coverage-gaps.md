---
title: FAQ Coverage Gaps
description: 学习图谱中尚未被 FAQ 覆盖的概念清单，按中心度（被依赖数）分级并附建议题目。
---

# FAQ Coverage Gaps

Generated: 2026-08-01

学习图谱 200 个概念中，FAQ 已覆盖 123 个（62%）。以下 77 个概念暂无对应题目，按中心度（学习图谱中被其他概念依赖的次数，in-degree）分级。中心度越高，越多后续概念建立在它之上，越值得优先补题。

## Critical Gaps (High Priority)

高中心度概念（被依赖数 ≥ 2）且暂无 FAQ 覆盖：

1. **Agent Architecture**（被依赖数 6）
   - Category: Core Concepts
   - Suggested Question: "生产级智能体的四层架构分别负责什么？"
2. **API Integration**（被依赖数 3）
   - Category: Best Practices
   - Suggested Question: "把内部 API 包装成智能体工具时应遵循哪些原则？"
3. **Inference**（被依赖数 2）
   - Category: Technical Details
   - Suggested Question: "关于推理（Inference），工程师必须知道哪三个事实？"
4. **Prompt Templates**（被依赖数 2）
   - Category: Technical Details
   - Suggested Question: "提示词模板为什么要当作代码制品管理？"
5. **Task Decomposition**（被依赖数 2）
   - Category: Core Concepts
   - Suggested Question: "好的任务分解要满足哪三条硬标准？"
6. **Agent Runtime**（被依赖数 2）
   - Category: Technical Details
   - Suggested Question: "智能体运行时比教学版循环多承担了哪些职责？"
7. **Orchestrator-Workers**（被依赖数 2）
   - Category: Technical Details
   - Suggested Question: "编排-工作者模式的单点故障风险如何缓解？"

## Medium Priority Gaps

中等中心度概念（被依赖数 = 1），共 12 个：

- **Environment** — Suggested: "如何给一个任务环境画'可观测性-动态性-确定性'画像？"
- **Context Length Limits** — Suggested: "上下文写满后会发生什么？各平台行为有何不同？"
- **Role Prompting** — Suggested: "角色提示能赋予模型新知识吗？"
- **Code Execution Tool** — Suggested: "代码执行工具为什么必须沙箱化？"
- **User Profiling** — Suggested: "推断出来的用户画像为什么要带置信度？"
- **Session State** — Suggested: "会话状态和对话历史有什么区别？"
- **State Machine** — Suggested: "把智能体建模为状态机带来什么工程收益？"
- **Peer-to-Peer Agents** — Suggested: "对等网络架构的协调开销为什么随规模平方增长？"
- **Task Success Rate** — Suggested: "为什么任务成功率的判定口径必须冻结成文档？"
- **Token Cost Analysis** — Suggested: "如何定位智能体系统的 Token 成本热点？"
- **Deployment Checklist** — Suggested: "部署清单里为什么必须预先写好退出条件？"
- **Demo and Documentation** — Suggested: "智能体项目的演示为什么要用固定数据快照？"

## Low Priority Gaps

叶子概念（被依赖数 = 0），共 58 个，多为具体技术点或章末综合主题，可在后续版本随题目扩容覆盖：

Human-in-the-Loop、Agent Design Tradeoffs、Model Parameters、Latency、Structured Output、Few-Shot Prompting、Zero-Shot Prompting、Delimiters、Persona Design、Context Injection、Prompt Compression、Multilingual Prompting、Subgoal Setting、Parallel Tool Calls、Web Search Tool、File System Tool、Idempotency、Tool Sandboxing、Vector Database、Context Compression、Just-in-Time Context、Context Poisoning、Short-Term Memory、Memory Retrieval、Memory Consolidation、Forgetting Strategies、Memory Privacy、Event Loop、Agent State Machine、Graph-Based Orchestration、Sub-Agent、Agent-as-Tool Pattern、Streaming Responses、Interrupt Handling、Hierarchical Teams、Agent Roles、Supervisor Pattern、Swarm Intelligence、Router Pattern、Sequential Pipeline、Parallelization Pattern、Evaluator-Optimizer、Blackboard Architecture、Agent-to-Agent Protocol、Trajectory Evaluation、Debug Logging、Benchmark Suites、Jailbreaking、Data Exfiltration Risk、Secrets Management、Audit Trail、Rate Limiting、Cost Budgeting、Session Management、Graceful Degradation、Tool Inventory Design、Evaluation Plan、Capstone Retrospective。

## Recommendations

1. 下一批优先为 7 个 Critical 缺口各补 1 题（可将覆盖率提升至约 65%）
2. 随后覆盖 12 个 Medium 缺口（覆盖率可达约 71%）
3. Low Priority 缺口多为叶子概念，建议配合各章 quiz 一并处理，不必全部进入 FAQ
