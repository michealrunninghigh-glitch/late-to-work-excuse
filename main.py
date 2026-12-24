first = "Sorry I'm late — my mirror called a stand-up, and it ran long "
second = "because neither of us would admit we were blocked."
import os
for p in ("/output/entry.txt", "entry.txt"):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True); open(p, "w", encoding="utf-8").write(first + second + "\n")
