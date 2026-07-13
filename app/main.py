from fastapi import FastAPI,HTTPException
from app.schemas import ChatRequest, ChatResponse, ClearMemoryRequest, ClearMemoryResponse, ResumePolishRequest, ResumePolishResponse
from app.config import settings
from app.llm_client import llm_client
import json
from app.prompts import build_chat_messages, build_resume_polish_messages
from app.memory import chat_memory

app = FastAPI(title=settings.app_name, description="第一周大模型应用开发练习项目：FastAPI + LLM API + Prompt + 多轮对话",version="0.1.0",)

@app.get("/")
def root():
    return {"message": "LLM Chat API is running",
            "docs": "/docs",
    }

@app.get("/health")
def health():
    return {"status": "ok",
            "env": settings.app_env,
            "provider": settings.llm_provider,
    }

@app.post("/chat",response_model=ChatResponse)
def chat(request: ChatRequest):
    """处理用户的聊天请求。"""
    # 这里可以调用 LLM 提供商的 API 来获取回答
    # messages = [
    #     {
    #         "role": "system",
    #         "content": "你是一个耐心的大模型应用开发老师，回答要清晰、具体、适合初学者。",
    #     },
    #     {
    #         "role": "user",
    #         "content": request.query,
    #     },
    # ]
    history = []
    if request.use_history:
        history = chat_memory.get_messages(request.session_id)
        history = chat_memory.trim_messages(history, max_rounds=5)

    messages = build_chat_messages(request.query, history)
    try:
        answer = llm_client.chat(messages=messages)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    # 保存本轮对话
    chat_memory.add_message(request.session_id, "user", request.query)
    chat_memory.add_message(request.session_id, "assistant", answer)

    return ChatResponse(answer=answer, session_id=request.session_id, provider=settings.llm_provider, model=settings.deepseek_model)

@app.post("/memory/clear", response_model=ClearMemoryResponse)
def clear_memory(request: ClearMemoryRequest):
    chat_memory.clear(request.session_id)
    return ClearMemoryResponse(
        session_id=request.session_id,
        message="会话历史已清空",
    )

@app.post("/resume/polish",response_model=ResumePolishResponse)
def polish_resume(request: ResumePolishRequest):
    """处理用户的简历润色请求。"""
    # 这里可以调用 LLM 提供商的 API 来获取润色后的简历
    # problems = ["问题1", "问题2"]
    # suggestions = ["建议1", "建议2"]
    # polished_resume = f"这是一个模拟润色后的简历，目标职位是：{request.target_position}"
    messages = build_resume_polish_messages(request.resume_text, request.target_position)

    try:
        response_text = llm_client.chat(messages=messages, temperature=0.2)
        # 假设 LLM 返回的内容是 JSON 格式的字符串，我们需要解析它
        response_data = json.loads(response_text)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="LLM 返回的内容不是有效的 JSON 格式")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    return ResumePolishResponse(**response_data)