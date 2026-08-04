# -*- coding: utf-8 -*-
"""Generate concept-list.md and learning-graph.csv for the Agentic Programming textbook.

Usage:
    python gen-concepts.py            # step 1: concept-list.md + 3-column CSV
    python gen-concepts.py --finalize # step 2: add TaxonomyID column + JSON config files
"""
import io
import sys

TAXONOMY = [
    # (TaxonomyID, Name, Description, Color)
    ("FUND", "Agent Foundations", "智能体的基本定义、组成、行为特征与设计权衡", "SteelBlue"),
    ("LLM", "LLM Core", "大语言模型的核心机制、参数与选型", "DarkSlateBlue"),
    ("PROMPT", "Prompt Engineering", "提示词设计、模板与优化技术", "DarkGreen"),
    ("REASON", "Reasoning & Planning", "智能体的推理模式与任务规划策略", "LimeGreen"),
    ("TOOL", "Tool Use & MCP", "工具使用、函数调用与 Model Context Protocol", "Gold"),
    ("RAG", "RAG & Retrieval", "检索增强生成、嵌入与向量检索", "DarkGoldenrod"),
    ("CTX", "Context Engineering", "上下文的组装、压缩、隔离与持久化", "Khaki"),
    ("MEM", "Memory Systems", "智能体记忆的类型、读写与巩固策略", "Teal"),
    ("ARCH", "Agent Architecture", "单智能体架构、运行时与框架选型", "DodgerBlue"),
    ("MULTI", "Multi-Agent & Workflows", "多智能体系统与智能体工作流模式", "LightSkyBlue"),
    ("EVAL", "Evaluation & Observability", "智能体评估方法与可观测性实践", "Crimson"),
    ("SAFE", "Safety & Operations", "安全防护、护栏与部署运维", "DarkRed"),
    ("CAP", "Capstone Project", "综合实战项目的设计、交付与复盘", "MediumPurple"),
]

