from pathlib import Path
from typing import Dict, List

from app.schemas import ChatMessage
from app.utils import read_json, write_json


HISTORY_PATH = Path("data/chat_history.json")


class ChatMemory:
    """简单 JSON 文件版会话记忆。

    注意：
    1. 这是学习版，不适合高并发生产环境；
    2. 后续真实项目可以换成 SQLite / MySQL / Redis；
    3. 这里的重点是理解多轮对话 history 的结构。
    """

    def __init__(self, path: Path = HISTORY_PATH):
        self.path = path

    def _load_all(self) -> Dict[str, List[dict]]:
        return read_json(self.path, default={}) or {}

    def _save_all(self, data: Dict[str, List[dict]]) -> None:
        write_json(self.path, data)

    def get_messages(self, session_id: str) -> List[dict]:
        data = self._load_all()
        return data.get(session_id, [])

    def add_message(self, session_id: str, role: str, content: str) -> None:
        data = self._load_all()
        data.setdefault(session_id, [])
        data[session_id].append({"role": role, "content": content})
        self._save_all(data)

    def clear(self, session_id: str) -> None:
        data = self._load_all()
        if session_id in data:
            del data[session_id]
        self._save_all(data)

    def trim_messages(self, messages: List[dict], max_rounds: int = 5) -> List[dict]:
        """保留最近 max_rounds 轮对话。

        一轮通常包括 user + assistant 两条消息。
        max_rounds=5 表示最多保留最近 10 条历史消息。
        """
        max_messages = max_rounds * 2
        return messages[-max_messages:]


chat_memory = ChatMemory()