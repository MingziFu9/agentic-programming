"""Generate faq-chatbot-training.json from docs/faq.md and validate the FAQ.

Run from the repo root:
    PYTHONUTF8=1 python docs/learning-graph/gen-faq-json.py

Parses docs/faq.md (frontmatter + H2 categories + H3 questions), merges the
per-question metadata defined below, writes
docs/learning-graph/faq-chatbot-training.json, and prints validation results
plus the statistics used by faq-quality-report.md / faq-coverage-gaps.md.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FAQ_MD = ROOT / "docs" / "faq.md"
OUT_JSON = ROOT / "docs" / "learning-graph" / "faq-chatbot-training.json"
GRAPH_CSV = ROOT / "docs" / "learning-graph" / "learning-graph.csv"

CATEGORIES = {
    "入门问题 Getting Started": "Getting Started",
    "核心概念 Core Concepts": "Core Concepts",
    "技术细节 Technical Details": "Technical Details",
    "常见挑战 Common Challenges": "Common Challenges",
    "最佳实践 Best Practices": "Best Practices",
    "进阶话题 Advanced Topics": "Advanced Topics",
}

# bloom: Remember | Understand | Apply | Analyze | Evaluate | Create
# difficulty: easy | medium | hard
# Per-question metadata, in the exact order questions appear in docs/faq.md.
METADATA = [
    # ---- Getting Started ----
    dict(bloom="Understand", difficulty="easy",
         concepts=["Intelligent Agent", "Agentic Workflow"],
         keywords=["课程", "受众", "智能体编程", "agentic programming"],
         links=["docs/course-description.md", "docs/about.md"]),
    dict(bloom="Remember", difficulty="easy",
         concepts=["Intelligent Agent"],
         keywords=["先修", "prerequisites", "Python", "Git", "API"],
         links=["docs/course-description.md"]),
    dict(bloom="Remember", difficulty="easy",
         concepts=["Agent Component Model"],
         keywords=["章节", "结构", "学习顺序", "13 章"],
         links=["docs/chapters/index.md"]),
    dict(bloom="Remember", difficulty="easy",
         concepts=["Pretraining", "Instruction Tuning"],
         keywords=["课程边界", "微调", "fine-tuning", "不覆盖"],
         links=["docs/course-description.md"]),
    dict(bloom="Remember", difficulty="easy",
         concepts=["Agent Evaluation", "Capstone Project"],
         keywords=["学习目标", "Bloom", "学习成果", "capstone"],
         links=["docs/course-description.md",
                "docs/chapters/13-capstone-project/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Agent Loop", "Function Calling"],
         keywords=["代码示例", "API Key", "mock", "可运行"],
         links=["docs/chapters/01-agent-foundations/index.md",
                "docs/chapters/04-reasoning-planning/index.md"]),
    # ---- Core Concepts ----
    dict(bloom="Understand", difficulty="medium",
         concepts=["Agent vs Chatbot", "Intelligent Agent"],
         keywords=["智能体", "聊天机器人", "chatbot", "区别"],
         links=["docs/chapters/01-agent-foundations/index.md"]),
    dict(bloom="Remember", difficulty="easy",
         concepts=["Agent Loop", "Perception", "Action Space",
                   "Goal-Oriented Behavior", "State"],
         keywords=["Agent Loop", "感知", "规划", "行动", "观察"],
         links=["docs/chapters/01-agent-foundations/index.md"]),
    dict(bloom="Remember", difficulty="easy",
         concepts=["Token", "Tokenization", "Token Pricing"],
         keywords=["Token", "分词", "tokenization", "中文成本"],
         links=["docs/chapters/02-llm-core/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Hallucination", "Grounding", "Guardrails",
                   "Large Language Model",
                   "Retrieval-Augmented Generation"],
         keywords=["幻觉", "hallucination", "编造", "校验"],
         links=["docs/chapters/02-llm-core/index.md",
                "docs/chapters/06-rag/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["ReAct Pattern", "Chain-of-Thought",
                   "Thought-Action-Observation"],
         keywords=["ReAct", "思维链", "chain-of-thought", "观察"],
         links=["docs/chapters/04-reasoning-planning/index.md"]),
    dict(bloom="Remember", difficulty="easy",
         concepts=["Retrieval-Augmented Generation", "Indexing Pipeline",
                   "Knowledge Base"],
         keywords=["RAG", "索引管道", "查询管道", "知识库"],
         links=["docs/chapters/06-rag/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Context Engineering", "Prompt Engineering",
                   "Context Assembly"],
         keywords=["上下文工程", "提示词工程", "分工"],
         links=["docs/chapters/07-context-engineering/index.md",
                "docs/chapters/03-prompt-engineering/index.md"]),
    dict(bloom="Remember", difficulty="easy",
         concepts=["Long-Term Memory", "Semantic Memory", "Episodic Memory",
                   "Procedural Memory"],
         keywords=["长期记忆", "语义记忆", "情景记忆", "程序记忆"],
         links=["docs/chapters/08-memory-systems/index.md"]),
    dict(bloom="Analyze", difficulty="hard",
         concepts=["Multi-Agent System", "Single-Agent Limits",
                   "Context Isolation"],
         keywords=["多智能体", "单智能体", "拆分时机", "multi-agent"],
         links=["docs/chapters/10-multi-agent-workflows/index.md"]),
    dict(bloom="Apply", difficulty="medium",
         concepts=["Planning Horizon", "Reactive Planning",
                   "Plan-and-Execute", "Tree-of-Thoughts",
                   "Agent Reasoning"],
         keywords=["规划模式", "ReAct", "Plan-and-Execute", "选型"],
         links=["docs/chapters/04-reasoning-planning/index.md"]),
    dict(bloom="Apply", difficulty="medium",
         concepts=["Temperature", "Top-P Sampling"],
         keywords=["温度", "temperature", "top-p", "采样"],
         links=["docs/chapters/02-llm-core/index.md"]),
    dict(bloom="Apply", difficulty="medium",
         concepts=["Model Selection", "Model Capability Tiers",
                   "Token Pricing"],
         keywords=["模型选型", "能力档位", "分级调用", "成本"],
         links=["docs/chapters/02-llm-core/index.md"]),
    dict(bloom="Analyze", difficulty="hard",
         concepts=["Prompt Injection", "Action Space", "Agent Autonomy"],
         keywords=["提示注入", "prompt injection", "间接注入", "劫持"],
         links=["docs/chapters/12-safety-operations/index.md"]),
    # ---- Technical Details ----
    dict(bloom="Remember", difficulty="easy",
         concepts=["Function Calling", "Tool Use", "Tool Schema"],
         keywords=["函数调用", "function calling", "四步", "工具调用"],
         links=["docs/chapters/05-tool-use-mcp/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Tool Schema", "JSON Schema", "Tool Error Handling"],
         keywords=["Tool Schema", "JSON Schema", "description", "工具描述"],
         links=["docs/chapters/05-tool-use-mcp/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Model Context Protocol", "Function Calling",
                   "MCP Server", "MCP Client", "MCP Tools", "MCP Resources",
                   "MCP Transport"],
         keywords=["MCP", "函数调用", "MCP Server", "stdio"],
         links=["docs/chapters/05-tool-use-mcp/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Embedding", "Semantic Search", "Similarity Metrics"],
         keywords=["嵌入", "embedding", "语义搜索", "余弦相似度"],
         links=["docs/chapters/06-rag/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Chunking", "Chunk Size Tradeoffs"],
         keywords=["分块", "chunking", "块大小", "重叠"],
         links=["docs/chapters/06-rag/index.md"]),
    dict(bloom="Remember", difficulty="easy",
         concepts=["Lost-in-the-Middle Effect", "Context Window"],
         keywords=["中间迷失", "lost-in-the-middle", "U 形曲线", "上下文"],
         links=["docs/chapters/07-context-engineering/index.md"]),
    dict(bloom="Apply", difficulty="medium",
         concepts=["KV Cache", "Context Layering", "Token Pricing"],
         keywords=["KV 缓存", "前缀", "缓存折扣", "上下文分层"],
         links=["docs/chapters/07-context-engineering/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Checkpointing", "Long-Term Memory", "Context Persistence"],
         keywords=["检查点", "checkpoint", "长期记忆", "持久化"],
         links=["docs/chapters/09-agent-architecture/index.md",
                "docs/chapters/08-memory-systems/index.md"]),
    dict(bloom="Remember", difficulty="easy",
         concepts=["Tracing", "Trace Spans", "Observability"],
         keywords=["Trace", "Span", "追踪", "调用树"],
         links=["docs/chapters/11-evaluation-observability/index.md"]),
    dict(bloom="Analyze", difficulty="hard",
         concepts=["LLM-as-Judge", "Rubric Design", "Human Evaluation"],
         keywords=["LLM-as-Judge", "判官", "偏差", "rubric"],
         links=["docs/chapters/11-evaluation-observability/index.md"]),
    dict(bloom="Apply", difficulty="medium",
         concepts=["Hybrid Search", "Reranking"],
         keywords=["混合检索", "RRF", "BM25", "融合"],
         links=["docs/chapters/06-rag/index.md"]),
    # ---- Common Challenges ----
    dict(bloom="Apply", difficulty="medium",
         concepts=["Agent Loop", "Error Recovery", "Non-Determinism"],
         keywords=["死循环", "looping", "max_steps", "熔断"],
         links=["docs/chapters/01-agent-foundations/index.md",
                "docs/chapters/04-reasoning-planning/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Tool Schema", "Tool Error Handling", "Tool Selection"],
         keywords=["参数错误", "工具误用", "Schema", "错误消息"],
         links=["docs/chapters/05-tool-use-mcp/index.md"]),
    dict(bloom="Apply", difficulty="medium",
         concepts=["Scratchpad", "Summarization Strategy",
                   "History Truncation", "Lost-in-the-Middle Effect",
                   "Conversation History"],
         keywords=["遗忘", "草稿板", "scratchpad", "摘要", "长任务"],
         links=["docs/chapters/07-context-engineering/index.md"]),
    dict(bloom="Analyze", difficulty="hard",
         concepts=["Retrieval Evaluation", "Query Rewriting",
                   "Knowledge Base"],
         keywords=["RAG", "故障定位", "检索评估", "Recall@k"],
         links=["docs/chapters/06-rag/index.md"]),
    dict(bloom="Apply", difficulty="medium",
         concepts=["Prompt Versioning", "Prompt Evaluation",
                   "Prompt Chaining"],
         keywords=["打地鼠", "提示词版本", "黄金样例", "提示词链"],
         links=["docs/chapters/03-prompt-engineering/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Reflection", "Self-Critique", "Grounding"],
         keywords=["反思", "reflection", "自我批评", "接地"],
         links=["docs/chapters/04-reasoning-planning/index.md"]),
    # ---- Best Practices ----
    dict(bloom="Apply", difficulty="medium",
         concepts=["System Prompt Patterns", "System Prompt",
                   "Instruction Design", "Negative Instructions",
                   "Output Formatting"],
         keywords=["系统提示词", "system prompt", "结构", "负转正"],
         links=["docs/chapters/03-prompt-engineering/index.md"]),
    dict(bloom="Apply", difficulty="medium",
         concepts=["Memory Write Policy", "Agent Memory", "Memory Store"],
         keywords=["记忆写入", "write policy", "原子化", "记忆"],
         links=["docs/chapters/08-memory-systems/index.md"]),
    dict(bloom="Understand", difficulty="medium",
         concepts=["Agent Evaluation", "Golden Dataset",
                   "Regression Testing", "A/B Testing Agents",
                   "Failure Mode Analysis", "Tracing", "Observability"],
         keywords=["评估体系", "落地路线", "黄金数据集", "回归测试"],
         links=["docs/chapters/11-evaluation-observability/index.md"]),
    dict(bloom="Evaluate", difficulty="hard",
         concepts=["Retrieval-Augmented Generation", "Context Stuffing",
                   "Citation Tracking"],
         keywords=["RAG", "微调", "上下文填充", "技术选型"],
         links=["docs/chapters/06-rag/index.md"]),
    dict(bloom="Analyze", difficulty="hard",
         concepts=["Agent Communication", "Message Passing",
                   "Shared Memory"],
         keywords=["智能体通信", "结构化负载", "消息传递", "共享记忆"],
         links=["docs/chapters/10-multi-agent-workflows/index.md"]),
    dict(bloom="Apply", difficulty="medium",
         concepts=["Agent Design Canvas", "Requirements Analysis",
                   "Agent Specification"],
         keywords=["设计画布", "design canvas", "架构决策", "九个栏目"],
         links=["docs/chapters/13-capstone-project/index.md"]),
    dict(bloom="Analyze", difficulty="hard",
         concepts=["Safety Review", "Guardrails", "Least Privilege"],
         keywords=["安全审查", "残余风险", "纵深防御", "safety review"],
         links=["docs/chapters/13-capstone-project/index.md",
                "docs/chapters/12-safety-operations/index.md"]),
    # ---- Advanced Topics ----
    dict(bloom="Evaluate", difficulty="hard",
         concepts=["Reasoning Models", "Tool-Integrated Reasoning",
                   "Agent Evaluation"],
         keywords=["推理模型", "reasoning models", "test-time compute"],
         links=["docs/chapters/04-reasoning-planning/index.md",
                "docs/chapters/11-evaluation-observability/index.md"]),
    dict(bloom="Analyze", difficulty="hard",
         concepts=["Consensus Mechanisms", "Agent Debate",
                   "Multi-Agent System"],
         keywords=["共识机制", "投票", "辩论", "可靠性"],
         links=["docs/chapters/10-multi-agent-workflows/index.md"]),
    dict(bloom="Create", difficulty="hard",
         concepts=["Guardrails", "Input Validation", "Output Filtering",
                   "Permission Model", "Least Privilege"],
         keywords=["护栏", "guardrails", "纵深防御", "权限关卡"],
         links=["docs/chapters/12-safety-operations/index.md"]),
    dict(bloom="Evaluate", difficulty="hard",
         concepts=["Code-First vs Low-Code", "Framework Selection",
                   "Agent Frameworks"],
         keywords=["代码优先", "低代码", "low-code", "混合路线"],
         links=["docs/chapters/09-agent-architecture/index.md"]),
]

WORD_RE = re.compile(r"[A-Za-z0-9_]+")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
EXAMPLE_RE = re.compile(r"例如|比如|示例|类比|案例|想象")


def word_count(text: str) -> int:
    """CJK characters plus latin tokens — a bilingual 'word' count."""
    return len(WORD_RE.findall(text)) + len(CJK_RE.findall(text))


def parse_faq(text: str):
    """Return (frontmatter dict, [(category_en, question, answer)])."""
    if not text.startswith("---"):
        return {}, []
    fm_end = text.index("\n---", 3)
    fm = {}
    for line in text[3:fm_end].strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    body = text[fm_end + 4:]
    items, category, qcat, question, buf = [], None, None, None, []
    for line in body.splitlines():
        if line.startswith("## "):
            category = line[3:].strip()
        elif line.startswith("### "):
            if question is not None:
                items.append((qcat, question, "\n".join(buf).strip()))
            qcat = CATEGORIES[category]  # capture now, before the next H2
            question, buf = line[4:].strip(), []
        elif question is not None:
            buf.append(line)
    if question is not None:
        items.append((qcat, question, "\n".join(buf).strip()))
    return fm, items


def main():
    errors, warnings = [], []
    text = FAQ_MD.read_text(encoding="utf-8")
    fm, items = parse_faq(text)

    # --- structural validation ---
    if "title" not in fm or "description" not in fm:
        errors.append("frontmatter 缺少 title 或 description")
    if len(items) != len(METADATA):
        errors.append(f"问题数 {len(items)} 与元数据 {len(METADATA)} 不一致")
    for bad in ("TODO", "TBD", "占位", "FIXME", "XXX"):
        if bad in text:
            errors.append(f"发现占位符残留: {bad}")

    # --- link validation: no anchors, targets exist ---
    n_links = 0
    for target in LINK_RE.findall(text):
        if target.startswith("http"):
            continue
        n_links += 1
        if "#" in target:
            errors.append(f"锚点链接（禁止）: {target}")
        if not (FAQ_MD.parent / target).resolve().exists():
            errors.append(f"链接目标不存在: {target}")

    # --- markdown hygiene: blank line before lists/tables, question marks ---
    lines = text.splitlines()
    for i, line in enumerate(lines):
        stripped = line.strip()
        if (stripped.startswith("- ") or stripped.startswith("| ")) and i > 0:
            prev = lines[i - 1].strip()
            if prev and not (prev.startswith("- ") or prev.startswith("|")
                             or prev.startswith("#")):
                errors.append(f"第 {i + 1} 行列表/表格前缺少空行")
    for cat, q, a in items:
        if not q.endswith(("？", "?")):
            warnings.append(f"问题未以问号结尾: {q}")

    # --- merge metadata, build JSON ---
    questions, covered = [], set()
    for i, ((cat, q, a), meta) in enumerate(zip(items, METADATA), 1):
        questions.append({
            "id": f"faq-{i:03d}",
            "category": cat,
            "question": q,
            "answer": a,
            "bloom_level": meta["bloom"],
            "difficulty": meta["difficulty"],
            "concepts": meta["concepts"],
            "keywords": meta["keywords"],
            "source_links": meta["links"],
            "has_example": bool(EXAMPLE_RE.search(a)),
            "word_count": word_count(a),
        })
        covered.update(meta["concepts"])

    payload = {
        "faq_version": "1.0",
        "generated_date": "2026-08-01",
        "source_textbook": "智能体编程 Agentic Programming",
        "total_questions": len(questions),
        "questions": questions,
    }

    # --- concept coverage vs learning graph ---
    graph, indegree = [], {}
    for row in GRAPH_CSV.read_text(encoding="utf-8").splitlines()[1:]:
        cid, label, deps, tax = row.split(",", 3)
        graph.append(label)
        for d in deps.split(";"):
            d = d.strip()
            if d:
                indegree[d] = indegree.get(d, 0) + 1
    unknown = covered - set(graph)
    if unknown:
        warnings.append(f"元数据中存在图谱外概念: {sorted(unknown)}")
    gaps = [c for c in graph if c not in covered]
    label_by_id = {r.split(",", 2)[0]: r.split(",", 2)[1]
                   for r in GRAPH_CSV.read_text(encoding="utf-8").splitlines()[1:]}
    id_by_label = {v: k for k, v in label_by_id.items()}
    gap_ranked = sorted(gaps, key=lambda c: -indegree.get(id_by_label[c], 0))

    # --- statistics ---
    from collections import Counter
    bloom = Counter(q["bloom_level"] for q in questions)
    cats = Counter(q["category"] for q in questions)
    n_ex = sum(q["has_example"] for q in questions)
    n_linked = sum(1 for q in questions if LINK_RE.search(q["answer"]))
    wc = [q["word_count"] for q in questions]
    stats = {
        "total": len(questions),
        "categories": dict(cats),
        "bloom": dict(bloom),
        "bloom_pct": {k: round(100 * v / len(questions), 1)
                      for k, v in bloom.items()},
        "examples": f"{n_ex}/{len(questions)} ({round(100*n_ex/len(questions))}%)",
        "linked": f"{n_linked}/{len(questions)} ({round(100*n_linked/len(questions))}%)",
        "links_total": n_links,
        "avg_words": round(sum(wc) / len(wc)),
        "minmax_words": [min(wc), max(wc)],
        "coverage": f"{len(covered)}/{len(graph)} ({round(100*len(covered)/len(graph))}%)",
        "per_cat_words": {c: round(sum(q["word_count"] for q in questions
                                     if q["category"] == c) / cats[c])
                          for c in cats},
        "top_gaps": [(c, indegree.get(id_by_label[c], 0)) for c in gap_ranked[:25]],
        "gaps_count": len(gaps),
    }

    print(json.dumps({"errors": errors, "warnings": warnings, "stats": stats},
                     ensure_ascii=False, indent=2))
    if errors:
        print("VALIDATION FAILED", file=sys.stderr)
        sys.exit(1)
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"\nWROTE {OUT_JSON} ({OUT_JSON.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
