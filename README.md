# LLM Chat API

一个用于学习大模型应用开发的最小后端项目，基于 FastAPI + DeepSeek/OpenAI API，实现：

- 大模型聊天接口
- Prompt 模板管理
- 多轮对话历史
- 简历优化 JSON 输出
- Swagger API 文档

## 1. 技术栈

- Python
- FastAPI
- Pydantic
- OpenAI SDK
- DeepSeek API / OpenAI API
- JSON file memory

## 2. 项目结构

```text
llm-chat-api/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── schemas.py
│   ├── llm_client.py
│   ├── prompts.py
│   ├── memory.py
│   └── utils.py
├── data/
├── requirements.txt
└── README.md