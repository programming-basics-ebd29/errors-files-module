import csv
import json
import time

# Ваш код для завдань нижче:
import csv
valid_transactions = []
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    suma = 0
    for row in reader:
       if row["status"] == "success":
           try:
               suma += float(row['amount'])
               valid_transactions.append(row)
           except ValueError:
               print(f"Unsupported value {row['amount']}")
    print(suma)

with open("files/valid_transactions.csv", "w", encoding= "utf-8") as file:
    writer = csv.DictWriter(file, fieldnames= valid_transactions[0].keys())
    writer.writeheader()
    writer.writerows(valid_transactions)

# for i in range(30):
#     print(i)
#     time.sleep(1)

import csv
invalid_transactions = []
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
       if row["status"] == "failed":
           try:
               invalid_transactions.append(row)
           except ValueError:
               print(f"Unsupported value {row['amount']}")


with open("files/invalid_transactions.csv", "w", encoding= "utf-8") as file:
    writer = csv.DictWriter(file, fieldnames= invalid_transactions[0].keys())
    writer.writeheader()
    writer.writerows(invalid_transactions)