import os

TEXT = "In my defence, you opened me indoors, pointed me at a bus, and the wind simply accepted the invitation before I could resign."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
