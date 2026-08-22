# 学习图谱质量校验报告

> 本报告由 `analyze-graph.py` 脚本自动生成，用图算法对学习图谱做质量体检。概念名为英文（与图谱数据一致）。

## 总览

- **概念总数**：200
- **基础概念**（无先修依赖，被其他概念依赖）：7
- **终端节点**（没有后继依赖它们，但自身有先修依赖）：103
- **孤立节点**（完全没有边连接）：0
- **有依赖的概念**：193
- **平均每概念依赖数**：1.22

## 图结构校验

- **合法 DAG 结构**：✅ 是
- **自依赖**：未检测到 ✅
- **检测到环**：0

## 基础概念

以下概念没有先修要求，是学习路径的入口：

- **1**: Intelligent Agent
- **5**: Environment
- **6**: State
- **12**: Non-Determinism
- **15**: Large Language Model
- **68**: JSON Schema
- **75**: API Integration

## 依赖链分析

- **最长依赖链长度**：8

### 最长学习路径

1. **Large Language Model** (ID: 15)
2. **System Prompt** (ID: 19)
3. **Prompt Engineering** (ID: 33)
4. **Output Formatting** (ID: 38)
5. **Function Calling** (ID: 66)
6. **Model Context Protocol** (ID: 77)
7. **MCP Server** (ID: 78)
8. **MCP Tools** (ID: 80)

## 终端节点分析

终端节点指"没有概念依赖它们、但自身有先修依赖"的概念，代表学习路径的自然终点——多为专题化或收束性概念。

- **终端节点总数**：103（占全部概念的 51.5%）
- **参考健康区间**：5–40%

位于学习路径终点的概念（部分列举）：

- **4**: Agent vs Chatbot
- **8**: Perception
- **21**: Tokenization
- **22**: Top-P Sampling
- **32**: Model Capability Tiers
- **36**: Zero-Shot Prompting
- **42**: Negative Instructions
- **43**: Delimiters
- **48**: System Prompt Patterns
- **49**: Prompt Compression
- **50**: Multilingual Prompting
- **56**: Self-Critique
- **57**: Tree-of-Thoughts
- **58**: Subgoal Setting
- **59**: Reasoning Models
- **60**: Tool-Integrated Reasoning
- **61**: Planning Horizon
- **63**: Thought-Action-Observation
- **64**: Reactive Planning
- **69**: Parallel Tool Calls

*……另有 83 个*

## 孤立节点分析

孤立节点指既无入边也无出边、完全游离的概念——每个概念都应与图相连。

- **孤立节点总数**：0

✅ 未检测到孤立节点，所有概念都已连入图谱。

## 连通分量

- **连通分量数量**：1

✅ 所有概念连通于同一张图。

## 入度分析

被最多其他概念列为先修的前 10 个概念（全书的"枢纽概念"）：

| 排名 | 概念 ID | 概念名 | 入度 |
|------|---------|--------|------|
| 1 | 33 | Prompt Engineering | 13 |
| 2 | 15 | Large Language Model | 11 |
| 3 | 128 | Agent Architecture | 8 |
| 4 | 162 | Agent Evaluation | 8 |
| 5 | 100 | Context Engineering | 7 |
| 6 | 1 | Intelligent Agent | 6 |
| 7 | 11 | Agentic Workflow | 6 |
| 8 | 65 | Tool Use | 6 |
| 9 | 116 | Long-Term Memory | 6 |
| 10 | 144 | Multi-Agent System | 6 |

## 依赖数分布

| 先修依赖数 | 概念数量 |
|-----------|----------|
| 0 | 7 |
| 1 | 154 |
| 2 | 36 |
| 3 | 3 |

## 改进建议

- ℹ️ **终端节点比例偏高**（51.5%）：可考虑让部分终端概念成为进阶概念的先修
- ✅ **DAG 结构验证通过**：图支持合法的学习路径推进
- ℹ️ **可补充交叉依赖**：更多连接能形成更丰富的学习路径

---

*报告由 learning-graph-reports/analyze_graph.py 生成*
