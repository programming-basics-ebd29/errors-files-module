import csv
import json

# Ваш код для завдань нижче:

# import csv
# valid_transactions = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     suma = 0
#     for row in reader:
#         if row["status"] == "success":
#             try:
#                 suma += float(row["amount"])
#                 valid_transactions.append(row)
#             except ValueError:
#                 print(f"Unsupported amount: {row["amount"]}")
#
#     print(suma)
#
# with open("files/valid_transactions.csv", "w", encoding="utf-8", newline="") as file:
#     writer = csv.DictWriter(file, fieldnames=valid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerow(valid_transactions)


# import csv
# valid_transactions = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     suma = 0
#     for row in reader:
#         if row["status"] == "failed":
#             try:
#                 suma += float(row["amount"])
#                 valid_transactions.append(row)
#             except ValueError:
#                 print(f"Error amount: {row["amount"]}")
#     print(suma)
# with open("files/valid_transactions.csv", "w", encoding="utf-8", newline="") as file:
#     writer = csv.DictWriter(file, fieldnames=valid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerow(valid_transactions)

# users_new = []
# with open('files/users.json', "r", encoding="utf-8") as file:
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
#                 "status": "regular"
#             })
# print(users_new)
# with open('files/user_updated.json', "w", encoding="utf-8") as file:
#     json.dump(users_new, file, indent=4)

# with open('files/user_updated.json', "r", encoding="utf-8") as file:
#     users = json.load(file)
# for user in users:
#     user += "balance" + 50
# with open('files/user_updated.json', "w", encoding="utf-8") as file:
#     json.dump(users_new, file, indent=4)

# filename = input("Enter file name: ")
# while True:
#     try:
#         with open(f"files/{filename}",'r', encoding="utf-8") as file:
#             print(file.readlines())
#     except FileNotFoundError:
#         print("File not found")
