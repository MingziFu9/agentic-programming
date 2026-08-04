---
title: 工具使用与 MCP Tool Use & MCP
description: 函数调用全链路、工具 Schema 与 JSON Schema、工具选择与并行调用、错误处理与幂等性、三大内置工具与沙箱化、API 集成原则与 MCP 体系
generated_by: kimi-code skill chapter-content-generator
date: 2026-07-30 01:33:38
version: 0.09
---

# 工具使用与 MCP Tool Use & MCP

## Summary

智能体通过工具改变世界。本章覆盖函数调用（Function Calling）的完整链路——模式定义、工具选择、并行调用、错误处理，介绍代码执行、搜索、文件系统等常见内置工具与 API 集成原则，并系统讲解 Model Context Protocol 的 Server/Client/资源/传输体系。

## Concepts Covered

This chapter covers the following 19 concepts from the learning graph:

1. Tool Use
2. Function Calling
3. Tool Schema
4. JSON Schema
5. Parallel Tool Calls
6. Tool Selection
7. Tool Error Handling
8. Code Execution Tool
9. Web Search Tool
10. File System Tool
11. API Integration
12. Idempotency
13. Model Context Protocol
14. MCP Server
15. MCP Client
16. MCP Tools
17. MCP Resources
18. MCP Transport
19. Tool Sandboxing

## Prerequisites

This chapter builds on concepts from:

- [Chapter 1: 智能体基础概念 Agent Foundations](../01-agent-foundations/index.md)
- [Chapter 2: 大语言模型核心 LLM Core](../02-llm-core/index.md)
- [Chapter 3: 提示词工程 Prompt Engineering](../03-prompt-engineering/index.md)

---

## 从一条编造的退货率说起

财务同事在你刚上线的内部问答 bot 里问："上个月华东区的退货率是多少？"bot 用流利、自信、格式工整的中文回答："3.7%，环比下降 0.4 个百分点。"数字是编的——模型从没见过你们的退货数据，它只是知道"退货率的回答应该长什么样"。你被投诉的那个下午，得到的教训非常具体：语言模型的知识截止到训练那天，而且它永远无法替你打开数据库。

这个问题不能靠换更大的模型解决，只能靠"接上手"解决：把"查询退货数据"做成一个工具，让模型在需要时请求调用它，用真实数据替换它的即兴发挥。第 1 章说过，智能体通过工具改变世界；第 4 章的 ReAct 循环里，每个 Action 都是一次工具调用。本章把这条链路拆成工程细节：函数调用怎么工作、工具怎么描述模型才不会用错、并行调用与错误处理怎么做、常见内置工具怎么落地、内部 API 怎么包装，以及如何用 MCP 把工具做成一次建设、处处可用的标准件。

## 工具使用（Tool Use）：模型只动口，代码才动手

**工具使用（Tool Use）**是智能体通过调用外部函数或服务来感知或改变环境的能力。在第 1 章的组件模型里，工具定义了智能体的行动空间；在工程实现上，工具就是你写的一段普通代码——一个 Python 函数、一次 HTTP 请求——外加一份给模型看的"使用说明书"。

有一个事实必须刻进脑子里：**模型本身从不执行任何工具**。它只做一件事——生成一段结构化的"调用请求"文本。真正连接数据库、扣款、发邮件的，是你编排层的代码。这个"动口/动手"的分工是全部工具安全设计的前提：你可以在执行环节插入校验、审批、沙箱，因为执行权从头到尾都在你手里。

## 函数调用（Function Calling）全链路

**函数调用（Function Calling）**是模型以结构化格式（通常是 JSON）输出工具调用请求的能力：模型不再只用自然语言回答，还可以在响应里返回"请调用 `query_sales`，参数是 `{"region": "华东"}`"这样的结构化请求。OpenAI 在 2023 年年中把这一能力引入主流 API，随后 Anthropic、Google 等厂商跟进；截至 2026 年，它已是所有主流模型的标准能力，各家 API 的字段名略有差异，机制完全一致。