# (id, label, dependencies pipe-separated, taxonomy)
CONCEPTS = [
    (1, "Intelligent Agent", "", "FUND"),
    (2, "Agent Loop", "1", "FUND"),
    (3, "Agent Autonomy", "1", "FUND"),
    (4, "Agent vs Chatbot", "1", "FUND"),
    (5, "Environment", "", "FUND"),
    (6, "State", "", "FUND"),
    (7, "Goal-Oriented Behavior", "1", "FUND"),
    (8, "Perception", "1|5", "FUND"),
    (9, "Action Space", "5", "FUND"),
    (10, "Agent Component Model", "1", "FUND"),
    (11, "Agentic Workflow", "7", "FUND"),
    (12, "Non-Determinism", "", "FUND"),
    (13, "Human-in-the-Loop", "3", "FUND"),
    (14, "Agent Design Tradeoffs", "3|10", "FUND"),
    (15, "Large Language Model", "", "LLM"),
    (16, "Token", "15", "LLM"),
    (17, "Context Window", "16", "LLM"),
    (18, "Temperature", "15", "LLM"),
    (19, "System Prompt", "15", "LLM"),
    (20, "Inference", "15", "LLM"),
    (21, "Tokenization", "16", "LLM"),
    (22, "Top-P Sampling", "12|18", "LLM"),
    (23, "Hallucination", "15", "LLM"),
    (24, "Model Parameters", "15", "LLM"),
    (25, "Pretraining", "15", "LLM"),
    (26, "Instruction Tuning", "25", "LLM"),
    (27, "Context Length Limits", "17", "LLM"),
    (28, "Model Selection", "15|24", "LLM"),
    (29, "Latency", "20", "LLM"),
    (30, "Token Pricing", "16", "LLM"),
    (31, "Structured Output", "15", "LLM"),
    (32, "Model Capability Tiers", "28", "LLM"),
    (33, "Prompt Engineering", "19", "PROMPT"),
    (34, "Instruction Design", "33", "PROMPT"),
    (35, "Few-Shot Prompting", "33", "PROMPT"),
    (36, "Zero-Shot Prompting", "33", "PROMPT"),
    (37, "Role Prompting", "33", "PROMPT"),
    (38, "Output Formatting", "31|33", "PROMPT"),
    (39, "Prompt Templates", "33", "PROMPT"),
    (40, "Chain-of-Thought", "33", "PROMPT"),
    (41, "Prompt Chaining", "39", "PROMPT"),
    (42, "Negative Instructions", "34", "PROMPT"),
    (43, "Delimiters", "34", "PROMPT"),
    (44, "Prompt Versioning", "39", "PROMPT"),
    (45, "Persona Design", "37", "PROMPT"),
    (46, "Context Injection", "33", "PROMPT"),
    (47, "Prompt Evaluation", "33", "PROMPT"),
    (48, "System Prompt Patterns", "19|34|35", "PROMPT"),
    (49, "Prompt Compression", "17|33", "CTX"),
    (50, "Multilingual Prompting", "33", "PROMPT"),
    (51, "Agent Reasoning", "40", "REASON"),
    (52, "Task Decomposition", "7", "REASON"),
    (53, "ReAct Pattern", "2|40", "REASON"),
    (54, "Plan-and-Execute", "52", "REASON"),
    (55, "Reflection", "51", "REASON"),
    (56, "Self-Critique", "55", "REASON"),
    (57, "Tree-of-Thoughts", "40", "REASON"),
    (58, "Subgoal Setting", "52", "REASON"),
    (59, "Reasoning Models", "25|26|51", "REASON"),
    (60, "Tool-Integrated Reasoning", "53", "REASON"),
    (61, "Planning Horizon", "54", "REASON"),
    (62, "Error Recovery", "55", "REASON"),
    (63, "Thought-Action-Observation", "53", "REASON"),
    (64, "Reactive Planning", "12|51", "REASON"),
    (65, "Tool Use", "2|9", "TOOL"),
    (66, "Function Calling", "31|38|65", "TOOL"),
    (67, "Tool Schema", "66|68", "TOOL"),
    (68, "JSON Schema", "", "TOOL"),
    (69, "Parallel Tool Calls", "66", "TOOL"),
    (70, "Tool Selection", "67", "TOOL"),
    (71, "Tool Error Handling", "66", "TOOL"),
    (72, "Code Execution Tool", "65", "TOOL"),
    (73, "Web Search Tool", "65", "TOOL"),
    (74, "File System Tool", "65", "TOOL"),
    (75, "API Integration", "", "TOOL"),
    (76, "Idempotency", "75", "TOOL"),
    (77, "Model Context Protocol", "66", "TOOL"),
    (78, "MCP Server", "77", "TOOL"),
    (79, "MCP Client", "77", "TOOL"),
    (80, "MCP Tools", "78", "TOOL"),
    (81, "MCP Resources", "78", "TOOL"),
    (82, "MCP Transport", "77", "TOOL"),
    (83, "Tool Sandboxing", "72", "TOOL"),
    (84, "Retrieval-Augmented Generation", "15|46", "RAG"),
    (85, "Embedding", "15", "RAG"),
    (86, "Vector Database", "85", "RAG"),
    (87, "Semantic Search", "85", "RAG"),
    (88, "Chunking", "84", "RAG"),
    (89, "Chunk Size Tradeoffs", "88", "RAG"),
    (90, "Similarity Metrics", "85", "RAG"),
    (91, "Indexing Pipeline", "86|88", "RAG"),
    (92, "Query Rewriting", "87", "RAG"),
    (93, "Hybrid Search", "87", "RAG"),
    (94, "Reranking", "93", "RAG"),
    (95, "Retrieval Evaluation", "84", "RAG"),
    (96, "Grounding", "23|84", "RAG"),
    (97, "Citation Tracking", "96", "RAG"),
    (98, "Knowledge Base", "84", "RAG"),
    (99, "Context Stuffing", "17", "CTX"),
    (100, "Context Engineering", "17|46", "CTX"),
    (101, "Context Assembly", "100", "CTX"),
    (102, "Context Compression", "27", "CTX"),
    (103, "Context Isolation", "100", "CTX"),
    (104, "Context Persistence", "100", "CTX"),
    (105, "Scratchpad", "100", "CTX"),
    (106, "Conversation History", "19", "CTX"),
    (107, "History Truncation", "27|106", "CTX"),
    (108, "Summarization Strategy", "102|106", "CTX"),
    (109, "Context Layering", "100", "CTX"),
    (110, "Just-in-Time Context", "100", "CTX"),
    (111, "Context Poisoning", "100", "CTX"),
    (112, "Lost-in-the-Middle Effect", "17", "CTX"),
    (113, "KV Cache", "20|29", "CTX"),
    (114, "Agent Memory", "2", "MEM"),
    (115, "Short-Term Memory", "106|114", "MEM"),
    (116, "Long-Term Memory", "114", "MEM"),
    (117, "Semantic Memory", "85|116", "MEM"),
    (118, "Episodic Memory", "116", "MEM"),
    (119, "Procedural Memory", "116", "MEM"),
    (120, "Memory Write Policy", "114", "MEM"),
    (121, "Memory Retrieval", "117", "MEM"),
    (122, "Memory Consolidation", "116", "MEM"),
    (123, "Forgetting Strategies", "116", "MEM"),
    (124, "User Profiling", "117", "MEM"),
    (125, "Session State", "6", "MEM"),
    (126, "Memory Privacy", "124", "MEM"),
    (127, "Memory Store", "116", "MEM"),
    (128, "Agent Architecture", "10", "ARCH"),
    (129, "Agent Runtime", "128", "ARCH"),
    (130, "Event Loop", "129", "ARCH"),
    (131, "State Machine", "6", "ARCH"),
    (132, "Agent State Machine", "128|131", "ARCH"),
    (133, "Graph-Based Orchestration", "131", "ARCH"),
    (134, "Sub-Agent", "128", "ARCH"),
    (135, "Agent-as-Tool Pattern", "65|134", "ARCH"),
    (136, "Streaming Responses", "20", "ARCH"),
    (137, "Interrupt Handling", "13|129", "ARCH"),
    (138, "Checkpointing", "125|129", "ARCH"),
    (139, "Agent Frameworks", "128", "ARCH"),
    (140, "Framework Selection", "14|139", "ARCH"),
    (141, "Code-First vs Low-Code", "139", "ARCH"),
    (142, "Agent Specification", "128", "ARCH"),
    (143, "Single-Agent Limits", "128", "ARCH"),
    (144, "Multi-Agent System", "128", "MULTI"),
    (145, "Agent Communication", "144", "MULTI"),
    (146, "Orchestrator-Workers", "144", "MULTI"),
    (147, "Hierarchical Teams", "146", "MULTI"),
    (148, "Peer-to-Peer Agents", "144", "MULTI"),
    (149, "Agent Roles", "45|144", "MULTI"),
    (150, "Shared Memory", "114|144", "MULTI"),
    (151, "Message Passing", "145", "MULTI"),
    (152, "Agent Debate", "144", "MULTI"),
    (153, "Supervisor Pattern", "146", "MULTI"),
    (154, "Swarm Intelligence", "148", "MULTI"),
    (155, "Consensus Mechanisms", "152", "MULTI"),
    (156, "Router Pattern", "11", "MULTI"),
    (157, "Sequential Pipeline", "11|41", "MULTI"),
    (158, "Parallelization Pattern", "11", "MULTI"),
    (159, "Evaluator-Optimizer", "11", "MULTI"),
    (160, "Blackboard Architecture", "150", "MULTI"),
    (161, "Agent-to-Agent Protocol", "145", "MULTI"),
    (162, "Agent Evaluation", "11|47", "EVAL"),
    (163, "Task Success Rate", "162", "EVAL"),
    (164, "Trajectory Evaluation", "162", "EVAL"),
    (165, "LLM-as-Judge", "162", "EVAL"),
    (166, "Golden Dataset", "162", "EVAL"),
    (167, "Regression Testing", "44|162", "EVAL"),
    (168, "A/B Testing Agents", "163", "EVAL"),
    (169, "Human Evaluation", "162", "EVAL"),
    (170, "Rubric Design", "165", "EVAL"),
    (171, "Observability", "129", "EVAL"),
    (172, "Tracing", "171", "EVAL"),
    (173, "Trace Spans", "172", "EVAL"),
    (174, "Debug Logging", "171", "EVAL"),
    (175, "Token Cost Analysis", "30|171", "EVAL"),
    (176, "Failure Mode Analysis", "164|174", "EVAL"),
    (177, "Benchmark Suites", "162", "EVAL"),
    (178, "Prompt Injection", "33", "SAFE"),
    (179, "Jailbreaking", "178", "SAFE"),
    (180, "Guardrails", "33", "SAFE"),
    (181, "Input Validation", "180", "SAFE"),
    (182, "Output Filtering", "180", "SAFE"),
    (183, "Least Privilege", "65", "SAFE"),
    (184, "Permission Model", "183", "SAFE"),
    (185, "Data Exfiltration Risk", "178", "SAFE"),
    (186, "Secrets Management", "75", "SAFE"),
    (187, "Audit Trail", "172", "SAFE"),
    (188, "Rate Limiting", "75", "SAFE"),
    (189, "Cost Budgeting", "175", "SAFE"),
    (190, "Session Management", "125", "SAFE"),
    (191, "Graceful Degradation", "62|188", "SAFE"),
    (192, "Capstone Project", "11|128", "CAP"),
    (193, "Requirements Analysis", "192", "CAP"),
    (194, "Agent Design Canvas", "142|192", "CAP"),
    (195, "Tool Inventory Design", "193", "CAP"),
    (196, "Evaluation Plan", "162|192", "CAP"),
    (197, "Safety Review", "180|192", "CAP"),
    (198, "Deployment Checklist", "197", "CAP"),
    (199, "Demo and Documentation", "198", "CAP"),
    (200, "Capstone Retrospective", "199", "CAP"),
]


