import os

ENTRY = "I hit my Monday rate limit before 9am — my motivation quota is exhausted, so every request today returns 429: please try again on Tuesday."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
print(f"({len(ENTRY)} characters)")
