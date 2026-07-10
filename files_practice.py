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
print(succ)
with open("output_files/st.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
    writer.writeheader()
    writer.writerows(succ)
print(f"Total: {suma}")

failed_transactions = []
succ = []
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["status"] == "failed":
            failed_transactions.append(row)
print(failed_transactions)
with open("transactions/failed_t.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
    writer.writeheader()
    writer.writerows(failed_transactions)

with open("files/users.json", "r", newline="", encoding="utf-8") as file:
    users = json.load(file)
    for u in users:
        if u["balance"] > 1000:
            u["status"] = "VIP"
        else:
            u["status"] = "Regular"
with open("output_files/new_user.json", "w", newline="", encoding="utf-8") as file:
    json.dump(users, file)