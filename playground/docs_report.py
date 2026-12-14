DOCS = ["faq", "guide", "policy", "notes"]
SCORES = [0.912, 0.774, 0.428, 0.133]

for row, (doc, score) in enumerate(zip(DOCS, SCORES, strict=True), start=1):
    print(f"{row}. {doc}: {score:.2f}")