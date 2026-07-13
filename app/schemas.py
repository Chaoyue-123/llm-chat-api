from typing import Optional,List

from pydantic import BaseModel, Field
from typing_extensions import Literal


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str

class ChatRequest(BaseModel):
    """用户请求 /chat 接口时传入的数据。"""
    query: str = Field(..., description="用户问题.")
    session_id: str = Field(default = "default", description="会话ID.用于多轮对话")
    use_history: bool = Field(default = True, description="是否使用历史对话上下文.默认使用")

class ChatResponse(BaseModel):
    """/chat 接口返回的数据。"""
    answer: str
    session_id: str
    provider: str
    model: str

class ClearMemoryRequest(BaseModel):
    session_id: str = Field(default="default", description="要清空的会话 ID")

class ClearMemoryResponse(BaseModel):
    session_id: str
    message: str
    
class ResumePolishRequest(BaseModel):
    """用户请求 /resume-polish 接口时传入的数据。"""
    resume_text: str = Field(..., description="简历文本内容.")
    target_position: Optional[str] = Field(default="大模型应用开发工程师", description="目标职位.")

class ResumePolishResponse(BaseModel):
    """ /resume-polish 接口返回的数据。"""
    problems: List[str]
    suggestions: List[str]
    polished_resume: str