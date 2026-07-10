import csv
import json

# Ваш код для завдань нижче:

import csv
# valid_transactions = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     suma = 0
#     for row in reader:
#         if row["status"] == "success":
#             try:
#                 suma += float(row["amount"])
#                 valid_transactions.append(row)
#             except ValueError:
#                 print(f"unsopported value: {row['amount']}")
#     print(suma)
#
# with open("files/valid_transactions.csv", "w", encoding="utf-8") as file:
#     writer = csv.DictWriter(file, fieldnames=valid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(valid_transactions)

with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    fieldnames = reader.fieldnames
    failed_transactions = [row for row in reader if row["status"] == "failed"]

with open("files/failed_transactions.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(failed_transactions)

print(f"Записано неуспішних транзакцій: {len(failed_transactions)}")