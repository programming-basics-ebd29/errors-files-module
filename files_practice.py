import csv
import json

# Ваш код для завдань нижче:
# import csv
#
# # with open("files/clients.csv", "r", encoding="utf-8") as file:
# #     reader = csv.DictReader(file)
# #     for row in reader:
# #         print(row["name"], row["email"]) # Доступ до колонок за назвою
#
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     suma = 0
#     valid_transactions = []
#     for row in reader:
#         if row["status"]=="success":
#             try:
#                 suma+=float(row["amount"])
#                 valid_transactions.append(row)
#             except ValueError:
#                 pass
#     print(suma)
#
# with open("files/valid_transactions.csv", "w", encoding="utf-8", newline = "") as file:
#     writer = csv.DictWriter(file, fieldnames=valid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(valid_transactions)
#
# with open("files/transactions.csv", "r", encoding="utf-8") as f:
#     reader = csv.DictReader(f)
#     invalid_transactions = [row for row in reader if row["status"]=="failed"]
# with open("files/invalid_transactions.csv", "w", encoding="utf-8", newline = "") as f:
#     writer = csv.DictWriter(f, fieldnames=invalid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(invalid_transactions)
#
# users_new = []
# with open("files/users.json", "r", encoding = "utf-8") as file:
#     users = json.load(file)
#     for user in users:
#         if user["balance"]>1000:
#             user["status"]="VIP"
#         else: user["status"]="Regular"
#         users_new.append(user)
# with open("files/users_upd.json", "w", encoding = "utf-8") as f:
#     json.dump(users_new, f, indent = 4)

# with open("files/users_upd.json", "r", encoding = "utf-8") as f:
#     users = json.load(f)
#     new = []
#     for user in users:
#         user["balance"]=user["balance"]+50
#         new.append(user)
# with open("files/users_upd.json", "w", encoding = "utf-8") as f:
#     json.dump(new, f, indent = 4)


while True:
    filename = input("Enter file name: ")
    try:
        with open(f"files/{filename}", 'r', encoding = "utf-8") as file:
            print(file.readlines())
    except FileNotFoundError:
        print("File not found")