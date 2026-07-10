import csv
import json

# Ваш код для завдань нижче:
# suma = 0
# valid_transactions = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         if row['status'] == "success":
#             try:
#                 suma+= float(row["amount"])
#                 valid_transactions.append(row)
#             except ValueError:
#                 pass
# print(valid_transactions)
#
# with open("files/valid_transactions.csv", "w", encoding="utf-8", newline="") as file:
#     writer = csv.DictWriter(file, fieldnames=valid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(valid_transactions)
# failed_transactions = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         if row['status'] == "failed":
#             try:
#               failed_transactions.append(row)
#             except ValueError:
#                 pass
# with open("files/failed_transactions.csv", "w", encoding="utf-8", newline="") as file:
#     writer = csv.DictWriter(file, fieldnames=failed_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(failed_transactions)

# users_new = []
# with open("files/users.json","r", encoding="utf-8") as file:
#     users = json.load(file)
#     for user in users:
#         if user["balance"] > 1000:
#             user["status"] = "VIP"
#         else:
#             user["status"] = "Regular"
#         users_new.append(user)
# with open("files/users_new.json","w", encoding="utf-8") as file:
#     json.dump(users_new, file, indent=4)
# users_updated = []
# with open("files/users_new.json","r", encoding="utf-8") as file:
#     users = json.load(file)
#     for user in users:
#         user["balance"] +=50
#         users_updated.append(user)
# with open("files/users_updated.json","w", encoding="utf-8") as file:
#     json.dump(users_updated, file, indent=4)

while True:
    filename = input("Enter the file name: ")
    try:
        with open(f"'iles/{filename}", "r", encoding="utf-8") as file:
            print(file.readlines())
    except FileNotFoundError:
        print("File not found")