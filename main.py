import os

LINE = (
    "Fifth snooze? The blanket has custody now, the floor is freezing, "
    "and your 9 a.m. meeting just sent a search party."
)

assert len(LINE) <= 139
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
