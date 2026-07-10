import csv
import json

# Ваш код для завдань нижче:

import csv

invalid_transactions = []
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["status"] == "failed":
            try:
                invalid_transactions.append(row)
            except ValueError:
                print(f"Unsupported value: {row['amount']}")


with open("files/invalid_transactions.csv", "w", encoding="utf-8", newline='') as file:
    writer = csv.DictWriter(file, fieldnames=invalid_transactions[0].keys())
    writer.writeheader()
    writer.writerows(invalid_transactions)

