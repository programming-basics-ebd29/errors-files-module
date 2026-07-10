import csv
import json

# Ваш код для завдань нижче:
# with open("files/clients.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row["name"])


valid_transactions = []
failed_transactions = []
with open("files/transactions.csv", "r", encoding = "utf-8") as file:
    reader = csv.DictReader(file)
    suma = 0
    for row in reader:
        if row["status"] == "success":
            try:
                suma =+ float(row["amount"])
                valid_transactions.append(row)
            except ValueError:
                print(f"unsupported value {row["amount"]}")
        else:
            failed_transactions.append(row)

print(valid_transactions)


with open("files/valid_transactions.csv", "w", encoding = "utf-8") as file:
    writer = csv.DictWriter(file, fieldnames = valid_transactions[0].keys())
    writer.writeheader()
    writer.writerows(valid_transactions)

with open("files/failed_transactions.csv", "w", encoding = "utf-8") as file:
    writer = csv.DictWriter(file, fieldnames = failed_transactions[0].keys())
    writer.writeheader()
    writer.writerows(failed_transactions)