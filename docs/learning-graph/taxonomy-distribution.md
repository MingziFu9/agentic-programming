# 概念分类分布报告

> 本报告由 `taxonomy-distribution.py` 脚本自动生成，统计 200 个概念在 13 个分类中的分布均衡性。概念名为英文（与图谱数据一致）。

## 总览

- **概念总数**：200
- **分类数**：13
- **平均每类概念数**：15.4

## 分布总表

| 分类 | TaxonomyID | 数量 | 占比 | 状态 |
|------|-----------|------|------|------|
| Tool Use & MCP | TOOL | 19 | 9.5% | ✅ |
| LLM Core | LLM | 18 | 9.0% | ✅ |
| Multi-Agent & Workflows | MULTI | 18 | 9.0% | ✅ |
| Prompt Engineering | PROMPT | 17 | 8.5% | ✅ |
| Context Engineering | CTX | 16 | 8.0% | ✅ |
| Agent Architecture | ARCH | 16 | 8.0% | ✅ |
| Evaluation & Observability | EVAL | 16 | 8.0% | ✅ |
| RAG & Retrieval | RAG | 15 | 7.5% | ✅ |
| Agent Foundations | FUND | 14 | 7.0% | ✅ |
| Reasoning & Planning | REASON | 14 | 7.0% | ✅ |
| Memory Systems | MEM | 14 | 7.0% | ✅ |
| Safety & Operations | SAFE | 14 | 7.0% | ✅ |
| Capstone Project | CAP | 9 | 4.5% | ✅ |

## 可视化分布

```
Tool Use & MCP            ████  19 (  9.5%)
LLM Core                  ████  18 (  9.0%)
Multi-Agent & Workflows   ████  18 (  9.0%)
Prompt Engineering        ████  17 (  8.5%)
Context Engineering       ████  16 (  8.0%)
Agent Architecture        ████  16 (  8.0%)
Evaluation & Observabilit ████  16 (  8.0%)
RAG & Retrieval           ███  15 (  7.5%)
Agent Foundations         ███  14 (  7.0%)
Reasoning & Planning      ███  14 (  7.0%)
Memory Systems            ███  14 (  7.0%)
Safety & Operations       ███  14 (  7.0%)
Capstone Project          ██   9 (  4.5%)
```

## 均衡性分析

### ✅ 无超配分类

所有分类均低于 30% 上限，分布均衡（极差仅 5.0%）。未使用 MISC 兜底分类，说明分类体系对本课程内容覆盖充分。

## 分类明细

各类包含的概念如下（编号即概念 ID）：

### Tool Use & MCP（TOOL）— 19 个（9.5%）

- 65. Tool Use
- 66. Function Calling
- 67. Tool Schema
- 68. JSON Schema
- 69. Parallel Tool Calls
- 70. Tool Selection
- 71. Tool Error Handling
- 72. Code Execution Tool
- 73. Web Search Tool
- 74. File System Tool
- 75. API Integration
- 76. Idempotency
- 77. Model Context Protocol
- 78. MCP Server
- 79. MCP Client
- *……另有 4 个*

### LLM Core（LLM）— 18 个（9.0%）

- 15. Large Language Model
- 16. Token
- 17. Context Window
- 18. Temperature
- 19. System Prompt
- 20. Inference
- 21. Tokenization
- 22. Top-P Sampling
- 23. Hallucination
- 24. Model Parameters
- 25. Pretraining
- 26. Instruction Tuning
- 27. Context Length Limits
- 28. Model Selection
- 29. Latency
- *……另有 3 个*

### Multi-Agent & Workflows（MULTI）— 18 个（9.0%）

- 144. Multi-Agent System
- 145. Agent Communication
- 146. Orchestrator-Workers
- 147. Hierarchical Teams
- 148. Peer-to-Peer Agents
- 149. Agent Roles
- 150. Shared Memory
- 151. Message Passing
- 152. Agent Debate
- 153. Supervisor Pattern
- 154. Swarm Intelligence
- 155. Consensus Mechanisms
- 156. Router Pattern
- 157. Sequential Pipeline
- 158. Parallelization Pattern
- *……另有 3 个*

### Prompt Engineering（PROMPT）— 17 个（8.5%）

- 33. Prompt Engineering
- 34. Instruction Design
- 35. Few-Shot Prompting
- 36. Zero-Shot Prompting
- 37. Role Prompting
- 38. Output Formatting
- 39. Prompt Templates
- 40. Chain-of-Thought
- 41. Prompt Chaining
- 42. Negative Instructions
- 43. Delimiters
- 44. Prompt Versioning
- 45. Persona Design
- 46. Context Injection
- 47. Prompt Evaluation
- *……另有 2 个*