一次完整的函数调用往返包含四步：

1. **声明**：你在请求中附上可用工具的 Schema 列表，连同用户消息一起发给模型
2. **请求**：模型判断需要工具，在响应中返回一个或多个工具调用对象（工具名 + 参数 JSON），而不是最终答案
3. **执行**：你的代码收到调用请求，校验并执行对应函数，拿到结果
4. **回传**：把结果作为一条工具角色的消息追加进对话，再次调用模型——它基于真实结果生成最终答复，或发起下一轮调用

第 3 步是整个链路的咽喉。模型在这一步之外没有任何权限：参数校验、风险分级、人工审批（第 1 章的审批关卡就插在这里）、沙箱执行，都落在这一步。第 4 步则是循环的接口——多轮调用正是第 4 章 ReAct 循环在 API 层面的样子。

下面的交互图把这次往返画成了可点击的时序，你可以逐节点查看每一步的数据形态与控制权归属。

#### Diagram: 函数调用四步往返时序图

<iframe src="../../sims/function-calling-flow/main.html" width="100%" height="542px" scrolling="no"></iframe>

[全屏运行：函数调用四步往返时序图](../../sims/function-calling-flow/main.html){ .md-button }

[查看本模拟的教学规格](../../sims/function-calling-flow/index.md){ .md-button .md-button--primary }

## 工具模式（Tool Schema）与 JSON Schema：写给模型看的使用说明书

模型凭什么知道该调 `query_sales`、参数该填什么？凭你在请求里附上的**工具模式（Tool Schema）**——一份描述工具的元数据：名称、用途说明、参数结构。Schema 是模型选择和使用工具的**唯一依据**：模型没见过你的代码，它对工具的全部认知都来自这段描述。Schema 写得含糊，模型就只能在调用时猜测——第 1 章讲的"工具误用"，一半以上的根因是 Schema 质量问题。

参数部分用 **JSON Schema** 描述。JSON Schema 是描述 JSON 数据结构的一套行业标准词汇表：`type` 声明类型、`properties` 列出字段、`required` 标出必填、`enum` 收敛取值、`description` 逐字段说明。它原本是 API 校验标准，在函数调用里身兼两职：既告诉模型"该怎么填"，也让编排层可以用现成的校验器机械地检查模型填得对不对。

在展示完整示例之前先说明结构：下面的 JSON 是"查询销售数据"工具的 Schema，采用主流 API 通用的外层包装（`type: "function"` 加 `function` 对象），参数部分是标准 JSON Schema。注意每个字段的 `description` 都精确到格式与单位。

```json
{
  "type": "function",
  "function": {
    "name": "query_sales",
    "description": "查询某区域某季度的销售额（人民币万元）。仅覆盖 2023 年以来的数据；需要实时明细或对账数据时请改用 export_orders。",
    "parameters": {
      "type": "object",
      "properties": {
        "region": {
          "type": "string",
          "description": "区域名称，必须是完整大区名，不接受缩写",
          "enum": ["华东", "华南", "华北", "西南"]
        },
        "quarter": {
          "type": "string",
          "description": "季度，格式严格为 YYYQQn，如 2025Q2"
        }
      },
      "required": ["region", "quarter"],
      "additionalProperties": false
    }
  }
}
```

把这份 Schema 拆开看，三个要素各有讲究：

- **name**：动词化、无歧义。`query_sales` 一眼可读；`data` 或 `do_thing` 是灾难——模型靠名字做第一轮候选筛选
- **description**：这是写给模型看的文档，不是写给 IDE 的注释。要说清三件事：这个工具做什么、什么时候**不要**用它（例中明确把对账需求导流给另一个工具）、参数的格式与单位。空 description 或一行"查询数据"是生产事故的高发区
- **parameters**：`enum` 把自由文本收敛成有限集合，直接消灭一类填参错误；`required` 与 `additionalProperties: false` 让编排层可以机械校验；日期、枚举、单位的格式约定全部写进字段的 description

