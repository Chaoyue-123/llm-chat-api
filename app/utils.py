import json
from pathlib import Path
from typing import Any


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