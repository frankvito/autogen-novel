# autogen-novel-agent

一个按场景生成、按结构化设定驱动的多 Agent 小说协作项目。

本项目参考上层目录中的 `ai-book-writer`，但实现目标不同：

- 不再一次性粗粒度生成整章
- 采用 `Lorebook + 三明治上下文 + 场景级审核闭环`
- 采用显式状态机和 JSON 持久化
- 将 AutoGen 作为可选适配层，而不是唯一运行前提

## 目录

```text
autogen-novel-agent/
  examples/
    demo_book.json
  novel_agent/
    agents/
    context/
    llm/
    orchestrator/
    schemas/
    storage/
    workflows/
  outputs/
  main.py
  requirements.txt
```

## 快速开始

```bash
cd autogen-novel-agent
py main.py
```

运行后会在 `outputs/demo_book/` 下生成：

- `chapter_outlines.json`
- `scene_beats.json`
- `lorebook.json`
- `summaries.json`
- `reviews/`
- `scenes/`
- `state_log.json`

## 当前实现范围

已完成：

- 结构化 Schema
- Lorebook 存储
- Director 状态机
- Plotter -> Drafter -> Editor 场景闭环
- 审核失败重写与 3 次熔断
- 三明治上下文构建
- 示例书籍任务

当前未完成：

- 真正的 AutoGen GroupChat 编排
- LLM 联网调用
- RAG 检索
- Web UI

## AutoGen 说明

当前环境未安装 `autogen`，因此本项目先实现了与 AutoGen 协作模型一致的工程骨架，并预留了可扩展的 LLM/Agent 适配层。  
后续安装 `autogen` 后，可以在 `novel_agent/llm/` 和 `novel_agent/agents/` 基础上继续接入真实会话代理。
