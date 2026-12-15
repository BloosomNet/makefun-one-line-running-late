import os

LINE = "My alarm clock filed for divorce this morning, and I had to stay for the custody hearing over the snooze button."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