def main():
    finalize = "--finalize" in sys.argv
    assert len(CONCEPTS) == 200, "expected 200 concepts, got %d" % len(CONCEPTS)
    ids = [c[0] for c in CONCEPTS]
    assert ids == list(range(1, 201)), "ids must be 1..200"
    id_set = set(ids)
    for cid, label, deps, _tax in CONCEPTS:
        assert len(label) <= 32, "label too long: %s" % label
        for d in [x for x in deps.split("|") if x]:
            assert int(d) in id_set, "bad dep %s for %d" % (d, cid)
            assert int(d) != cid, "self dep %d" % cid

    with io.open("concept-list.md", "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Concept Enumeration\n\n")
        fh.write("200 concepts for the intelligent textbook "
                 "**智能体编程 Agentic Programming**, numbered by ConceptID.\n\n")
        for cid, label, _deps, _tax in CONCEPTS:
            fh.write("%d. %s\n" % (cid, label))

    with io.open("learning-graph.csv", "w", encoding="utf-8", newline="\n") as fh:
        if finalize:
            fh.write("ConceptID,ConceptLabel,Dependencies,TaxonomyID\n")
            for cid, label, deps, tax in CONCEPTS:
                fh.write("%d,%s,%s,%s\n" % (cid, label, deps, tax))
        else:
            fh.write("ConceptID,ConceptLabel,Dependencies\n")
            for cid, label, deps, _tax in CONCEPTS:
                fh.write("%d,%s,%s\n" % (cid, label, deps))
    print("wrote concept-list.md and learning-graph.csv (%s)" %
          ("4 columns" if finalize else "3 columns"))

    if finalize:
        import json
        names = {tid: name for tid, name, _d, _c in TAXONOMY}
        colors = {tid: color for tid, _n, _d, color in TAXONOMY}
        with io.open("taxonomy-names.json", "w", encoding="utf-8", newline="\n") as fh:
            json.dump(names, fh, ensure_ascii=False, indent=2)
        with io.open("color-config.json", "w", encoding="utf-8", newline="\n") as fh:
            json.dump(colors, fh, ensure_ascii=False, indent=2)
        metadata = {
            "title": "智能体编程 Agentic Programming",
            "description": "面向职场人士的中英双语交互式智能教材：系统掌握 AI 智能体编程，"
                           "从提示词工程到多智能体系统实战。",
            "creator": "《智能体编程》编写组",
            "date": "2026-07-28",
            "version": "1.0",
            "format": "Learning Graph JSON v1.0",
            "schema": "https://raw.githubusercontent.com/dmccreary/learning-graphs/"
                      "refs/heads/main/src/schema/learning-graph-schema.json",
            "license": "CC BY-NC-SA 4.0 DEED",
        }
        with io.open("metadata.json", "w", encoding="utf-8", newline="\n") as fh:
            json.dump(metadata, fh, ensure_ascii=False, indent=2)
        print("wrote taxonomy-names.json, color-config.json, metadata.json")


if __name__ == "__main__":
    main()
