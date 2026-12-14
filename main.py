import os

entry = "BTC will be $45,850 on Fri Dec 18 because persistent spot selling keeps every rally capped below $48,000."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry + "\n")
print(entry)
