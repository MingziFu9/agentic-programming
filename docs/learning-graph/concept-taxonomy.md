# Concept Taxonomy

本教材的 200 个概念被划分为 13 个类别。每个概念归入且仅归入一个主类别，类别用于学习图谱的可视化着色与结构分析。类别按教学顺序排列：从基础概念开始，到综合实战项目结束。

| TaxonomyID | 类别名称 | 概念数 | 占比 |
|------------|----------|--------|------|
| FUND | Agent Foundations | 14 | 7.0% |
| LLM | LLM Core | 18 | 9.0% |
| PROMPT | Prompt Engineering | 17 | 8.5% |
| REASON | Reasoning & Planning | 14 | 7.0% |
| TOOL | Tool Use & MCP | 19 | 9.5% |
| RAG | RAG & Retrieval | 15 | 7.5% |
| CTX | Context Engineering | 16 | 8.0% |
| MEM | Memory Systems | 14 | 7.0% |
| ARCH | Agent Architecture | 16 | 8.0% |
| MULTI | Multi-Agent & Workflows | 18 | 9.0% |
| EVAL | Evaluation & Observability | 16 | 8.0% |
| SAFE | Safety & Operations | 14 | 7.0% |
| CAP | Capstone Project | 9 | 4.5% |

所有类别均低于 30% 上限，最大类别占比 9.5%，分布均衡。

## FUND — Agent Foundations（智能体基础）

智能体的基本定义、组成与行为特征：感知-规划-行动循环、自主性层级、目标导向行为、非确定性、人在回路等。这些是全书的概念地基，通常没有先修依赖。

## LLM — LLM Core（大语言模型核心）

大语言模型的工作机制与工程参数：Token、上下文窗口、温度、推理、幻觉、模型选型等。理解这些概念是编写任何智能体的前提。

## PROMPT — Prompt Engineering（提示词工程）

提示词的设计与优化技术：指令设计、少样本示例、角色设定、输出格式控制、模板与版本管理。

## REASON — Reasoning & Planning（推理与规划）

智能体"如何思考"：Chain-of-Thought、ReAct、Plan-and-Execute、反思、自我批评、错误恢复等推理与规划模式。

## TOOL — Tool Use & MCP（工具使用与 MCP）

智能体"如何动手"：函数调用、工具模式定义、并行调用、错误处理，以及 Model Context Protocol 的 Server/Client/资源/传输体系。

## RAG — RAG & Retrieval（检索增强生成）

为智能体接入外部知识：嵌入、向量数据库、分块策略、语义与混合检索、重排序、接地（Grounding）与引用追踪。

## CTX — Context Engineering（上下文工程）

上下文窗口这一稀缺资源的精细管理：上下文组装、压缩、隔离、持久化，以及 Lost-in-the-Middle 等已知失效模式。

## MEM — Memory Systems（记忆系统）

智能体的记忆体系：短期/长期记忆，语义/情景/程序记忆，记忆的写入、检索、巩固与遗忘策略。

## ARCH — Agent Architecture（单智能体架构）

单智能体的工程架构：运行时、事件循环、状态机、子代理、检查点、流式响应与框架选型。

## MULTI — Multi-Agent & Workflows（多智能体与工作流）

多智能体协作与智能体工作流模式：编排-工作者、层级团队、辩论、共识，以及路由、流水线、并行化、评估-优化器等经典工作流。

## EVAL — Evaluation & Observability（评估与可观测性）

"如何知道智能体干得好"：任务成功率、轨迹评估、LLM-as-Judge、回归测试，以及追踪、日志、Token 成本分析。

## SAFE — Safety & Operations（安全与运维）

智能体的安全防护与生产运维：提示注入防御、护栏、权限最小化、审计、限流、成本预算与优雅降级。

## CAP — Capstone Project（综合实战项目）

全书的综合应用：从需求分析、设计、工具清单、评估方案到安全审查、部署与复盘的完整项目闭环。