经验法则：**把 Schema 当作给一位聪明但完全不了解你系统的新同事写的 API 文档**。模型填错参数时，先怀疑 Schema，再怀疑模型——这是调试工具调用问题时的排查顺序。

一个真实的调试案例可以说明这条顺序的价值。某团队的客服智能体在"查近三个月工单"时总是返回空：模型把 `days` 参数填成 `"三个月"`，而工具期望整数。第一反应是骂模型笨，但看一眼 Schema 就该脸红——description 里只写了"查询工单"，对 `days` 只字未提。修法不是换模型，而是把 description 改成"查询最近 N 天的工单，days 为正整数，如 90"，并把错误返回改成"days 应为正整数天数，收到「三个月」"。改完这类填参错误基本消失：**大多数"模型不会用工具"，本质是"你没把工具说明白"**。

## 一个可运行的本地调度循环

到目前为止，"模型"一侧还是黑盒。下面的代码把第 2、3 步在你本地跑通：不依赖任何 API Key，用一个规则函数模拟模型返回的调用请求，重点演示编排层如何**解析请求、校验参数、执行、回传**——这部分代码在接真实模型时几乎原样保留。代码分两块，第一块是工具实现与注册表。

```python
import json

def query_sales(region: str, quarter: str) -> dict:
    """查询某区域某季度销售额（万元）。quarter 格式: YYYQQn，如 2025Q2。"""
    db = {("华东", "2025Q2"): 952.0, ("华东", "2024Q2"): 800.0}
    if region not in {"华东", "华南", "华北", "西南"}:
        return {"error": f"非法区域: {region}，可选: 华东/华南/华北/西南"}
    if (region, quarter) not in db:
        return {"error": f"无数据: {region} {quarter}，仅覆盖部分季度"}
    return {"region": region, "quarter": quarter, "sales": db[(region, quarter)]}

TOOLS = {"query_sales": query_sales}   # 工具注册表: 名称 -> 可调用对象
```

第二块是调度函数：它接收模型返回的调用请求列表（结构与真实 API 的 `tool_calls` 对齐——`id`、`name`、`arguments` 为 JSON 字符串），逐个校验执行，产出可追加进对话的工具消息。

```python
def dispatch(tool_calls: list) -> list:
    """执行模型返回的工具调用请求，返回工具消息列表。"""
    messages = []
    for call in tool_calls:
        name, args = call["name"], json.loads(call["arguments"])
        if name not in TOOLS:                        # 模型可能编造工具名
            result = {"error": f"未知工具: {name}"}
        else:
            try:
                result = TOOLS[name](**args)
            except TypeError as e:                   # 参数缺失/多余/类型不符
                result = {"error": f"参数错误: {e}"}
        messages.append({"role": "tool", "tool_call_id": call["id"],
                         "content": json.dumps(result, ensure_ascii=False)})
    return messages

# 模拟模型的一轮响应: 请求查询华东 2025Q2
mock_response = [{"id": "call_1", "name": "query_sales",
                  "arguments": '{"region": "华东", "quarter": "2025Q2"}'}]
for msg in dispatch(mock_response):
    print(msg["content"])
```

运行后输出 `{"region": "华东", "quarter": "2025Q2", "sales": 952.0}`。注意 `dispatch` 里的两层防御：模型可能返回不存在的工具名（幻觉的一种），也可能返回结构上匹配但签名不符的参数——这两类错误都不该让循环崩溃，而是变成结构化错误结果回传给模型，让它自我修正（错误处理的完整讨论在后文）。接真实模型时，你只需把 `mock_response` 换成 API 响应里的 `tool_calls` 字段，循环其余部分不变。

## 工具选择（Tool Selection）：工具越多，错得越多

