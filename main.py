import os

TEXT = "I survived a hundred drizzles, but that gust introduced me to a lamppost, a puddle and my limits in one meeting I never agreed to attend."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
