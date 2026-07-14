import ast # 语法树，把表达式拆开，防止恶意数据
import operator
from typing import Any


_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow, #幂运算
    ast.USub: operator.neg,
}


def _safe_eval_node(node: ast.AST) -> Any:
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only int and float constants are allowed")

    if isinstance(node, ast.BinOp):
        left = _safe_eval_node(node.left)
        right = _safe_eval_node(node.right)
        op_type = type(node.op)
        if op_type not in _ALLOWED_OPERATORS:
            raise ValueError("Operator not allowed")
        return _ALLOWED_OPERATORS[op_type](left, right)

    if isinstance(node, ast.UnaryOp):
        operand = _safe_eval_node(node.operand)
        op_type = type(node.op)
        if op_type not in _ALLOWED_OPERATORS:
            raise ValueError("Operator not allowed")
        return _ALLOWED_OPERATORS[op_type](operand)

    raise ValueError("Expression not allowed")


def calculator(expression: str) -> str:
    tree = ast.parse(expression, mode="eval")
    result = _safe_eval_node(tree.body)
    return str(result)


def get_tool_definitions() -> list[dict]:
    return [
        {
            "type": "function",
            "function": {
                "name": "calculator",
                "description": "计算一个简单数学表达式，例如 128 * 36。",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "expression": {
                            "type": "string",
                            "description": "数学表达式，例如 128 * 36",
                        }
                    },
                    "required": ["expression"],
                },
            },
        }
    ]


def run_tool(tool_name: str, arguments: dict) -> str:
    if tool_name == "calculator":
        return calculator(arguments["expression"])
    raise ValueError(f"Unknown tool: {tool_name}")