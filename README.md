# AIOps-Smart-Diagnostic-Agent

## 项目概述
本项目是一个基于大模型（LLM）驱动的自动化运维诊断 Agent，旨在解决 Zabbix/Prometheus 监控环境下排障效率低的问题。

## 核心技术栈
- **LLM 编排**: LangChain / LangGraph (模拟实现)
- **监控集成**: Zabbix API / Prometheus API
- **推理模式**: ReAct (Reasoning and Acting) + RAG (Retrieval Augmented Generation)

## 目录结构
- `main.py`: Agent 运行入口及 ReAct 推理主逻辑。
- `agents/`: 定义不同角色的 Agent。
- `tools/`: 包含数据库连接检查、远程日志拉取等工具。
- `knowledge/`: 模拟故障处理手册的向量索引。
- `config.yaml`: 配置文件。
