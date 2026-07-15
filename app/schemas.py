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

class CodeReviewRequest(BaseModel):
    """用户请求 /code-review 接口时传入的数据。"""
    code_text: str = Field(..., description="Python 代码文本内容.")

class CodeReviewResponse(BaseModel):
    """ /code-review 接口返回的数据。"""
    code_functionality: str
    potential_issues: List[str]
    improvement_suggestions: List[str]

class ClassifyQuestionRequest(BaseModel):
    """用户请求 /classify-question 接口时传入的数据。"""
    question: str = Field(..., description="需要分类的问题")

class ClassifyQuestionResponse(BaseModel):
    """/classify-question 接口返回的数据。"""
    category: str
    difficulty: str
    reason: str

class ToolChatRequest(BaseModel):
    query: str = Field(..., description="用户问题")

class ToolChatResponse(BaseModel):
    answer: str
    provider: str
    model: str

class UploadResponse(BaseModel):
    filename: str
    path: str
    status: str

class BuildDBRequest(BaseModel):
    file_path:str

class BuildDBResponse(BaseModel):
    chunks:int
    vector_store:str
    status:str

class RagQueryRequest(BaseModel):
    question:str
    top_k:int=3

class RagQueryResponse(BaseModel):
    answer:str
    sources:list