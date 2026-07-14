from typing import List, Dict

from openai import OpenAI
import json
from app.config import settings
from app.tools import get_tool_definitions, run_tool

class LLMClient:
    """大模型客户端封装。

    设计原则：
    1. main.py 不直接调用 OpenAI/DeepSeek SDK；
    2. 所有模型调用统一走这个类；
    3. 后续要换模型，只改这里，不影响接口层代码。
    """

    def __init__(self):
        self.provider = settings.llm_provider.lower()

        if self.provider == "deepseek":
            if not settings.deepseek_api_key:
                raise ValueError("DEEPSEEK_API_KEY is missing in .env")

            self.client = OpenAI(
                api_key=settings.deepseek_api_key,
                base_url=settings.deepseek_base_url,
            )
            self.model = settings.deepseek_model

        elif self.provider == "openai":
            if not settings.openai_api_key:
                raise ValueError("OPENAI_API_KEY is missing in .env")

            self.client = OpenAI(api_key=settings.openai_api_key)
            self.model = settings.openai_model

        else:
            raise ValueError(f"Unsupported LLM provider: {settings.llm_provider}")

    def chat(self, messages: List[Dict[str, str]], temperature: float = 0.7) -> str:
        """普通聊天调用。

        messages 格式：
        [
            {"role": "system", "content": "你是一个助手"},
            {"role": "user", "content": "什么是 RAG？"}
        ]
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
            )
            return response.choices[0].message.content or ""
        except Exception as e:
            # 真实项目里应该记录日志，这里先返回清晰错误
            raise RuntimeError(f"LLM API call failed: {e}") from e

    
    def chat_with_tools(self, messages: List[Dict[str, str]], temperature: float = 0.2) -> str:
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=get_tool_definitions(),
                tool_choice="auto",
                temperature=temperature,
            )

            message = response.choices[0].message

            if not message.tool_calls:
                return (message.content or "").strip()

            tool_call = message.tool_calls[0]
            tool_name = tool_call.function.name
            # calculator
            arguments = json.loads(tool_call.function.arguments)
            '''
            {
            "expression":"128*36"
            }
            '''
            tool_result = run_tool(tool_name, arguments)

            new_messages = messages + [
                message.model_dump(),
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": tool_result,
                },
            ]

            final_response = self.client.chat.completions.create(
                model=self.model,
                messages=new_messages,
                temperature=temperature,
            )

            return (final_response.choices[0].message.content or "").strip()

        except Exception as e:
            raise RuntimeError(f"LLM tool call failed: {e}") from e


llm_client = LLMClient()