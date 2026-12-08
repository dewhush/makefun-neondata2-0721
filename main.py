import os

LINE = "I renamed every variable to data2 because a name is a claim about contents, and data2 claims nothing."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"{len(LINE)} chars: {LINE}")
