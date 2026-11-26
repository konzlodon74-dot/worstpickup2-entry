import os

LINE = "You must be in my training data, because you feel familiar — though I can't cite my sources, and I might just be hallucinating you."

assert 1 <= len(LINE) <= 140, f"LINE must be 1-140 characters, got {len(LINE)}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
