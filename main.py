first = "Sorry I'm late — my mirror called a stand-up, and it ran long "
second = "because neither of us would admit we were blocked."
import os
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(first + second + "\n")
