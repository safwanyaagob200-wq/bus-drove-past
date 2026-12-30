import os

os.makedirs("/output", exist_ok=True)
sentence = "I stop for pulled cords, not your waving, not your little jog alongside the bus — that's aerobics, and you never actually asked."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence + "\n")
