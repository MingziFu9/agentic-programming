---
title: Course Description for 智能体编程 Agentic Programming
description: A detailed course description for 智能体编程 Agentic Programming including overview, topics covered and learning objectives in the format of the 2001 Bloom Taxonomy
quality_score: 95
---

# Course Description

## Title

智能体编程 Agentic Programming

## Audience

本课程面向**成人继续教育与职场人士**（adult continuing education / professional development）：

- 希望用 AI 智能体（AI Agent）提升日常工作效率的软件开发者、技术管理者、产品经理与进阶自学者
- 已具备基础编程经验，能读懂代码、使用命令行，但没有系统的机器学习或大模型背景
- 学习目标以**实践应用**为导向：能动手搭建、评估并运维真实可用的智能体系统

## Prerequisites

学习本课程前，读者应已掌握：

1. 基础编程能力——能读懂并编写简单的 Python 代码（函数、类、异常处理、常用标准库）
2. 命令行基本操作（文件管理、环境变量、包管理工具）
3. HTTP 与 API 的基本概念（请求/响应、JSON、鉴权）
4. Git 的基本使用（克隆、提交、分支）

**不需要**机器学习、深度学习或数学方面的高级背景。

## Topics

本课程覆盖以下主要主题：

1. **智能体基础概念**（Agent Fundamentals）——感知-规划-行动循环、自主性与智能体的定义边界
2. **大语言模型基础**（LLM Fundamentals）——Token、上下文窗口、温度、系统提示词、模型选型
3. **提示词工程**（Prompt Engineering）——指令设计、少样本示例、角色设定、输出格式控制
4. **推理与规划**（Reasoning & Planning）——Chain-of-Thought、ReAct、Plan-and-Execute、反思机制
5. **工具使用与函数调用**（Tool Use / Function Calling）——工具定义、参数模式、并行调用、错误处理
6. **Model Context Protocol（MCP）**——MCP 架构、Server/Client、工具与资源暴露、传输方式
7. **检索增强生成**（Retrieval-Augmented Generation, RAG）——嵌入、向量数据库、分块策略、混合检索
8. **上下文工程**（Context Engineering）——上下文组装、压缩、隔离、持久化
9. **记忆系统**（Memory Systems）——短期/长期记忆、语义/情景/程序记忆、记忆读写策略
10. **单智能体架构**（Single-Agent Architecture）——Agent 循环、状态机、子代理（Sub-agent）
11. **多智能体系统**（Multi-Agent Systems）——编排模式、智能体间通信、角色分工、辩论与协作
12. **智能体工作流**（Agentic Workflows）——路由、并行化、编排-工作者、评估-优化器模式
13. **智能体编程工具**（Coding Agents）——CLI 智能体、IDE 集成、人机协作编程实践
14. **技能与能力扩展**（Skills & Capability Extension）——Skill 定义、渐进式披露、可组合能力
15. **评估与测试**（Evaluation & Testing）——任务成功率、轨迹评估、LLM-as-Judge、回归测试
16. **可观测性与调试**（Observability & Debugging）——追踪（Tracing）、日志、Token 成本分析
17. **安全与护栏**（Safety & Guardrails）——提示注入防御、权限最小化、人在回路（Human-in-the-Loop）
18. **部署与运维**（Deployment & Operations）——会话管理、成本控制、速率限制、故障恢复
19. **主流框架概览**（Framework Landscape）——LangGraph、OpenAI Agents SDK、CrewAI 等框架的取舍
20. **综合实战项目**（Capstone Project）——从零设计并交付一个完整的多工具智能体

## Topics NOT Covered

为明确课程边界，以下内容**不在**本课程范围内：

- 大语言模型的训练、预训练与微调（Fine-tuning）原理与实践
- 深度学习数学基础（反向传播、优化器、注意力机制的矩阵推导）
- 多模态模型（图像、音频、视频生成）的内部原理
- 特定云厂商的认证考试内容
- 移动端的模型本地部署与量化推理

## Learning Outcomes

完成本课程后，学习者将能够：

### 记忆（Remember）

- 列举智能体系统的核心组件（模型、工具、记忆、规划、编排）
- 复述关键术语的定义：Token、上下文窗口、Function Calling、MCP、RAG、ReAct 等
- 说出至少四种智能体工作流模式及其名称
- 列举常见的智能体安全风险（提示注入、权限滥用、数据泄露）

### 理解（Understand）

- 解释感知-规划-行动循环（Perception-Planning-Action Loop）的工作原理
- 说明上下文窗口限制对智能体行为的影响及上下文工程的应对策略
- 用自己的话解释 RAG 中嵌入与向量检索的工作机制
- 对比单智能体与多智能体架构的适用场景与权衡
- 阐释 MCP 如何将工具能力标准化地暴露给智能体

### 应用（Apply）

- 为一个具体业务任务编写结构良好的系统提示词与工具定义
- 使用函数调用让智能体操作真实的 API 完成多步任务
- 搭建一个基于向量检索的 RAG 问答智能体
- 配置 MCP Server 并让智能体客户端调用其工具
- 运用路由、并行化等工作流模式改造现有智能体流程

### 分析（Analyze）

- 剖析一个失败智能体的执行轨迹（Trace），定位失败原因（规划、工具、上下文或评估环节）
- 分解复杂业务任务，识别适合自动化与需要人工介入的子任务边界
- 分析智能体系统的 Token 消耗构成，找出成本热点
- 对比不同框架实现同一智能体功能的架构差异

### 评估（Evaluate）

- 设计覆盖任务成功率、轨迹质量与成本的智能体评估方案
- 判断一个任务是否适合用智能体解决，并论证自动化程度（全自动 / 人在回路）
- 评估智能体设计方案的安全风险，提出护栏改进建议
- 依据评估结果对提示词、工具集与架构进行有据可依的取舍

### 创造（Create）

- 从零设计并实现一个多工具、带记忆与检索能力的智能体（综合实战项目）
- 设计多智能体协作方案，定义角色分工、通信协议与冲突解决机制
- 为一个真实工作场景构建端到端的智能体工作流并部署上线
- 编写可复用的 Skill 定义，将领域知识封装为智能体能力

## Why This Course Matters

AI 智能体正在从演示走向生产环境，"智能体编程"（Agentic Programming）正成为与"面向对象编程"同等重要的工程范式。对职场人士而言，核心竞争力不再是"会不会用 AI 聊天"，而是能否**设计、构建、评估并运维**能自主完成复杂任务的智能体系统。本课程以工程实践为主线，以真实工具链为载体，帮助学习者系统建立这一能力。
