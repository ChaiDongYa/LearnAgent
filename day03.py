from collections.abc import Callable
from typing import TypedDict


# 工具公开信息
class ToolInfo(TypedDict):
    name: str
    description: str
    args: list[str]
    return_type: str


# 工具完整信息
class Tool(ToolInfo):
    function: Callable


# 工具注册中心
tools: dict[str, Tool] = {}


# 注册工具
def register_tool(
    name: str,
    description: str,
    function: Callable,
    args: list[str],
    return_type: str
) -> None:

    if name in tools:
        raise ValueError(f"工具已注册：{name}")

    tools[name] = {
        "name": name,
        "description": description,
        "function": function,
        "args": args.copy(),
        "return_type": return_type,
    }


# 获取指定工具
def get_tool(name: str) -> Tool:
    if name not in tools:
        raise KeyError(f"未注册的工具：{name}")

    tool = tools[name].copy()
    tool["args"] = tool["args"].copy()

    return tool


# 获取所有工具的公开信息
def list_tools() -> list[ToolInfo]:
    return [
        {
            "name": tool["name"],
            "description": tool["description"],
            "args": tool["args"].copy(),
            "return_type": tool["return_type"],
        }
        for tool in tools.values()
    ]