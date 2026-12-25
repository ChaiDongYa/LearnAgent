Message = dict[str, str]

sessions: dict[str, list[Message]] = {}


def get_session(session_id: str) -> list[Message]:
    if session_id not in sessions:
        sessions[session_id] = []

    return sessions[session_id]


def fake_model(messages: list[Message]) -> str:
    for message in messages:
        print(f"{message['role']}: {message['content']}")

    return "这是模型的模拟回答"


def chat(session_id: str, text: str) -> str:
    if not text.strip():
        return "输入不能为空"

    history = get_session(session_id)

    user_msg = {"role": "user", "content": text}

    request = history + [user_msg]

    try:
        response = fake_model(request)
    except TimeoutError:
        return "模型请求超时，请稍后重试"

    history.append(user_msg)
    history.append({
        "role": "assistant",
        "content": response
    })

    return response