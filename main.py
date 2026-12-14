import os

note = (
    "Morning, gorgeous. Toothpaste on your chin, "
    "coffee's made, and yes \u2014 you snored."
)

assert 1 <= len(note) <= 140 and "\n" not in note
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(note + "\n")
