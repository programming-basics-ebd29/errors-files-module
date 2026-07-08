import csv
import json

# Ваш код для завдань нижче:
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    transactions = list(csv.DictReader(file))
transactions_fail = []
for transaction in transactions:
    if transaction["status"] == "failed":
        transactions_fail.append(transaction)
print(transactions_fail)