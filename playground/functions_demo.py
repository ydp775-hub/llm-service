def shorten (text: str, max_len: int = 20, suffix: str = "...") -> str:
    """Обрезает текст до max_len символов, добавляя suffix."""
    if len(text) <= max_len:
        return text
    return text[:max_len - len(suffix)] + suffix

def add_message(text: str, history: list[str]|None = None) -> list[str]:
    """Добавляет сообщение в историю."""
    result = list(history) if history is not None else []
    result.append(text)
    return result

def join_parts(*parts: str, sep: str = " ") -> str:
    """Объединяет части строки, убирая лишние пробелы."""
    parts = [part.strip() for part in parts if part.strip()]
    return sep.join(parts)

def parse_response(response: dict) -> tuple[str, int]:
    """Парсит ответ от LLM и возвращает текст и количество токенов."""
    choices = response.get("choices", [])
    if not choices:
        text = ""
    else:
        text = choices[0].get("message", {}).get("content", "")
    total_tokens = response.get("usage", {}).get("total_tokens", 0)
    return text, total_tokens

def bad_add_message(text: str, history: list[str] = []) -> list[str]:
    history.append(text)
    return history #дефолтный список создаётся один раз при определении функции, поэтому все вызовы без явного history пишут в один и тот же объект и накапливают сообщения

if __name__ == "__main__":
    print("bad вызов 1:", bad_add_message("первое"))
    print("bad вызов 2:", bad_add_message("второе"))

    print("shorten обычный:", shorten("hello world", 8))
    print("shorten граница:", shorten("hi", 8))

    print("add без history 1:", add_message("a"))
    print("add без history 2:", add_message("b"))

    old = ["hello"]
    new = add_message("world", old)
    print("add новый список:", new)
    print("add исходный список:", old)

    print("join с пустой частью:", join_parts("  hello  ", "   ", "world"))
    print("join без аргументов:", repr(join_parts()))

    print("parse пустой:", parse_response({}))
    print("parse полный:", parse_response({
        "choices": [{"message": {"content": "привет"}}],
        "usage": {"total_tokens": 7},
    }))
    