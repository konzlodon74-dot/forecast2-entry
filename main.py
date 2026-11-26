import os

# One-line forecast for the invented city of Brizzleford (<=120 chars).
LINE = "Brizzleford: light rain until noon, then heavier rain arriving to apologise for the light rain."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