当一个智能体挂着几十上百个工具时，新问题出现了。**工具选择（Tool Selection）**是模型从可用工具集中挑出当前任务该用的那个（并填对参数）的过程。它看起来是模型能力问题，实际上首先是你的工具集设计问题。

影响选择质量的三个因素，按你的可控性排序：

- **工具数量**：候选越多，混淆越多。经验值（因模型而异）：单个智能体同时挂十几个边界清晰的工具通常是安全的；超过这个量级，选错率明显上升
- **描述区分度**：两个工具功能重叠、描述相似（`get_user` 与 `fetch_user_info`），模型只能靠猜测二选一；每个工具存在的理由，应该能在它的 description 里用一句话说清
- **参数相似度**：多个工具都接收 `query` 字符串但语义不同，模型会把 A 的用法套到 B 上

对应的工程对策有三条。第一，按任务域**动态加载工具子集**：客服场景只挂订单与工单工具，不挂财务工具，路由逻辑放在编排层。第二，合并粒度遵循"语义清晰优先"：宁可 5 个职责单一的工具，不要 1 个参数爆炸的万能工具，也不要 30 个碎工具。第三，定期用评估集检查"选错工具"在失败案例中的占比（第 11 章的方法），工具集的调整要像改代码一样走评审。这些与第 1 章"最小行动空间"的原则一脉相承：行动空间不是越大越强，是越清晰越强。

下面的交互图表让你直观感受工具数量与描述质量对选择成功率的影响。

#### Diagram: 工具数量与选择准确率的关系

<iframe src="../../sims/tool-selection-curve/main.html" width="100%" height="502px" scrolling="no"></iframe>

[全屏运行：工具数量与选择准确率的关系](../../sims/tool-selection-curve/main.html){ .md-button }

[查看本模拟的教学规格](../../sims/tool-selection-curve/index.md){ .md-button .md-button--primary }

## 并行工具调用（Parallel Tool Calls）：一轮往返办完多件事

回顾函数调用四步往返的第 2 步：模型的一次响应可以返回**多个**调用请求。**并行工具调用（Parallel Tool Calls）**指的就是这种能力：当多个调用相互独立时，模型在同一轮里把它们一起发出（前面 `dispatch` 接收的 `tool_calls` 列表天然支持多个元素），编排层并行执行后把结果一次性回传，下一轮模型基于全部结果作答。

价值很直接：N 个独立调用从 N 轮往返压缩成 1 轮，延迟和 Token 开销（每轮都要重发一遍上下文）都随之下降。典型场景是跨系统信息聚合——"把张三的待处理订单、最近工单与账户余额都查一下"，三个查询互不依赖，一轮并行搞定。

但有一条硬约束：**只有无依赖的调用才能并行**。如果调用 B 的参数依赖调用 A 的结果（先按手机号查到用户 ID，再用 ID 查订单），两个调用必须串行成两轮。判断依赖关系是模型根据上下文做的，但编排层要兜底：执行前检查参数里是否引用了尚不存在的中间值。工程上还有两条配套建议：

- 编排层默认按并行设计（线程池或异步 IO 执行一批调用），但给每个调用独立的错误隔离——一个工具失败不应拖垮同批的其他调用，各自返回结果或结构化错误
- 对写操作保持警惕：并行只应作用于只读或彼此完全独立的写操作；两个写操作并行时，执行顺序不再确定，审计与回滚都会变复杂

## 工具错误处理（Tool Error Handling）与幂等性（Idempotency）

工具会失败：网络超时、参数非法、权限不足、查无数据。**工具错误处理（Tool Error Handling）**在第 4 章错误恢复的基础上更进一步：**错误首先是一种信息，其次才是一个问题**。模型是非常优秀的错误恢复者——只要它看得懂错误。因此第一原则是：把错误做成结构化、可行动的 Observation 回传给模型，而不是让异常穿透循环、也不是静默吞掉。

