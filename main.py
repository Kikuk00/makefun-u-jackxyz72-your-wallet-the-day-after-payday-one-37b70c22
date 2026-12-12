import os

LINE = "Yesterday I held $2,847 and felt rich. Today I'm a receipt folder for $1,150 rent, $212 groceries that were 'just milk,' and a $39.99 gym I visited twice — emotionally, in January."

assert 1 <= len(LINE) <= 200 and "\n" not in LINE

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
