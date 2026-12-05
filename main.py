import os

ENTRY = "The update finished at 99%, restarted, and reopened the tab I closed in 2019 — just to remind me it never forgets, and neither will I."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
