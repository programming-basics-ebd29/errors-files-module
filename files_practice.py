import csv
import json

# Ваш код для завдань нижче:

import csv

# invalid_transactions = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         if row["status"] == "failed":
#             try:
#                 invalid_transactions.append(row)
#             except ValueError:
#                 print(f"Unsupported value: {row['amount']}")
#
#
# with open("files/invalid_transactions.csv", "w", encoding="utf-8", newline='') as file:
#     writer = csv.DictWriter(file, fieldnames=invalid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(invalid_transactions)
#
# users_new = []
# with open("files/users.json", "r", encoding="utf-8") as file:
#     users = json.load(file)
#     for user in users:
#         if user["balance"] > 1000:
#             users_new.append({
#                 "id": user["id"],
#                 "balance": user["balance"],
#                 "status": "VIP"
#             })
#         else:
#             users_new.append({
#                 "id": user["id"],
#                 "balance": user["balance"],
#                 "status": "Regular"
#             })
# print(users_new)
#
# with open("files/users.json", "r", encoding="utf-8") as file:
#     users = json.load(file)
#     for user in users:
#         user["balance"] = user["balance"] + 50
#
# with open("files/users_new.json", "w", encoding="utf-8") as file:
#     json.dump(users_new, file, ensure_ascii=False, indent=4)

while True:
    filename = input("Enter file to search: ")
    try:
        with open(f"files/{filename}", "r", encoding="utf-8") as csvfile:
            print(file.readlines())
    except FileNotFoundError:
        print("File not found")
