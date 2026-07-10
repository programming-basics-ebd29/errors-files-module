import csv
import json

# Ваш код для завдань нижче:
#task 1
suma=0
succ=[]
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            suma += float(row["amount"])
            succ.append(row)
        except ValueError :
            continue
print(succ)
with open("output files/st.csv", "w") as file:
    writter = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status" ])
    writter.writeheader()
    writter.writerows(succ)
print(f"Total is {suma}")

#task 2
failed_transactions=[]
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["status"] == "failed":
            failed_transactions.append(row)
with open("output files/failed_t.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status" ])
    writer.writeheader()
    writer.writerows(failed_transactions)
