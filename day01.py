def is_valid_input(text: str) -> bool:
    return bool(text.strip())


def fake_model(prompt: str) -> str:
    if prompt == "超时":
        raise TimeoutError("模拟超时")
    return "你好，练习者"


def chat(text: str) -> str:
    if not is_valid_input(text):
        return "输入不能为空"

    try:
        return fake_model(text)
    except TimeoutError:
        return "模型请求超时，请稍后重试"