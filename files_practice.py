import csv
import json

# Ваш код для завдань нижче:

# suma =0
# succ = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         try:
#             suma += float(row["amount"])
#             succ.append(row)
#         except ValueError:
#             continue
# print(succ)
# with open("output files/sf.csv", "w") as file:
#     writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
#     writer.writeheader()
#     writer.writerows(succ)
#
# print(f"Total is {suma}")
#
#
# failed_transactions = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         if row["status"] == "failed":
#             failed_transactions.append(row)
#
# with open("output files/failed_t.csv", "w") as file:
#     writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
#     writer.writeheader()
#     writer.writerows(failed_transactions)

with open("files/users.json", "r", encoding = "utf-8") as file:
    users = json.load(file)
    for u in users:
        if u["balance"] > 1000:
            u["status"] = "VIP"
        else:
            u["status"] = "regular"


with open("output files/new_users.json", "w", encoding = "utf-8") as file:
    json.dump(users, file, indent = 4)


with open("output files/new_users.json", "r", encoding = "utf-8") as file:
    users = json.load(file)
    for u in users:
        u["balance"] += 50

with open("output files/new_new_users.json", "w", encoding = "utf-8") as file:
    json.dump(users, file, indent = 4)