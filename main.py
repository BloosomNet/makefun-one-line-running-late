import os

LINE = "My alarm clock filed for divorce this morning, and I had to stay for the custody hearing over the snooze button."

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
