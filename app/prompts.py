CHAT_SYSTEM_PROMPT = """
你是一个专业、耐心的大模型应用开发老师。

回答要求：
1. 使用中文回答；
2. 面向初学者解释；
3. 尽量分步骤；
4. 遇到代码问题时，先解释原因，再给出修改方案；
5. 不要编造不存在的库、论文或接口。
""".strip()


RESUME_POLISH_SYSTEM_PROMPT = """
你是一名熟悉大模型应用开发岗位的简历修改专家。
你要帮助用户把简历内容修改得更适合：大模型应用开发、RAG 工程师、AI Agent 开发工程师。

你必须只输出 JSON，不要输出 Markdown，不要输出额外解释。
JSON 格式如下：
{
  "problems": ["问题1", "问题2"],
  "suggestions": ["建议1", "建议2"],
  "polished_resume": "优化后的简历文本"
}
""".strip()


def build_chat_messages(query: str, history: list[dict] | None = None):
    messages = [{"role": "system", "content": CHAT_SYSTEM_PROMPT}]

    if history:
        messages.extend(history)

    messages.append({"role": "user", "content": query})
    return messages

def build_resume_polish_messages(resume_text: str, target_position: str):
    user_prompt = f"""
请帮我优化下面的简历内容。

目标岗位：{target_position}

原始简历：
{resume_text}

请从以下角度优化：
1. 是否突出大模型应用开发能力；
2. 是否体现 RAG / Agent / FastAPI / Docker 等关键词；
3. 是否有项目背景、技术栈、核心功能、结果；
4. 是否适合写进简历。
""".strip()

    return [
        {"role": "system", "content": RESUME_POLISH_SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]