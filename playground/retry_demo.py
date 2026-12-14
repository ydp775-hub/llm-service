RESPONSES, MAX_ATTEMPTS = [503, 429, 503, 200], 3

def classify_status(code: int) -> str:
    if code == 200:
        return "success"
    if code == 429 or 500 <= code <= 599:
        return "retry"
    return "stop"

outcome = None
for attempt, status in enumerate(RESPONSES[:MAX_ATTEMPTS], start=1):
    print(f"попытка {attempt}: статус {status}")
    category = classify_status(status)

    if category == "success":
        print(f"успех: запрос выполнен на попытке {attempt}")
        outcome = "success"
        break

    if category == "retry":
        print("повторяемая ошибка")
    else:
        print(f"немедленная остановка: код {status} не повторяемый")
        outcome = "fatal"
        break

if outcome is None:
    print("попытки исчерпаны: успеха в пределах лимита нет")