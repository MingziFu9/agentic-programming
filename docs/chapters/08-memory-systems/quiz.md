---
title: 测验：记忆系统 Memory Systems
description: 本章配套测验：10 道选择题，覆盖短期记忆与会话状态、三种长期记忆形态、记忆存储与生命周期四策略、用户画像与记忆隐私，标注布鲁姆层级并附答案解析
---

# Quiz: 记忆系统 Memory Systems

通过以下问题检验你对本章内容的掌握程度。每题只有一个正确答案，展开答案可以看到解析、考察概念与对应的布鲁姆层级。

---

#### 1. 下列哪条信息最适合作为一条语义记忆（Semantic Memory）条目？

<div class="upper-alpha" markdown>
1. "3 月 12 日处理慢查询告警，先用方案 A 加索引无效，换方案 B 改写查询后解决"
2. "销售额的统计口径是支付金额，不是下单金额"
3. "改完代码必须先跑测试再提交"
4. "本轮对话已从用户处收集到订单号"
</div>

??? question "Show Answer"
    正确答案是 **B**。语义记忆存"是什么"的事实性知识——定义、口径、偏好、规则，典型条目是"主体 + 属性 + 值"的简短陈述句。选项 A 带时间、情境与结局，是情景记忆；选项 C 是做事的方法与惯例，属程序记忆；选项 D 只在当前会话内有效，是短期记忆中的会话状态。

    **Concept Tested:** Semantic Memory

    **Bloom's Level:** Remember

    **See:** [记忆系统 Memory Systems](index.md)

---

#### 2. 记忆检索（Memory Retrieval）做排序时，通常组合使用哪三个信号？

<div class="upper-alpha" markdown>
1. 条目长度、词频、写入顺序
2. 用户数量、调用成本、响应延迟
3. 模型版本、提示词长度、采样温度
4. 相关性（relevance）、时效（recency）、重要性（importance）
</div>

??? question "Show Answer"
    正确答案是 **D**。记忆检索的排序通常把相关性、时效、重要性三个信号加权求和：相关性衡量条目与当前任务的语义接近程度，时效让近期记忆优先，重要性来自写入时的打分。权重按业务调节——事实问答类任务相关性权重大，连续协作类任务上调时效与重要性。

    **Concept Tested:** Memory Retrieval

    **Bloom's Level:** Remember

    **See:** [记忆系统 Memory Systems](index.md)

---

#### 3. 情景记忆（Episodic Memory）与第 6 章的 RAG 使用同一套向量检索技术，二者的本质区别是什么？

<div class="upper-alpha" markdown>
1. 语料不同：RAG 检索公共或团队的知识，情景记忆检索这个智能体自己的经历
2. RAG 必须使用向量数据库，情景记忆只能用关系数据库
3. 情景记忆的检索不需要相似度计算
4. RAG 的结果会写入长期记忆，情景记忆不会
</div>

??? question "Show Answer"
    正确答案是 **A**。情景记忆与 RAG 是同一套技术、不同的语料：RAG 检索的是公共或团队的知识库，情景记忆检索的是这个智能体自己经历过的事件及其结果（带着时间、情境与结局）。工程上两者常共用一个向量库，用不同的 collection 或命名空间隔开。选项 B、C 对检索技术的描述都不成立，选项 D 把写入方向说反了。

    **Concept Tested:** Episodic Memory

    **Bloom's Level:** Understand

    **See:** [记忆系统 Memory Systems](index.md)

---

#### 4. 为什么编排层判断"能否执行写操作"时，应该读会话状态（Session State）而不是对话历史？

<div class="upper-alpha" markdown>
1. 会话状态占用 Token 更少，可以节省成本
2. 对话历史会被定期删除，读不到早期内容
3. 会话状态把判断落在代码里，而提示词层面的约定可能被注入说服
4. 会话状态由模型自动维护，不需要人工设计
</div>

??? question "Show Answer"
    正确答案是 **C**。会话状态是短期记忆中结构化、可被程序直接读写的部分，"能否执行写操作"的判断写在 `dataclass` 的布尔方法里。提示词可以被注入说服，而代码里的判断不会——这是会话状态比对话历史更可靠的根本原因。对话历史记录"说过什么"，给模型提供语感；会话状态记录"任务进行到哪了"，给程序提供事实。

    **Concept Tested:** Session State

    **Bloom's Level:** Understand

    **See:** [记忆系统 Memory Systems](index.md)

---

#### 5. 三种长期记忆形态中，为什么程序记忆（Procedural Memory）的写入门槛应该最高？

<div class="upper-alpha" markdown>
1. 它的存储成本最高，不能频繁写入
2. 更新程序记忆等于修改智能体的行为习惯，影响面最大
3. 它无法被检索，写错了很难发现
4. 它只能存储在系统提示词里，空间极其有限
</div>

??? question "Show Answer"
    正确答案是 **B**。程序记忆存的是技能与流程，载体主要是系统提示词、SOP 文档与技能文件。语义与情景记忆是被检索的，程序记忆是被加载的——更新它等于修改智能体的行为习惯，影响每一次后续执行。因此很多团队把 `AGENTS.md` 这类项目记忆的修改纳入代码评审，写入门槛理应最高。

    **Concept Tested:** Procedural Memory

    **Bloom's Level:** Understand

    **See:** [记忆系统 Memory Systems](index.md)

