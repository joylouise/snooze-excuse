import os

os.makedirs("/output", exist_ok=True)
LINE = "Please, five more minutes — you only work one second a day, surely you can take this one off."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
