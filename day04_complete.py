"""Day 04 · 从模型请求到工具结果。只用 Python 标准库和模拟数据。

建议先看文件末尾的 main()，再看 execute_tool() 如何处理一条请求。
运行方式：在项目目录用虚拟环境的 Python 运行 day04_complete.py。
"""

import json
from collections.abc import Callable
from typing import TypedDict


# 1. 两个本地工具。记录进入函数体的次数，方便验证错误请求是否被拦截。
calls: list[str] = []


def get_weather(city: str) -> dict:
    calls.append("get_weather")
    weather = {
        "北京": {"temperature": 12, "wind_speed": 3},
        "上海": {"temperature": 18, "wind_speed": 7},
    }
    if city not in weather:
        raise ValueError("没有该城市的模拟天气数据")
    return weather[city]


def add(a: int, b: int) -> int:
    calls.append("add")
    return a + b


# 2. 公共字段只写一次。内部用类型对象校验，对外提供可转成 JSON 的名称。
class ToolBase(TypedDict):
    name: str
    description: str
    return_type: str


class ToolInfo(ToolBase):
    args: dict[str, str]


class Tool(ToolBase):
    args: dict[str, type]
    function: Callable


tools: dict[str, Tool] = {}


def register_tool(
    name: str,
    description: str,
    function: Callable,
    args: dict[str, type],
    return_type: str,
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


def get_tool(name: str) -> Tool:
    if name not in tools:
        raise KeyError(f"未注册的工具：{name}")

    tool = tools[name].copy()
    tool["args"] = tool["args"].copy()
    return tool


def list_tools() -> list[ToolInfo]:
    return [
        {
            "name": tool["name"],
            "description": tool["description"],
            "args": {key: t.__name__ for key, t in tool["args"].items()},
            "return_type": tool["return_type"],
        }
        for tool in tools.values()
    ]


# 3. 本练习的参数全部必填，不能多传。类型严格匹配，避免把 True 当作整数 1。
def validate_args(arguments: dict, schema: dict[str, type]) -> bool:
    if arguments.keys() != schema.keys():
        return False
    for key, expected_type in schema.items():
        if type(arguments[key]) is not expected_type:
            return False
    return True


def normalize_city(city: str) -> str | None:
    cleaned = city.strip()
    return cleaned if cleaned else None


# 4. 执行器。每次只接收一个请求。成功和失败都带回同一个 call_id。
def execute_tool(request: dict) -> dict:
    call_id = request.get("call_id")
    name = request.get("name")
    arguments = request.get("arguments")

    def fail(message: str) -> dict:
        return {"call_id": call_id, "success": False, "error": message}

    if not isinstance(call_id, str) or not call_id.strip():
        return fail("缺少有效的调用编号")
    if not isinstance(name, str) or not name.strip():
        return fail("缺少有效的工具名称")

    # 只有注册过的名字才能进入调用流程。get_tool 查找失败时会抛出异常。
    try:
        tool = get_tool(name)
    except KeyError:
        return fail(f"未注册的工具：{name}")

    if not isinstance(arguments, dict) or not validate_args(arguments, tool["args"]):
        return fail("参数名称或类型不符合工具要求")

    # 只清理本次调用的副本，保留原始请求，便于复盘。
    params = arguments.copy()
    if name == "get_weather":
        city = normalize_city(params["city"])
        if city is None:
            return fail("城市不能为空")
        params["city"] = city

    # 走到这里才真正执行工具。**params 把字典展开成具名参数。
    try:
        result = tool["function"](**params)
    except ValueError as error:
        return fail(str(error))
    except TimeoutError:
        return fail("工具调用超时，请稍后重试")

    return {"call_id": call_id, "success": True, "result": result}


# 5. 用固定请求模拟大模型的输出。试着改动其中一个字段再运行。
def main() -> None:
    register_tool("get_weather", "查询模拟天气，温度单位 °C，风速单位 m/s",
                  get_weather, {"city": str}, "dict")
    register_tool("add", "两个整数相加", add, {"a": int, "b": int}, "int")

    print("提供给模型的工具说明")
    print(json.dumps(list_tools(), ensure_ascii=False, indent=2))

    requests = [
        {"call_id": "call_001", "name": "get_weather", "arguments": {"city": "北京"}},
        {"call_id": "call_002", "name": "get_weather", "arguments": {}},
        {"call_id": "call_003", "name": "get_weather", "arguments": {"city": 123}},
        {"call_id": "call_004", "name": "unknown", "arguments": {}},
        {"call_id": "call_005", "name": "add", "arguments": {"a": 10, "b": 20}},
        {"call_id": "call_006", "name": "get_weather", "arguments": {"city": "  上海  "}},
    ]
    for request in requests:
        print("\n请求", json.dumps(request, ensure_ascii=False))
        before = len(calls)
        response = execute_tool(request)
        print("响应", json.dumps(response, ensure_ascii=False))
        print("本次工具调用次数", len(calls) - before)


if __name__ == "__main__":
    main()
