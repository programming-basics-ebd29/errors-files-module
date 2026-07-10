import csv
import json

# Ваш код для завдань нижче:
# with open("files/clients.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row["name"])


# valid_transactions = []
# failed_transactions = []
# with open("files/transactions.csv", "r", encoding = "utf-8") as file:
#     reader = csv.DictReader(file)
#     suma = 0
#     for row in reader:
#         if row["status"] == "success":
#             try:
#                 suma =+ float(row["amount"])
#                 valid_transactions.append(row)
#             except ValueError:
#                 print(f"unsupported value {row["amount"]}")
#         else:
#             failed_transactions.append(row)
#
# print(valid_transactions)
#
#
# with open("files/valid_transactions.csv", "w", encoding = "utf-8") as file:
#     writer = csv.DictWriter(file, fieldnames = valid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(valid_transactions)
#
# with open("files/failed_transactions.csv", "w", encoding = "utf-8") as file:
#     writer = csv.DictWriter(file, fieldnames = failed_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(failed_transactions)


# user_new =[]
#
# with open("files/users.json", "r") as file:
#     users = json.load(file)
#     for user in users:
#         if user["balance"] > 1000:
#             user_new.append({
#                 "id": user["id"],
#                 "balance": user["balance"],
#                 "status": "VIP",
#             })
#         else:
#             user_new.append({
#                 "id": user["id"],
#                 "balance": user["balance"],
#                 "status": "regular",
#             })
#
# print(user_new)
#
# with open("files/users_updated.json", "w", encoding="utf-8") as file:
#     json.dump(user_new, file, indent=4)

# new_balance_list = []
# with open("files/users_updated.json", "r", encoding="utf-8") as file:
#     users = json.load(file)
#     for user in users:
#         user["balance"] += 50
#         new_balance_list.append(user)
#
# with open("files/users_updated_balance.json", "w", encoding="utf-8") as file:
#     json.dump(new_balance_list, file, indent=4)


while True:
    filename = input("Enter the file name:")
    try:
        with open(f"files/{filename}","r", encoding="utf-8") as file:
            print(file.readlines())
    except FileNotFoundError:
        print("File not found")