import csv
import json

# Ваш код для завдань нижче:

with open("data.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["name"], row["price"]) # Доступ до колонок за назвою