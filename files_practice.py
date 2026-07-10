import csv
import json

# Ваш код для завдань нижче:
import csv
valid_transaction=[]
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    suma = 0
    for row in reader:
        if row["status"] == "success":
            try:
                suma = suma + float(row["amount"])
                valid_transaction.append(row)
            except ValueError:
                print(f"Unsupported value {row['amount']}")
        else:

    print(suma)
with open("files/transactions.csv", "w", encoding="utf-8", newline='') as file:
    writer = csv.DictWriter(file, fieldnames=valid_transaction[0].keys())
    writer.writeheader()
    writer.writerows(valid_transaction)