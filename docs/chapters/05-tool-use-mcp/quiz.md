---
title: 测验：工具使用与 MCP Tool Use & MCP
description: 检验你对函数调用全链路、工具 Schema、工具选择与并行调用、错误处理与幂等性、内置工具与沙箱化、API 集成与 MCP 体系等本章核心概念的掌握程度
---

# 测验：工具使用与 MCP Tool Use & MCP

完成本章学习后，用这 10 道题检验你对工具使用与 MCP 的掌握程度。每题只有一个正确答案，点击"查看答案"可以看到解析、考查概念与布鲁姆层级。

---

#### 1. 一次完整的函数调用（Function Calling）往返，按顺序包含哪四步？

<div class="upper-alpha" markdown>
1. 训练模型 → 生成答案 → 人工审核 → 发布上线
2. 用户提问 → 模型直接执行函数 → 返回结果 → 记录日志
3. 声明工具 Schema → 模型返回调用请求 → 编排层校验并执行 → 结果回传给模型
4. 模型猜测参数 → 直接写入数据库 → 通知用户 → 回滚错误操作
</div>

??? question "查看答案"
    The correct answer is **C**。四步往返是：声明（请求中附上工具 Schema 列表）、请求（模型返回结构化的工具调用对象而非最终答案）、执行（你的代码校验并执行函数）、回传（结果作为工具角色消息追加进对话，再次调用模型）。第 3 步是整个链路的咽喉——校验、审批、沙箱都插在这里。

    **Concept Tested:** Function Calling

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 2. Model Context Protocol（MCP）架构中的三个角色是？

<div class="upper-alpha" markdown>
1. Host（宿主）、MCP Client（客户端）、MCP Server（服务器）
2. 模型、提示词、数据集
3. 生产者、消费者、消息队列
4. 规划器、执行器、评估器
</div>

??? question "查看答案"
    The correct answer is **A**。MCP 的三角色：Host 是智能体应用本体（IDE、CLI 智能体、聊天应用），发起连接并最终使用能力；MCP Client 是 Host 内部的协议组件，与每个 Server 维持一对一连接，负责握手、能力发现与消息转发；MCP Server 是能力提供方，把某个系统包装成标准接口对外暴露。

    **Concept Tested:** Model Context Protocol / MCP Client / MCP Server

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 3. 幂等性（Idempotency）的含义是？

<div class="upper-alpha" markdown>
1. 操作的执行速度不随调用次数增加而下降
2. 操作一经执行就无法撤销，必须人工回滚
3. 操作的参数列表在调用前后保持不变
4. 同一操作执行一次与执行多次的效果相同
</div>

??? question "查看答案"
    The correct answer is **D**。幂等性指同一操作执行一次与执行多次效果相同。查询天然幂等，写入则不然——"创建订单"执行两次就是两笔订单。智能体场景里重试与重放是常态，所以写操作工具必须人为保证幂等，标准做法是幂等键（Idempotency Key）：相同键的重复请求返回首次执行的结果，而不是重复执行。

    **Concept Tested:** Idempotency

    **Bloom's Level:** 记忆 Remember

    **See:** [本章正文](./index.md)

---

#### 4. 为什么说"模型只动口，代码才动手"是全部工具安全设计的前提？

<div class="upper-alpha" markdown>
1. 模型的输出速度比代码执行慢，所以必须分工
2. 模型只生成调用请求，执行权在编排层，因此可以在执行环节插入校验、审批与沙箱
3. 模型不理解代码语法，无法阅读工具的源码
4. 代码比模型便宜，让代码执行可以节省成本
</div>

??? question "查看答案"
    The correct answer is **B**。模型本身从不执行任何工具，它只做一件事：生成结构化的调用请求文本。真正连接数据库、扣款、发邮件的是编排层代码。正因为执行权从头到尾在你手里，你才能在执行环节插入参数校验、风险分级、人工审批与沙箱——第 1 章的审批关卡就插在函数调用四步往返的第 3 步。

    **Concept Tested:** Tool Use

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 5. 模型调用工具时填错了参数，本章建议的排查顺序是？

<div class="upper-alpha" markdown>
1. 先升级模型档位，再检查工具代码
2. 先重启服务清空缓存，再观察是否复现
3. 先怀疑 Schema 的描述质量，再怀疑模型——大多数"模型不会用工具"本质是"你没把工具说明白"
4. 先增加少样本示例，再考虑修改 Schema
</div>

??? question "查看答案"
    The correct answer is **C**。Schema 是模型选择和使用工具的唯一依据——模型没见过你的代码，它对工具的全部认知都来自这段描述。本章的调试案例中，模型把 days 填成"三个月"，根因是 description 对参数格式只字未提；改好描述与错误消息后，这类填参错误基本消失。模型填错参数时，先怀疑 Schema，再怀疑模型。

    **Concept Tested:** Tool Schema / JSON Schema

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 6. MCP 与函数调用（Function Calling）的关系是？

<div class="upper-alpha" markdown>
1. 二者互补：MCP 标准化工具从哪来、怎么被发现，函数调用标准化模型怎么表达要调用
2. MCP 是函数调用的替代品，采用 MCP 后不再使用函数调用
3. 函数调用是 MCP 的内部实现细节，对开发者不可见
4. 二者是竞争协议，同一个智能体只能选择其一
</div>

