# -*- coding: utf-8 -*-
"""Generate chapter skeleton files from the concept table in gen-concepts.py.

Run from docs/learning-graph/:  python gen-chapters.py
Writes docs/chapters/**/index.md and prints the mkdocs nav block.
"""
import io
import os
from collections import defaultdict

ns = {}
with io.open("gen-concepts.py", encoding="utf-8") as fh:
    exec(fh.read(), ns)
CONCEPTS = ns["CONCEPTS"]
LABEL = {c[0]: c[1] for c in CONCEPTS}
PREREQS = defaultdict(set)
for cid, _label, deps, _tax in CONCEPTS:
    for d in [x for x in deps.split("|") if x]:
        PREREQS[cid].add(int(d))

# (slug, title, one-line summary, ids)
CHAPTERS = [
    ("01-agent-foundations", "智能体基础概念 Agent Foundations",
     "建立全书词汇表与心智模型：智能体定义、感知-规划-行动循环、自主性层级与人在回路。",
     list(range(1, 15))),
    ("02-llm-core", "大语言模型核心 LLM Core",
     "智能体的“大脑”：Token、上下文窗口、温度与采样、幻觉，以及模型选型的工程要素。",
     list(range(15, 33))),
    ("03-prompt-engineering", "提示词工程 Prompt Engineering",
     "控制智能体行为的第一接口：指令设计、零/少样本提示、角色人设、输出控制与模板管理。",
     [i for i in range(33, 51) if i != 49]),
    ("04-reasoning-planning", "推理与规划 Reasoning & Planning",
     "智能体“如何思考”：Chain-of-Thought、ReAct、Plan-and-Execute、反思与错误恢复。",
     list(range(51, 65))),
    ("05-tool-use-mcp", "工具使用与 MCP Tool Use & MCP",
     "函数调用全链路、常见内置工具、API 集成原则，以及 MCP 的 Server/Client/资源/传输体系。",
     list(range(65, 84))),
    ("06-rag", "检索增强生成 Retrieval-Augmented Generation",
     "为智能体接入外部知识：嵌入、向量数据库、分块策略、混合检索、重排序与接地。",
     list(range(84, 99))),
    ("07-context-engineering", "上下文工程 Context Engineering",
     "上下文窗口这一稀缺资源的管理：组装、压缩、隔离、持久化与典型失效模式。",
     [49, 99] + list(range(100, 114))),
    ("08-memory-systems", "记忆系统 Memory Systems",
     "短期/长期记忆，语义/情景/程序记忆，以及记忆的写入、检索、巩固与遗忘策略。",
     list(range(114, 128))),
    ("09-agent-architecture", "单智能体架构 Agent Architecture",
     "把各项能力组装成完整智能体：运行时、状态机、子代理、检查点与框架选型。",
     list(range(128, 144))),
    ("10-multi-agent-workflows", "多智能体与工作流 Multi-Agent & Workflows",
     "多智能体编排与通信，以及路由、流水线、并行化、评估-优化器四大工作流模式。",
     list(range(144, 162))),
    ("11-evaluation-observability", "评估与可观测性 Evaluation & Observability",
     "任务成功率、轨迹评估、LLM-as-Judge、回归测试，以及追踪、日志与成本分析。",
     list(range(162, 178))),
    ("12-safety-operations", "安全与运维 Safety & Operations",
     "提示注入防御、护栏、权限最小化，以及审计、限流、成本预算与优雅降级。",
     list(range(178, 192))),
    ("13-capstone-project", "综合实战项目 Capstone Project",
     "把全书串成完整项目：需求、设计、工具、评估、安全、部署、演示与复盘。",
     list(range(192, 201))),
]

