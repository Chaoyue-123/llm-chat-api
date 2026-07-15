from fastapi import FastAPI,HTTPException
from app.schemas import BuildDBResponse, ChatRequest, ChatResponse, ClearMemoryRequest, ClearMemoryResponse, RagQueryRequest, RagQueryResponse, ResumePolishRequest, ResumePolishResponse, CodeReviewRequest, CodeReviewResponse,ClassifyQuestionResponse,ClassifyQuestionRequest,ToolChatRequest, ToolChatResponse, UploadResponse,BuildDBRequest
from app.config import settings
from app.llm_client import llm_client
import json
from app.prompts import build_chat_messages, build_resume_polish_messages, build_code_review_messages,build_classify_question_messages
from app.memory import chat_memory
from app.utils import parse_json_output
from fastapi import UploadFile, File
from pathlib import Path
from app.rag.loader import load_pdf
from app.rag.splitter import split_documents
from app.rag.embedding import get_embedding
from app.rag.vector_store import build_vector_store
from app.rag.retriever import get_retriever
from app.rag.rag_chain import rag_answer
from app.rag.vector_store import load_vector_store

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
        response_data = parse_json_output(response_text)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="LLM 返回的内容不是有效的 JSON 格式")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    return ResumePolishResponse(**response_data)

@app.post("/code-review",response_model=CodeReviewResponse)
def code_review(request: CodeReviewRequest):
    """处理用户的代码审查请求。"""
    messages = build_code_review_messages(request.code_text)

    try:
        response_text = llm_client.chat(messages=messages, temperature=0.2)
        # 假设 LLM 返回的内容是 JSON 格式的字符串，我们需要解析它
        response_data = parse_json_output(response_text)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="LLM 返回的内容不是有效的 JSON 格式")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    return CodeReviewResponse(**response_data)

@app.post("/classify-question",response_model=ClassifyQuestionResponse)
def classify_question(requestion: ClassifyQuestionRequest):
    """对用户的问题进行分类。"""
    messages = build_classify_question_messages(requestion.question)
    
    try:
        response_text = llm_client.chat(messages=messages, temperature=0.2)
        response_data = parse_json_output(response_text)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="LLM 返回的内容不是有效的 JSON 格式")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    return CodeReviewResponse(**response_data)

@app.post("/tool-chat", response_model=ToolChatResponse)
def tool_chat(req: ToolChatRequest):
    messages = [
        {
            "role": "system",
            "content": "你是一个可以调用工具的助手。如果遇到数学计算，请调用 calculator 工具。",
        },
        {
            "role": "user",
            "content": req.query,
        },
    ]

    answer = llm_client.chat_with_tools(messages)

    return ToolChatResponse(
        answer=answer,
        provider=settings.llm_provider,
        model=llm_client.model,
    )

@app.post("/rag/upload", response_model=UploadResponse)
async def upload_pdf(file:UploadFile=File(...)):
    upload_dir = Path("data/uploads")
    upload_dir.mkdir(
        parents=True,
        exist_ok=True
    )
    file_path = upload_dir / file.filename
     # 保存文件
    with open(file_path,"wb") as f:
        content = await file.read()
        f.write(content)


    return UploadResponse(
        filename=file.filename,
        path=str(file_path),
        status="success"
    )

@app.post("/rag/build-db",response_model=BuildDBResponse)
def build_rag(request:BuildDBRequest):
    # 1 PDF读取
    documents = load_pdf(
        request.file_path
    )
    # 2 切分
    chunks = split_documents(
        documents
    )
    # 3 embedding
    embedding = get_embedding()
    # 4 FAISS
    build_vector_store(
        chunks,
        embedding
    )

    return BuildDBResponse(
        chunks=len(chunks),
        vector_store="faiss",
        status="success"
    )

@app.post("/rag/query",response_model=RagQueryResponse)
def rag_query(request:RagQueryRequest):
    """处理用户的 RAG 查询请求。"""
    db = load_vector_store()
    
    retriever = get_retriever(db)
    result = rag_answer(
        question=request.question,
        retriever=retriever,
        llm=llm_client
    )
    return result