# import csv
# import json
# valid_transactions = []
# suma = 0
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         if row["status"] == "success":
#             try:
#                 suma += float(row["amount"])
#                 valid_transactions.append(row)
#             except ValueError:
#                 print(f"Unsuported amount {row["amount"]}")
#
#     print(suma)
# with open("files/transactions.csv", "w", encoding="utf-8") as file:
#     writer = csv.DictWriter(file,fieldnames=valid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(valid_transactions)
#
# import csv
#
# failed_rows = []
#
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         if row["status"] == "failed":
#             failed_rows.append(row)
#
# with open("files/failed_transactions.csv", "w", encoding="utf-8", newline="") as file:
#     writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
#     writer.writeheader()
#     writer.writerows(failed_rows)
# print(failed_rows)
# import json
#
# user_new = []
# with open("files/users.json", "r", encoding="utf-8") as file:
#     users = json.load(file)
#
#     for user in users:
#         if user["balance"] > 1000:
#             user_new.append({
#                 "id": user["id"],
#                 "balance": user["balance"],
#                 "status": user["status"], })
#     else:
#         user_new.append({
#             "id": user["id"],
#             "balance": user["balance"],
#             "status": "regular",
#         })
# with open("file/users.json", "w", encoding="utf-8") as file:
#     json.dump(user_new, file, indent=4)
import json

with open("files/users.json", "r", encoding="utf-8") as file:
    users = json.load(file)

for user in users:
    user["balance"] += 50

with open("files/users_bonus.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4, ensure_ascii=False)