### Context Engineering（CTX）— 16 个（8.0%）

- 49. Prompt Compression
- 99. Context Stuffing
- 100. Context Engineering
- 101. Context Assembly
- 102. Context Compression
- 103. Context Isolation
- 104. Context Persistence
- 105. Scratchpad
- 106. Conversation History
- 107. History Truncation
- 108. Summarization Strategy
- 109. Context Layering
- 110. Just-in-Time Context
- 111. Context Poisoning
- 112. Lost-in-the-Middle Effect
- *……另有 1 个*

### Agent Architecture（ARCH）— 16 个（8.0%）

- 128. Agent Architecture
- 129. Agent Runtime
- 130. Event Loop
- 131. State Machine
- 132. Agent State Machine
- 133. Graph-Based Orchestration
- 134. Sub-Agent
- 135. Agent-as-Tool Pattern
- 136. Streaming Responses
- 137. Interrupt Handling
- 138. Checkpointing
- 139. Agent Frameworks
- 140. Framework Selection
- 141. Code-First vs Low-Code
- 142. Agent Specification
- *……另有 1 个*

### Evaluation & Observability（EVAL）— 16 个（8.0%）

- 162. Agent Evaluation
- 163. Task Success Rate
- 164. Trajectory Evaluation
- 165. LLM-as-Judge
- 166. Golden Dataset
- 167. Regression Testing
- 168. A/B Testing Agents
- 169. Human Evaluation
- 170. Rubric Design
- 171. Observability
- 172. Tracing
- 173. Trace Spans
- 174. Debug Logging
- 175. Token Cost Analysis
- 176. Failure Mode Analysis
- *……另有 1 个*

### RAG & Retrieval（RAG）— 15 个（7.5%）

- 84. Retrieval-Augmented Generation
- 85. Embedding
- 86. Vector Database
- 87. Semantic Search
- 88. Chunking
- 89. Chunk Size Tradeoffs
- 90. Similarity Metrics
- 91. Indexing Pipeline
- 92. Query Rewriting
- 93. Hybrid Search
- 94. Reranking
- 95. Retrieval Evaluation
- 96. Grounding
- 97. Citation Tracking
- 98. Knowledge Base

### Agent Foundations（FUND）— 14 个（7.0%）

- 1. Intelligent Agent
- 2. Agent Loop
- 3. Agent Autonomy
- 4. Agent vs Chatbot
- 5. Environment
- 6. State
- 7. Goal-Oriented Behavior
- 8. Perception
- 9. Action Space
- 10. Agent Component Model
- 11. Agentic Workflow
- 12. Non-Determinism
- 13. Human-in-the-Loop
- 14. Agent Design Tradeoffs

### Reasoning & Planning（REASON）— 14 个（7.0%）

- 51. Agent Reasoning
- 52. Task Decomposition
- 53. ReAct Pattern
- 54. Plan-and-Execute
- 55. Reflection
- 56. Self-Critique
- 57. Tree-of-Thoughts
- 58. Subgoal Setting
- 59. Reasoning Models
- 60. Tool-Integrated Reasoning
- 61. Planning Horizon
- 62. Error Recovery
- 63. Thought-Action-Observation
- 64. Reactive Planning

### Memory Systems（MEM）— 14 个（7.0%）

- 114. Agent Memory
- 115. Short-Term Memory
- 116. Long-Term Memory
- 117. Semantic Memory
- 118. Episodic Memory
- 119. Procedural Memory
- 120. Memory Write Policy
- 121. Memory Retrieval
- 122. Memory Consolidation
- 123. Forgetting Strategies
- 124. User Profiling
- 125. Session State
- 126. Memory Privacy
- 127. Memory Store

### Safety & Operations（SAFE）— 14 个（7.0%）

- 178. Prompt Injection
- 179. Jailbreaking
- 180. Guardrails
- 181. Input Validation
- 182. Output Filtering
- 183. Least Privilege
- 184. Permission Model
- 185. Data Exfiltration Risk
- 186. Secrets Management
- 187. Audit Trail
- 188. Rate Limiting
- 189. Cost Budgeting
- 190. Session Management
- 191. Graceful Degradation

### Capstone Project（CAP）— 9 个（4.5%）

- 192. Capstone Project
- 193. Requirements Analysis
- 194. Agent Design Canvas
- 195. Tool Inventory Design
- 196. Evaluation Plan
- 197. Safety Review
- 198. Deployment Checklist
- 199. Demo and Documentation
- 200. Capstone Retrospective

## 使用建议

- 分类用于图谱可视化的着色（与查看器图例一致）
- 按分类组织教学单元与评估
- 在交互工具中按主题区域导航

---

*报告由 learning-graph-reports/taxonomy_distribution.py 生成*
