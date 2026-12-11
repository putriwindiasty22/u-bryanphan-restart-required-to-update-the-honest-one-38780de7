import os

LINE = "Restart required to install updates — yes, now, with your 40 unsaved tabs, the half-written email to your boss, and a form that times out in 90 seconds. I waited until it would hurt most."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
