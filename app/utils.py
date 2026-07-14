import json
from pathlib import Path
from typing import Any
import re

def ensure_dir(path: str | Path) -> None:
    """确保目录存在，如果不存在则创建。"""
    path = Path(path)
    if not path.exists():
        path.mkdir(parents=True, exist_ok=True)

def read_json(path: str | Path, default: dict = None) -> dict:
    """读取 JSON 文件，如果文件不存在则返回默认值。"""
    path = Path(path)
    if not path.exists():
        return default or {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def write_json(path: str | Path, data: Any) -> None:
    """将数据写入 JSON 文件，如果目录不存在则创建。"""
    path = Path(path)
    ensure_dir(path.parent)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)    

def extract_json_text(text: str) -> str:
    text = text.strip()

    if text.startswith("```"):
        text = re.sub(r"^```json\s*", "", text)
        text = re.sub(r"^```\s*", "", text)
        text = re.sub(r"\s*```$", "", text)

    start = text.find("{")
    end = text.rfind("}")

    if start != -1 and end != -1 and end > start:
        return text[start : end + 1]

    return text


def parse_json_output(text: str) -> dict[str, Any]:
    json_text = extract_json_text(text)

    try:
        data = json.loads(json_text)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON output: {text}") from e

    if not isinstance(data, dict):
        raise ValueError("JSON output must be an object/dict")

    return data