from collections.abc import Callable

Tool = dict[str, str | Callable | list[str]]
tools: dict[str, Tool] = {}

def register_tool(name: str, description: str, function: Callable, args: list[str], return_type: str) -> None:
    tool: Tool | None = get_tool(name)
    if tool:
        raise ValueError(f"Tool {name} already registered")
    tools[name] = {
        "name": name,
        "description": description,
        "function": function,
        "args": args,
        "return_type": return_type
    }

def get_tool(name: str) -> Tool | None:
    return tools.get(name)


def list_tools():
    result = []
    for tool in tools.values():
        result.append({
            "name": tool["name"],
            "description": tool["description"],
            "args": tool["args"],
            "return_type": tool["return_type"]
        })
    return result