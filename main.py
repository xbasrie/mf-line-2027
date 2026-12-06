import os

TEXT = "By 2027, Bitcoin passes $250,000 while your AI assistant quietly manages your money better than you ever did."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
