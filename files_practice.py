import csv
import json

# Ваш код для завдань нижче:

#1
suma = 0
succ = []
with open ("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            suma += float(row["amount"])
            succ.append(row)
        except ValueError:
            continue

with open ("Output files.st.csv", "w", newline = "") as file:
    writer = csv.DictWriter(file, fieldnames=["id","amount","category","status"])
    writer.writeheader()
    writer.writerows(succ)
    # записує наш файл succ вновий створений файл
print (f"Total is {suma}")

#2
failed_transactions = []
with open ("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["status"] == "failed":
            failed_transactions.append(row)

with open ("Output files/faild_t.st.csv", "w", newline = "") as file:
    writer = csv.DictWriter(file, fieldnames=["id","amount","category","status"])
    writer.writeheader()
    writer.writerows(failed_transactions)

#3
with open ("files/users.json", "r", encoding="utf-8") as file:
    users = json.load(file)
    for u in users:
        if u ["balance"]>1000:
            u["status"] = "VIP"
        else:
            u["status"] = "Regular"
    print(users)

with open ("Output files/new_users.json", "w", encoding="utf-8") as file:
    json.dump(users, file)

with open ("Output files/new_users.json", "r", encoding="utf-8") as file:
    users = json.load(file)
    for u in users:
        u["balance"] = u["balance"] + 50

with open ("Output files/new_new_users.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4)

