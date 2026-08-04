# 智能体编程 Agentic Programming

面向职场人士的中英双语交互式智能教材：系统掌握 AI 智能体编程——从提示词工程到多智能体系统实战。

本书以 MkDocs Material 构建，包含 13 章正文（约 11.5 万字）、200 概念学习图谱、130 道测验、200 条术语、47 题 FAQ 与 130 条精选参考文献。

## 本地预览

```bash
# 安装依赖（首次）
python -m venv .venv
# Windows 中文路径下 venv 缺 pip 时的修复见下文「环境备注」
.venv/Scripts/python -m pip install mkdocs mkdocs-material pymdown-extensions

# 启动预览服务器
PYTHONUTF8=1 .venv/Scripts/python -m mkdocs serve
# 打开 http://127.0.0.1:8000/
```

## 构建与部署

```bash
PYTHONUTF8=1 .venv/Scripts/python -m mkdocs build --strict   # 严格构建
PYTHONUTF8=1 .venv/Scripts/python -m mkdocs gh-deploy      # 部署到 GitHub Pages
```

部署前请先把 `mkdocs.yml` 中的 `your-github-username` 与 `agentic-programming` 仓库名替换为真实值。

## 目录结构

```
├── mkdocs.yml                  # 站点配置与导航
├── CONTENT-GENERATION-GUIDE.md # 全书写作规范（章节内容生成的统一标准）
├── docs/
│   ├── index.md                # 落地页
│   ├── course-description.md   # 课程描述（学习图谱的种子文档）
│   ├── chapters/               # 13 章，每章 index.md + quiz.md + references.md
│   ├── learning-graph/         # 200 概念学习图谱、质量报告、生成脚本
│   ├── glossary.md             # 200 条术语（ISO 11179）
│   ├── faq.md                  # 47 题 FAQ
│   └── sims/                   # MicroSim 交互模拟（34 个规格待实现）
├── logs/                       # 各生成技能的会话日志
└── .kimi-code/skills/          # 生成本书所用的 14 个技能定义
```

## 生成方式

本书内容遵循 [dmccreary/claude-skills](https://github.com/dmccreary/claude-skills)
的技能工作流生成：course-description-analyzer → learning-graph-generator →
book-chapter-generator → chapter-content-generator → glossary/faq/quiz/reference-generator。
各阶段质量报告见 `docs/learning-graph/`。

## 环境备注

- Windows + 中文路径下，Anaconda Python 3.9 创建的 venv 可能缺 pip：
  用 `curl -sSL https://bootstrap.pypa.io/pip/3.9/get-pip.py -o get-pip.py`
  下载后执行 `PYTHONUTF8=1 .venv/Scripts/python get-pip.py` 修复
- 国内网络建议用镜像安装依赖：`-i https://pypi.tuna.tsinghua.edu.cn/simple`
- 所有 Python 命令建议加 `PYTHONUTF8=1` 前缀（路径含中文）

## 许可证

[CC BY-NC-SA 4.0](docs/license.md) — 可自由用于非商业用途，转载请注明出处。