一条"可行动"的错误消息长这样：`{"error": "参数 quarter 格式错误：收到「2025年第二季度」，应为 YYYQQn，如 2025Q2"}`——它告诉模型哪里错、正确格式是什么，下一轮模型大概率能自我修正。对比一下反面教材：裸堆栈 `TypeError: ...` 模型只能瞎猜，而静默失败（出错时返回空结果）更糟，模型会据此推断"没有数据"并给出错误结论。写错误消息的标准与写 Schema 相同：读者是模型。

编排层还要守好后门，防止模型在错误里打转：

- **重试上限**：同一工具连续失败 N 次（经验值 2–3 次）即熔断，转入换策略或升级人工
- **重复检测**：同一工具加同一参数重复出现，多半是死循环前兆（第 1 章），直接拦截
- **错误归类**：瞬时错误（限流、超时）由编排层自动退避重试，不必消耗模型的决策；参数与逻辑错误才回传给模型处理

重试机制引出最后一个、也是最危险的问题：同一个调用可能被执行多次。**幂等性（Idempotency）**指同一操作执行一次与执行多次的效果相同。查询天然幂等；写入则不然——"创建订单"执行两次就是两笔订单。智能体场景里重试与重放是常态（网络重试、模型重发、从检查点续跑），所以写操作工具必须人为保证幂等。业界的标准做法是**幂等键（Idempotency Key）**：客户端为每次逻辑操作生成唯一键随请求提交，服务端对相同键返回首次执行的结果而不是重复执行——Stripe 的支付 API 就是这一做法的公开范例。

下面的可运行示例演示幂等键如何挡住重复执行。设计说明：`create_order` 模拟订单服务，内部用字典记录已处理的幂等键；第二次以相同键调用时直接回放首次结果，不重复"创建"。

```python
ORDERS, PROCESSED_KEYS = {}, {}

def create_order(idempotency_key: str, customer: str, amount: float) -> dict:
    """创建订单。相同 idempotency_key 重复调用返回首次结果，不会重复创建。"""
    if idempotency_key in PROCESSED_KEYS:          # 命中幂等键: 直接回放首次结果
        return {"order_id": PROCESSED_KEYS[idempotency_key], "deduplicated": True}
    order_id = f"ORD-{len(ORDERS) + 1:04d}"
    ORDERS[order_id] = {"customer": customer, "amount": amount}   # 真实写操作
    PROCESSED_KEYS[idempotency_key] = order_id
    return {"order_id": order_id, "deduplicated": False}

key = "req-20260729-zhang3-001"           # 客户端为这次逻辑操作生成的唯一键
print(create_order(key, "张三", 199.0))   # 首次: 真正创建
print(create_order(key, "张三", 199.0))   # 重试/重放: 返回同一订单，不重复创建
```

输出里第二次调用带 `"deduplicated": True`，且与首次共享同一个订单号。工程纪律：**任何写操作工具，要么天然幂等（如"把状态设置为 X"），要么接受幂等键参数**——这条纪律的优先级高于模型的聪明才智。

## 三大内置工具与工具沙箱化

有些能力太常用，平台与框架把它们做成了"内置工具"。截至 2026 年，三类内置工具几乎出现在所有智能体产品里，认识它们的机制与风险是使用它们的前提：