SUMMARIES = {
    1: "本章建立全书的词汇表与心智模型：什么是智能体（Intelligent Agent）、它与聊天机器人的本质区别、感知-规划-行动循环如何驱动目标导向行为。你还将理解自主性层级、非确定性带来的工程挑战，以及人在回路（Human-in-the-Loop）的设计权衡。学完本章，你能够判断一个系统是不是智能体，并描述它的组件构成。",
    2: "智能体的“大脑”是大语言模型。本章讲解 Token 与上下文窗口（Context Window）、温度与采样、幻觉（Hallucination）、训练与指令微调的基本概念，以及延迟、定价、能力层级等工程选型要素。学完后你能为不同任务选择合适的模型，并预估延迟与成本。",
    3: "提示词是控制智能体行为的第一接口。本章覆盖指令设计、零样本/少样本提示、角色与人设（Persona）、输出格式控制、提示词模板与版本管理。你将学会编写结构良好的系统提示词（System Prompt），并知道如何评估提示词质量。",
    4: "本章讲解智能体“如何思考”：从 Chain-of-Thought 到 ReAct 模式，从任务分解到 Plan-and-Execute，再到反思（Reflection）、自我批评与错误恢复。你将理解推理模型（Reasoning Models）的特点，并能为不同任务选择合适的规划模式。",
    5: "智能体通过工具改变世界。本章覆盖函数调用（Function Calling）的完整链路——模式定义、工具选择、并行调用、错误处理，介绍代码执行、搜索、文件系统等常见内置工具与 API 集成原则，并系统讲解 Model Context Protocol 的 Server/Client/资源/传输体系。",
    6: "本章教你为智能体接入外部知识：嵌入（Embedding）与语义搜索、向量数据库、分块（Chunking）策略、混合检索与重排序，以及接地（Grounding）与引用追踪。你将能搭建一个基于私有知识库的问答智能体。",
    7: "上下文窗口是智能体最稀缺的资源。本章系统讲解上下文工程（Context Engineering）：上下文的组装、压缩、隔离与持久化，以及 Lost-in-the-Middle、上下文投毒等失效模式。你将学会为长任务设计可持续的上下文策略。",
    8: "本章区分短期记忆与长期记忆，深入语义、情景、程序三种长期记忆形态，讨论记忆的写入、检索、巩固与遗忘策略，以及用户画像（User Profiling）与记忆隐私问题。你将能为智能体设计与其任务匹配的记忆体系。",
    9: "本章把前面的能力组装成完整的智能体：运行时（Agent Runtime）与事件循环、状态机、子代理（Sub-Agent）与 Agent-as-Tool 模式、流式响应、中断处理与检查点（Checkpointing），以及主流框架的选型方法。你将理解一个生产级智能体进程的内部结构。",
    10: "单个智能体不够用时的解法。本章覆盖多智能体编排（编排-工作者、层级团队、对等网络、黑板架构）、智能体间通信与共识机制，以及路由、顺序流水线、并行化、评估-优化器四大智能体工作流（Agentic Workflow）模式。",
    11: "如何知道智能体干得好？本章讲解任务成功率、轨迹评估（Trajectory Evaluation）、LLM-as-Judge 与评分细则（Rubric）设计、黄金数据集与回归测试，以及追踪（Tracing）、调试日志与 Token 成本分析。你将能为智能体建立完整的质量保障体系。",
    12: "本章覆盖智能体面临的主要威胁——提示注入（Prompt Injection）、越狱、数据外泄——与防御手段（护栏、输入校验、输出过滤、权限最小化），以及生产运维要点：审计追踪、限流、成本预算、会话管理与优雅降级。",
    13: "最后一章把全书串成一个完整项目：从需求分析、智能体设计画布、工具清单设计，到评估方案、安全审查、部署清单、演示文档与项目复盘。你将交付一个多工具、带记忆与检索能力的真实智能体，并完成一次工程化复盘。",
}

CH_ROOT = os.path.join("..", "chapters")


def prereq_chapters(own_idx, ids):
    prev = set()
    id2chap = {}
    for i, (_s, _t, _o, cids) in enumerate(CHAPTERS):
        for c in cids:
            id2chap[c] = i
    for cid in ids:
        for d in PREREQS.get(cid, set()):
            other = id2chap[d]
            if other != own_idx:
                prev.add(other)
    return sorted(prev)


os.makedirs(CH_ROOT, exist_ok=True)
nav_lines = []
for i, (slug, title, oneline, ids) in enumerate(CHAPTERS):
    num = i + 1
    ch_dir = os.path.join(CH_ROOT, slug)
    os.makedirs(ch_dir, exist_ok=True)
    lines = ["# %s\n" % title, "## Summary\n", SUMMARIES[num] + "\n",
             "## Concepts Covered\n",
             "This chapter covers the following %d concepts from the learning graph:\n" % len(ids)]
    for j, cid in enumerate(ids, 1):
        lines.append("%d. %s" % (j, LABEL[cid]))
    lines.append("\n## Prerequisites\n")
    prev = prereq_chapters(i, ids)
    if not prev:
        lines.append("This chapter assumes only the prerequisites listed in the "
                     "[course description](../../course-description.md).")
    else:
        lines.append("This chapter builds on concepts from:\n")
        for p in prev:
            pslug, ptitle = CHAPTERS[p][0], CHAPTERS[p][1]
            lines.append("- [Chapter %d: %s](../%s/index.md)" % (p + 1, ptitle, pslug))
    lines.append("\n---\n\nTODO: Generate Chapter Content\n")
    with io.open(os.path.join(ch_dir, "index.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    nav_lines.append("      - %d. %s: chapters/%s/index.md" % (num, title, slug))

with io.open(os.path.join(CH_ROOT, "index.md"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("# Chapters\n\nThis textbook is organized into %d chapters covering %d concepts.\n\n"
             "## Chapter Overview\n\n" % (len(CHAPTERS), len(CONCEPTS)))
    for i, (slug, title, oneline, _ids) in enumerate(CHAPTERS):
        fh.write("%d. [%s](%s/index.md) - %s\n" % (i + 1, title, slug, oneline))
    fh.write("\n## How to Use This Textbook\n\n"
             "章节顺序经过拓扑排序，严格遵循学习图谱中的概念依赖关系：每章只依赖前面章节出现过的概念。"
             "建议按顺序学习；有经验的读者可以借助每章末尾的 Concepts Covered 清单快速定位补课点。\n\n---\n\n"
             "**Note:** Each chapter includes a list of concepts covered. "
             "Make sure to complete prerequisites before moving to advanced chapters.\n")

print("wrote chapters/index.md + %d chapter skeletons" % len(CHAPTERS))
print("--- nav block ---")
print("\n".join(nav_lines))
