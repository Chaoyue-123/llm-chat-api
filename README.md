# LLM Chat API

基于 FastAPI + DeepSeek/OpenAI API 的大模型应用后端项目。

## 功能

- 普通聊天接口 `/chat`
- 多轮对话历史
- Prompt 模板管理
- 简历优化接口 `/resume-polish`
- 学习计划接口 `/study-plan`
- 问题分类接口 `/classify-question`
- 工具调用 Demo `/tool-chat`
- JSON 输出解析和错误处理

## 技术栈

- Python
- FastAPI
- Pydantic
- OpenAI Python SDK
- DeepSeek API / OpenAI API
- JSON 文件存储历史记录

## 安装

```bash
conda activate langchain
pip install -r requirements.txt
```

## 项目结构

```text
llm-chat-api/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── schemas.py
│   ├── llm_client.py
│   ├── prompts.py
│   ├── memory.py
│   ├── utils.py
│   └── tools.py
├── data/
├── requirements.txt
└── README.md
```