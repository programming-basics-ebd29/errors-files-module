import csv
import json
import time

# Ваш код для завдань нижче:
# import csv
# valid_transactions = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     suma = 0
#     for row in reader:
#        if row["status"] == "success":
#            try:
#                suma += float(row['amount'])
#                valid_transactions.append(row)
#            except ValueError:
#                print(f"Unsupported value {row['amount']}")
#     print(suma)
#
# with open("files/valid_transactions.csv", "w", encoding= "utf-8") as file:
#     writer = csv.DictWriter(file, fieldnames= valid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(valid_transactions)
#
# # for i in range(30):
# #     print(i)
# #     time.sleep(1)
#
# import csv
# invalid_transactions = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#        if row["status"] == "failed":
#            try:
#                invalid_transactions.append(row)
#            except ValueError:
#                print(f"Unsupported value {row['amount']}")
#
#
# with open("files/invalid_transactions.csv", "w", encoding= "utf-8") as file:
#     writer = csv.DictWriter(file, fieldnames= invalid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(invalid_transactions)

# users_new = []
# with open("files/users.json", "r", encoding="utf-8") as file:
#     users = json.load(file)
#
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
#                 "status": "regular"
#             })
#
# print(users_new)
#
# with open("files/users_updated.json", "w", encoding="utf-8") as file:
#     json.dump(users_new, file, indent=4)
#
# new_file = []
# with open("files/users_updated.json", "r", encoding="utf-8") as file:
#     users_updated = json.load(file)
#
#     for user in users_updated:
#         if user["balance"] > 1000:
#             new_file.append({
#                 "id": user["id"],
#                 "balance": user["balance"] + 50,
#                 "status": "VIP"
#             })
#         else:
#             new_file.append({
#                 "id": user["id"],
#                 "balance": user["balance"] + 50,
#                 "status": "regular"
#             })
# print(new_file)
# with open("files/new_file.json", "w", encoding="utf-8") as file:
#     json.dump(new_file, file, indent=4)

filename = input("Enter the file to search: ")
while True:
    try:
        with open(f"files/{filename}", 'r', encoding="utf-8") as file:
            print(file.readlines())
    except FileNotFoundError:
        print("File not found")
        break