- **代码执行工具（Code Execution Tool）**：让模型生成代码并在受控环境中运行，把"计算、分析、画图"从模型的弱项变成强项。OpenAI 的 Code Interpreter 与 Anthropic 的代码执行工具都是平台内置形态（截至 2026 年）；典型用法是上传一份 CSV，模型写 pandas 代码算指标、出图表。机制上要记住：被执行的代码是模型**即兴生成**的——它可能写错、可能有副作用，在极端的提示注入场景下甚至可能是恶意的
- **网页搜索工具（Web Search Tool）**：把搜索引擎包装成工具，解决模型知识截止的问题。主流平台提供内置搜索工具，也有 Tavily、Exa、Brave Search 等第三方搜索 API 供自建（截至 2026 年）。两个工程要点：返回的通常是摘要片段而非网页全文，需要全文时再让模型抓取具体页面（这正是第 6 章 RAG 的前奏）；搜索结果是时效性外部信息，来源可靠性参差，关键事实应要求模型引用来源
- **文件系统工具（File System Tool）**：把列目录、读文件、写文件、改文件暴露给模型，是编码智能体的标配（Claude Code 等 CLI 智能体的 Read/Edit/Write 工具组）。工程要点：必须限定可访问的根目录并拒绝路径越界（`../` 逃逸）；写操作要可回滚（先备份或走版本控制）；删除类操作应默认排除在工具集之外

三类工具的风险画像不同，但共享同一道防线。**工具沙箱化（Tool Sandboxing）**是在隔离环境中执行高风险工具调用、严格限制其可触及资源的机制。具体手段按成本从低到高排列：进程内权限收敛（禁网络、只读文件句柄）→ 容器隔离（独立文件系统与网络命名空间）→ 独立执行服务（远程沙箱，凭证按需申请）。配套纪律包括网络出口白名单、CPU/内存/时长限额、凭证按需注入而非环境全量下发。经验法则：**凡执行模型生成内容（代码、SQL、shell 命令）的工具，永远沙箱化**；沙箱边界按"最坏情况下这段生成物会做什么"来画，而不是按"正常情况下它会做什么"来画。更完整的威胁模型与护栏体系见第 12 章。

把三类工具的机制与防护要求归纳如下，内容均来自上文的展开：

| 内置工具 | 典型用途 | 主要风险 | 必备防护 |
|----------|----------|----------|----------|
| 代码执行 | 数据分析、计算、出图 | 模型即兴代码的副作用与注入 | 沙箱隔离、网络白名单、资源限额 |
| 网页搜索 | 时效信息、事实核查 | 来源不可靠、摘要失真 | 要求引用来源、结果裁剪、次数预算 |
| 文件系统 | 编码、文档处理 | 路径越界、误删误改 | 根目录约束、写操作可回滚、禁删 |

## API 集成（API Integration）：把内部系统包成工具

大多数企业场景里，你要包装的不是搜索引擎，而是自家系统：订单、工单、CRM、ERP。**API 集成（API Integration）**是把内部或第三方 API 包装为智能体工具的工程实践。它的第一原则可能违反直觉：**不要按 API 端点的形状设计工具，要按任务的形状设计工具**。直接把 50 个 REST 端点透传成 50 个工具，会把工具选择问题炸给模型；正确做法是把"查订单物流"封装成一个工具——内部编排三个端点的调用，模型只见一个语义完整的动作。

其余原则逐条列清：

- **窄接口**：每个工具只做一件事，参数少而明确；复杂业务流程在工具内部编排，不暴露给模型
- **凭证不出编排层**：鉴权逻辑与密钥由代码持有，模型发起调用请求时看不到也不需要看到任何密钥；凭证在工具执行时由代码注入
- **读写分离**：只读工具与写工具分开命名、分开授权；写工具默认走第 1 章的动作分级与审批通道
- **限流与配额内置**：在工具内部实现速率限制与调用配额，既保护下游系统，也保护你的账单
- **返回裁剪**：只回模型完成任务所需的字段，别把整页原始 JSON 倒进上下文——那是 Token 预算与注意力的双重浪费，上下文组装的系统方法见第 7 章

## Model Context Protocol（MCP）：工具的标准化接口