---

#### 6. 用户上个月把销售额口径从"下单金额"改成了"支付金额"，新旧两条记忆都在库里，检索时可能召回旧口径。本章推荐的做法是什么？

<div class="upper-alpha" markdown>
1. 发现冲突时直接物理删除旧条目，只保留新条目
2. 把新条目的重要性调到最高，让旧条目自然沉底
3. 禁止写入与已有记忆相似的任何新条目
4. 巩固环节做逻辑更新：旧条目标记"已被取代"并保留时间戳与来源，新条目生效
</div>

??? question "Show Answer"
    正确答案是 **D**。过期记忆误注入的解法不是删旧记忆，而是记忆巩固环节的"逻辑更新而非物理覆盖"：旧条目标记"已被取代"，保留时间戳与来源，新条目生效。这样任何时候都能回答"这条口径是什么时候、因为什么改的"，审计与排错都靠它。选项 A 丢掉了历史，选项 B 不解决冲突关系，选项 C 会误伤正常的细化更新。

    **Concept Tested:** Memory Consolidation

    **Bloom's Level:** Apply

    **See:** [记忆系统 Memory Systems](index.md)

---

#### 7. 某团队为省事把每轮对话原文整段塞进记忆库，结果检索召回的全是大段噪声，真正能用的只有一句话。问题的根因与修法是什么？

<div class="upper-alpha" markdown>
1. 写入粒度错误：应改为原子化条目——一条记忆只说一件事、几十字以内，附带时间戳、来源与重要性
2. 检索 top_k 太小：应调大 top_k，让更多内容进入上下文
3. 向量索引质量差：应更换更贵的向量数据库
4. 写入太频繁：应改为每月批量写入一次
</div>

??? question "Show Answer"
    正确答案是 **A**。"整段存档"是写入粒度的常见错误：写入省事，检索时相似度召回出来的是一大段噪声。正确的粒度是原子化条目——一条记忆只说一件事，几十字以内，附带时间戳、来源与重要性。选项 B 会把第 7 章上下文工程的成果付之一炬；选项 C、D 都没有触及粒度这个根因。

    **Concept Tested:** Memory Write Policy

    **Bloom's Level:** Apply

    **See:** [记忆系统 Memory Systems](index.md)

---

#### 8. 用户要求删除自己的全部记忆（被遗忘权）。以下哪种实现能真正满足这一要求？

<div class="upper-alpha" markdown>
1. 在提示词里叮嘱模型"不要再使用这个用户的任何信息"
2. 删除记忆库全文条目即可，向量索引会在下次重建时自动更新
3. 定位并清除该用户的全文、向量索引与备份副本——这要求记忆条目从设计起就带着用户标识
4. 把该用户的记忆条目标记为"已过期"，等待 TTL 自动清理
</div>

??? question "Show Answer"
    正确答案是 **C**。被遗忘权要求能定位并清除用户的全部记忆——全文、向量索引、备份副本。只删全文留下向量，检索照样能召回残影。这要求记忆条目从设计起就带着用户标识，事后补是补不上的。选项 A 把安全问题交给提示词，选项 B 留了向量残影，选项 D 只是延迟而非删除。

    **Concept Tested:** Memory Privacy

    **Bloom's Level:** Apply

    **See:** [记忆系统 Memory Systems](index.md)

---

#### 9. 一个多用户共用的智能体把 A 的画像用到了 B 身上（"串味"事故）。本章指出这类事故的根因几乎总是什么？

<div class="upper-alpha" markdown>
1. 用户画像的置信度设置过低
2. 隔离只做在应用层或提示词层，没有在存储层按命名空间强制过滤
3. 语义记忆的向量索引召回范围过大
4. 遗忘策略的衰减周期设置得太长
</div>

??? question "Show Answer"
    正确答案是 **B**。记忆隐私的多租户隔离要求记忆按用户/租户严格分命名空间存放，检索时在存储层强制过滤，而不是靠提示词叮嘱模型"别看别人的"。串味事故的根因几乎都是隔离只做在了应用层。画像置信度（选项 A）解决的是推断画像的可靠性问题，与跨用户泄露是两个故障面。

    **Concept Tested:** User Profiling

    **Bloom's Level:** Analyze

    **See:** [记忆系统 Memory Systems](index.md)

---

#### 10. 关于上下文（Context）与记忆（Memory）的关系，下列哪种描述最准确？

<div class="upper-alpha" markdown>
1. 上下文是持久存储，记忆是临时缓存，两者互为备份
2. 记忆容量受上下文窗口硬限制，上下文则没有容量限制
3. 两者是同一个概念的两种说法，可以互换使用
4. 上下文是工作台，受窗口硬限制、调用结束即消散；记忆是仓库，持久存放在窗口之外，按需检索一小部分放上工作台
</div>

??? question "Show Answer"
    正确答案是 **D**。上下文是当前这次模型调用能看到的一切，容量受上下文窗口硬限制，调用结束即消散；记忆存放在窗口之外的持久设施里，需要时取出一小部分注入上下文。这个"仓库与工作台"的关系决定了记忆系统的组成：持久化的 Memory Store、决定信息流入流出的生命周期策略，以及把记忆注入上下文的组装环节。

    **Concept Tested:** Agent Memory

    **Bloom's Level:** Understand

    **See:** [记忆系统 Memory Systems](index.md)
