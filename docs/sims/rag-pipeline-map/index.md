---
title: RAG 双管道全景图
description: RAG 双管道全景图
status: built
library: vis-network
bloom_level: TBD
---

# RAG 双管道全景图



<iframe src="main.html" width="100%" height="542"></iframe>

[Run MicroSim in Fullscreen](main.html){ .md-button .md-button--primary }

## Specification

The full specification below is extracted from
[Chapter 6: 检索增强生成 Retrieval-Augmented Generation](../../chapters/06-rag/index.md).

```text
Type: workflow-diagram
**sim-id:** rag-pipeline-map<br/>
**Library:** vis-network<br/>
**Status:** Specified

**学习目标：** 记忆（Remembering）RAG 系统两条管道的各环节名称与顺序，理解（Understanding）每个环节的输入输出，分析（Analyzing）给定故障现象应定位到哪个环节。

**画面与布局：** 画布宽 960px、高 540px，响应式适应窗口缩放。上排为离线索引管道：文档源 → 清洗 → 分块 → 嵌入 → 向量数据库，横向排列；下排为在线查询管道：用户问题 → 查询改写 → 混合检索 → 重排序 → 接地生成 → 带引用的答案。两条管道在"向量数据库"节点交汇，用竖向虚线边标注"离线写入 / 在线读取"。节点颜色复用学习图谱 13 色，离线侧与在线侧各用一组色相区分。

**交互控制：** 点击任一节点，右侧信息栏显示该环节的一句话职责、关键旋钮（如分块环节的 chunk_size）、对应本章小节名与常见故障；悬停任一条边，浮层显示流经该边的数据形态（如"编号后的文本块列表"）。顶部"故障定位演练"按钮随机给出一种症状（如"检索结果里没有正确块"），用户点击认为出问题的环节，系统给出判定与解析。

**行为：** 点击节点时该节点放大并高亮其上下游边；演练模式下答对的节点变为绿色、答错标红并闪烁正确节点，帮助用户建立"症状—环节"的定位反射。

**实现要点：** vis-network 关闭物理布局、使用固定坐标保证两排对齐；节点说明与演练题库内置为 JSON；信息栏为 HTML div，随窗口缩放自适应宽度。
```

## Related Resources

- [Chapter 6: 检索增强生成 Retrieval-Augmented Generation](../../chapters/06-rag/index.md)