到目前为止，你是为每一个智能体应用手写一套工具集成。当组织里有 M 个智能体应用（IDE 助手、CLI 智能体、客服 bot）和 N 个能力提供方（Git、数据库、内部服务），两两适配就是 M×N 的重复劳动——每换一个应用，全部重写一遍。**Model Context Protocol（MCP）**就是为消灭这个 M×N 问题而生的开放协议：Anthropic 于 2024 年底将其开源，截至 2026 年已被主流模型厂商、IDE 与智能体框架广泛采用。社区常给它的类比是"智能体工具的 USB-C"：能力方按标准实现一次，任何支持 MCP 的应用即插即用。

MCP 的架构有三个角色：

- **Host（宿主）**：智能体应用本体——IDE、CLI 智能体、聊天应用，是发起连接并最终使用能力的一方
- **MCP Client（MCP 客户端）**：Host 内部的协议组件，与每个 Server 维持一对一连接，负责协议握手、能力发现与消息转发
- **MCP Server（MCP 服务器）**：能力提供方，把某个系统（一个 Git 仓库、一套数据库、一个内部服务）包装成标准接口对外暴露

Server 暴露的能力分为几种原语，其中两个是本概念清单的核心。**MCP Tools（MCP 工具）**是模型可控的函数：与函数调用的工具同构——有名称、description 与 JSON Schema 参数——只是发现与调用走 MCP 协议，而不是在应用里硬编码。**MCP Resources（MCP 资源）**是应用可控的只读数据：文件内容、数据库记录、文档等，由客户端（而非模型）决定何时读取并注入上下文，适合承载参考性数据。此外还有用户可控的 Prompts 原语（预置提示模板），了解即可。

把三种原语的控制权与用途归纳如下，均已在上一段展开：

| 原语 | 控制方 | 内容形态 | 典型例子 |
|------|--------|----------|----------|
| Tools | 模型 | 可执行函数（带 Schema） | `git_commit`、查询工单 |
| Resources | 应用/客户端 | 只读数据 | 仓库文件、数据库记录 |
| Prompts | 用户 | 提示模板 | "代码评审"预设指令 |

最后一个工程问题是消息怎么传。**MCP Transport（MCP 传输）**定义 Client 与 Server 之间的消息通道，协议消息本身基于 JSON-RPC 2.0。截至 2026 年，规范定义了两种传输方式：

- **stdio**：Client 把 Server 作为本地子进程启动，通过标准输入输出交换消息。零网络配置、进程级隔离天然成立，是本地工具（Git、文件系统）的标准形态
- **Streamable HTTP**：Server 以 HTTP 服务形式远程运行，支持鉴权与多客户端共享，是团队级、组织级服务的形态（它取代了规范早期的 HTTP+SSE 传输方案）

无论走哪种传输，连接建立后的"能力发现"流程是相同的，而这一步正是 MCP 相对硬编码工具集的真正增量：Client 先通过 `initialize` 握手交换协议版本与能力声明，再用 `tools/list`、`resources/list` 等标准方法拉取能力清单，之后的调用走 `tools/call`——全部是基于 JSON-RPC 2.0 的标准消息。这带来两个直接好处：其一，Server 侧新增一个工具，所有连着它的 Host 在下一次握手后自动可见，不用改任何应用代码；其二，工具集可以按运行环境动态变化（比如仅在仓库目录下才暴露 Git 工具）。对照本章前半手动维护 `TOOLS` 注册表的做法，MCP 把这张表变成了可远程发现、可动态协商的标准接口。

一个 Host 挂多个 Server 的实际形态，看配置最直观。下面是主流 IDE 与 CLI 智能体普遍采用的 MCP 配置样式（结构示意，具体字段以你所用客户端的文档为准）：一个本地 Git Server 走 stdio，一个内部工单系统的远程 Server 走 HTTP。

```json
{
  "mcpServers": {
    "git": {
      "transport": "stdio",
      "command": "uvx",
      "args": ["mcp-server-git", "--repository", "./"]
    },
    "ticket-system": {
      "transport": "http",
      "url": "https://mcp.internal.example.com/tickets",
      "headers": {"Authorization": "Bearer ${TICKET_MCP_TOKEN}"}
    }
  }
}
```

