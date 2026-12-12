PRICE_PER_1K = 0.002
BATCH_SIZE = 32

question, tokens = input(), int(input())
cost = (tokens / 1000) * PRICE_PER_1K
context = "Zaglushka"
prompt = f"Вопрос: {question}\nКонтекст: {context}"

print(
    f"стоимость: {cost:.4f},\nколичество симоволов: {len(prompt)},\nколичество батчей: {(100 + BATCH_SIZE - 1) // BATCH_SIZE}"
)
