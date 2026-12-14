def classify_status(code: int) -> str:
    if 200 <= code <= 299:
        return "ok"
    elif code == 429:
        return "rate_limit"
    elif 400 <= code <= 499:
        return "client_error"
    elif 500 <= code <= 599:
        return "server_error"
    else:
        return "unknown"

    
def number_lines(lines: list[str]) -> list[str]: #не нашел где применить enumerate, хотя хотел изначально черз него 
    result = []
    for line in lines:
        line = line.strip()
        if line:
            result.append(f"{len(result) + 1}. {line}")
    return result


def format_scores(docs: list[str], scores: list[float]) -> list[str]:
    result = []
    for doc, score in zip(docs, scores, strict=True):
        doc = doc.strip()
        result.append(f"{doc}: {score:.2f}")
    return result


def successful_attempt(statuses: list[int], max_attempts: int) -> int:
    for i, status in enumerate(statuses[:max_attempts], start=1):
        if status == 200:
            return i
    return -1