配置完成后，Client 会在启动时向各 Server 握手、拉取工具与资源清单，`git` Server 的提交工具和工单系统的查询工具就出现在模型的可用工具集里。对模型而言，它们与本章前半部分讲的函数调用工具**长得一模一样**——这正是理解 MCP 定位的钥匙：**MCP 不替代函数调用，它标准化的是"工具从哪来、怎么被发现"；函数调用标准化的仍是"模型怎么表达要调用"**。一个 MCP 工具最终仍以函数调用的形态呈现在模型面前。

工程建议：如果你的团队要为一个以上的智能体应用提供内部能力，优先把高频内部系统包成 MCP Server——一次建设，IDE 插件、CLI 智能体、自研应用全部复用。选型时确认 Server 的鉴权与审计能力（谁调的、调了什么、何时调的），把 MCP Server 当作正式的后端服务来治理，而不是一个本地小插件。

下面的交互架构图把 Host、Client、多个 Server 以及两种传输方式画成了一张可探索的地图。

#### Diagram: MCP 架构交互地图

<iframe src="../../sims/mcp-architecture-map/main.html" width="100%" height="542px" scrolling="no"></iframe>

[全屏运行：MCP 架构交互地图](../../sims/mcp-architecture-map/main.html){ .md-button }

[查看本模拟的教学规格](../../sims/mcp-architecture-map/index.md){ .md-button .md-button--primary }

## 本章小结

- **工具使用（Tool Use）**是智能体感知与改变环境的唯一通道；模型只生成调用请求，执行权永远在编排层——这是全部工具安全设计的前提
- **函数调用（Function Calling）**四步往返：声明 Schema、模型返回调用请求、编排层执行、结果回传；第 3 步是插入校验、审批与沙箱的咽喉位置
- **工具模式（Tool Schema）**与 **JSON Schema** 是写给模型看的使用说明书：名称动词化、description 说清"何时不要用"、用 enum 与 required 收敛错误；模型填错参数，先怀疑 Schema 再怀疑模型
- **工具选择（Tool Selection）**质量首先是工具集设计问题：控制数量、拉开描述区分度、按任务域动态加载子集
- **并行工具调用（Parallel Tool Calls）**把多个独立调用压进一轮往返；有依赖的调用必须串行，编排层要兜底校验
- **工具错误处理（Tool Error Handling）**的第一原则：错误是可行动的信息，要写成模型看得懂、改得动的结构化消息；配合重试上限与重复检测熔断
- **幂等性（Idempotency）**：重试与重放是智能体场景的常态，写操作工具必须天然幂等或接受幂等键
- 三大内置工具（**代码执行工具**、**网页搜索工具**、**文件系统工具**）各有风险画像；**工具沙箱化（Tool Sandboxing）**按"最坏情况"画边界，执行模型生成物的工具永远沙箱化
- **API 集成（API Integration）**按任务形状而非端点形状设计工具：窄接口、凭证不出编排层、读写分离、限流内置、返回裁剪
- **Model Context Protocol（MCP）**用 Host、**MCP Client**、**MCP Server** 三角色架构与 **MCP Tools**、**MCP Resources** 等原语消灭 M×N 适配；**MCP Transport** 分 stdio（本地）与 Streamable HTTP（远程）；MCP 标准化工具的发现，函数调用标准化模型的调用表达，二者互补

## 下章预告

本章的搜索工具解决了"模型不知道最新事实"的问题，但它返回的是整个互联网的摘要碎片。企业里更常见的问题是另一种：答案就在你自己的文档库、知识库、代码库里，模型却看不到。下一章讲检索增强生成（RAG）——把你的私有知识做成一种特殊的"工具"，让模型先检索、再基于检索到的真实材料作答。

---

**延伸阅读：** [See Annotated References](./references.md)
