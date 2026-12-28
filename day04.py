def validate_weather_args(arguments: dict) -> bool:
    # 由你实现，如果参数合法返回True，否则返回False
    if "city" not in arguments:
        return False
    if not isinstance(arguments["city"], str):
        return False
    if not arguments["city"].strip():
        return False
    city = arguments["city"].strip()
    return city




schema = {
    "query": str,
    "limit": int,
    "exact": bool
}

def validate_args(arguments: dict, schema: dict) -> bool:
    extra_keys  = arguments.keys() - schema.keys()
    if extra_keys:
        return False
    for key, expected_type in schema.items():
        if key not in arguments:
            return False
        if not isinstance(arguments.get(key), expected_type):
            return False
        
    return True


from collections.abc import Callable
from typing import TypedDict



class ToolBase(TypedDict):
    name: str
    description: str
    return_type: str

# 工具公开信息
class ToolInfo(ToolBase):
    args: dict[str, str]


# 工具完整信息
class Tool(ToolBase):
    function: Callable
    args: list[str]


# 工具注册中心
tools: dict[str, Tool] = {}


# 注册工具
def register_tool(name: str,
    description: str,
    function: Callable,
    args: dict[str, type],
    return_type: str): -> None:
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
            "args": {
                k:v.__name__ for k, v in tool["args"].items()
            },
            "return_type": tool["return_type"],
        }
        for tool in tools.values()
    ]