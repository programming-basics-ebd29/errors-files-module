import csv
import json
from dataclasses import dataclass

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

with open("files/users.json", "r", encoding="utf-8") as file:
    users = json.load(file)
    for u in users:
        if u["balance"] > 1000:
            u["status"] = "Regular"
            #u рядок
print(users)
with open("output files/new_user.json", "w", encoding="utf-8") as file:
    json.dump(users, file)
with open("output files/new_user.json", "r") as file:
    users = json.load(file)
    for u in users:
        u["balance"] +=50

with open("output files/new_new_user.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4)

