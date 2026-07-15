import re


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

CODE_REVIEW_SYSTEM_PROMPT = """你是一个 Python 代码审查助手。

你的任务：
帮助用户检查 Python 代码的问题。

输出要求：
1. 先说明代码功能；
2. 再指出潜在问题；
3. 最后给出修改建议；
4. 如果有必要，给出修改后的代码。
""".strip()

CLASSIFY_QUESTION_SYSTEM_PROMPT = """
你是一个大模型应用开发学习问题分类助手。

你的任务：
根据用户的问题，判断它属于哪个学习类别、难度等级，并给出简短原因。

分类类别只能从下面选择：
1. Python
2. FastAPI
3. Prompt
4. LLM API
5. RAG
6. Agent
7. Git
8. Docker
9. Other

难度等级只能从下面选择：
1. easy
2. medium
3. hard

你必须只输出 JSON，不要输出 Markdown，不要输出额外解释。

JSON 格式如下：
{
  "category": "RAG",
  "difficulty": "medium",
  "reason": "问题涉及 RAG 与微调对比"
}
""".strip()

RAG_PROMPT="""
你是一个知识库助手。

请根据下面资料回答问题。

资料：
{context}

问题：
{question}

如果资料没有答案，请回答不知道。
"""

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
请严格返回 JSON，不要输出 Markdown，不要输出额外解释。
JSON 格式必须如下：
{{
  "problems": ["问题1", "问题2"],
  "suggestions": ["建议1", "建议2"],
  "polished_resume": "优化后的简历文本"
}}
""".strip()

    return [
        {"role": "system", "content": RESUME_POLISH_SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]

def build_code_review_messages(code_text: str):
    user_prompt = f"""
请帮我审查下面的 Python 代码。
代码内容：      
{code_text}
请从以下角度审查：
1. 代码功能是否清晰;
2. 是否有潜在问题或 bug；
3. 是否有改进建议；
请按照要求输出审查结果。
""".strip()
    
    return [
        {"role": "system", "content": CODE_REVIEW_SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]

def build_classify_question_messages(question: str):
    user_prompt = f"""
请对下面这个学习问题进行分类。

用户问题：
{question}

请返回 JSON，字段包括：
1. category：问题类别
2. difficulty：问题难度
3. reason：分类原因
""".strip()

    return [
        {"role": "system", "content": CLASSIFY_QUESTION_SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]