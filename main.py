import os

TEXT = "I've been at one percent for twenty minutes, and honestly, I'm just dying for the drama."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT)
os.chmod(path, 0o644)
