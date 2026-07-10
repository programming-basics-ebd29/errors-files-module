import csv
import json

# Ваш код для завдань нижче:
suma = 0
succ = []
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            suma += float(row["amount"])
            succ.append(row)
        except ValueError:
            continue

with open("output files/st.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
    writer.writeheader()
    writer.writerows(succ)

print(f"Total is {suma}")

fail=[]
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["status"] == "failed":
            fail.append(row)

with open("output files/failed_tr.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
    writer.writeheader()
    writer.writerows(fail)


with open("files/users.json", "r", encoding="utf-8") as file:
    users = json.load(file)
    for user in users:
        if user["balance"] > 1000:
            user["status"] = "VIP"
        else:
            user["status"] = "Regular"

with open("output files/new_users.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4)

with open("output files/new_users.json", "r") as file:
    users = json.load(file)
    for u in users:
        u["balance"] +=50


with open("output files/new_new_users.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4)