??? question "查看答案"
    The correct answer is **A**。MCP 消灭的是 M 个应用 × N 个能力方的重复适配：Server 按标准实现一次，任何支持 MCP 的 Host 即插即用，能力发现走 initialize 握手与 tools/list 等标准消息。但一个 MCP 工具最终仍以函数调用的形态呈现在模型面前——MCP 标准化的是工具的发现，函数调用标准化的是模型的调用表达，两者不是替代关系。

    **Concept Tested:** Model Context Protocol / Function Calling

    **Bloom's Level:** 理解 Understand

    **See:** [本章正文](./index.md)

---

#### 7. 客服智能体需要"把张三的待处理订单、最近工单与账户余额都查一下"。三个查询互不依赖。正确的调用设计是？

<div class="upper-alpha" markdown>
1. 串成三轮往返，每轮查一个系统，确保结果按顺序返回
2. 合并成一个万能工具，用一个 query 参数区分查什么
3. 先查账户余额，再根据余额决定是否查订单与工单
4. 模型在同一轮返回三个调用请求，编排层并行执行并做独立错误隔离后一次性回传
</div>

??? question "查看答案"
    The correct answer is **D**。无依赖的多个调用应使用并行工具调用：模型一轮发出全部请求，编排层并行执行、把 N 轮往返压缩成 1 轮，延迟与 Token 开销同步下降。配套纪律是给每个调用独立的错误隔离——一个工具失败不应拖垮同批其他调用。只有存在依赖（B 的参数依赖 A 的结果）时才必须串行。

    **Concept Tested:** Parallel Tool Calls

    **Bloom's Level:** 应用 Apply

    **See:** [本章正文](./index.md)

---

#### 8. 你要把公司的订单系统接入智能体，该系统有约 50 个 REST 端点。按本章的 API 集成（API Integration）原则，正确的做法是？

<div class="upper-alpha" markdown>
1. 把 50 个端点透传成 50 个工具，让模型自由组合调用
2. 按任务形状封装工具，如把"查订单物流"做成一个工具，内部编排多个端点调用
3. 只暴露数据库的 SQL 接口，让模型直接写查询语句
4. 等 MCP 普及后再接入，现阶段不做任何集成
</div>

??? question "查看答案"
    The correct answer is **B**。API 集成的第一原则是：不要按 API 端点的形状设计工具，要按任务的形状设计工具。直接透传 50 个端点会把工具选择问题炸给模型；正确做法是把"查订单物流"封装成一个语义完整的工具，复杂流程在工具内部编排。配套原则还有窄接口、凭证不出编排层、读写分离、限流内置与返回裁剪。

    **Concept Tested:** API Integration

    **Bloom's Level:** 应用 Apply

    **See:** [本章正文](./index.md)

---

#### 9. 团队准备给智能体配一个代码执行工具（Code Execution Tool），用于"上传 CSV、让模型写 pandas 代码算指标"。上线前必备的防护措施是？

<div class="upper-alpha" markdown>
1. 无需额外防护，主流模型生成的代码都是安全的
2. 在系统提示词中写明"禁止生成恶意代码"即可
3. 沙箱化执行：隔离环境、网络出口白名单、资源限额，边界按最坏情况划定
4. 只允许模型生成 10 行以内的代码，从源头限制破坏力
</div>

??? question "查看答案"
    The correct answer is **C**。被执行的代码是模型即兴生成的——可能写错、可能有副作用，在提示注入场景下甚至可能是恶意的。本章的经验法则是：凡执行模型生成内容的工具，永远沙箱化；手段按成本从低到高为进程内权限收敛、容器隔离、独立执行服务，配套网络白名单与资源限额。沙箱边界按"最坏情况下这段生成物会做什么"来画，提示词禁令不构成防线。

    **Concept Tested:** Tool Sandboxing / Code Execution Tool

    **Bloom's Level:** 应用 Apply

    **See:** [本章正文](./index.md)

---

#### 10. 一个智能体在调用工具失败后陷入了"换个错误参数再试、再失败、再换"的循环。从工具错误处理（Tool Error Handling）的角度分析，最可能的系统性缺失是？

<div class="upper-alpha" markdown>
1. 工具返回的是裸堆栈或静默空结果，且编排层没有重试上限与重复检测
2. 模型的温度设置过低，导致它不敢放弃当前策略
3. 工具的 description 写得太详细，模型陷入了过度分析
4. 上下文窗口太小，模型看不到最早的任务目标
</div>

??? question "查看答案"
    The correct answer is **A**。错误首先是一种信息：可行动的错误消息要告诉模型哪里错、正确格式是什么，模型才能自我修正；裸堆栈让模型瞎猜，静默失败让模型误判"没有数据"。同时编排层要守后门：同一工具连续失败 2–3 次即熔断、同一工具加同一参数重复出现即拦截。缺失这两层，"顽强恢复"与"死循环"在外观上就无法区分。

    **Concept Tested:** Tool Error Handling

    **Bloom's Level:** 分析 Analyze

    **See:** [本章正文](./index.md)
