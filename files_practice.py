import csv
import json

# Ваш код для завдань нижче:

# valid_transactions = []
# failed_transactions = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     suma = 0
#     for row in reader:
#         if row["status"] == "success":
#             try:
#                 suma += float(row["amount"])
#                 valid_transactions.append(row)
#             except ValueError:
#                 print(f"Unsupported valeu {row['amount']}")
#         else:
#             try:
#                 failed_transactions.append(row)
#             except ValueError:
#                 print(f"Unsupported valeu {row['amount']}")
#
#     print(suma)
#     print(valid_transactions)
#
# with open ("files/valid_transactions.csv", "w", encoding="utf-8") as file:
#     writer = csv.DictWriter(file, fieldnames = valid_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(valid_transactions)
# with open ("files/failed_transactions.csv", "w", encoding="utf-8") as file:
#     writer = csv.DictWriter(file, fieldnames = failed_transactions[0].keys())
#     writer.writeheader()
#     writer.writerows(failed_transactions)


# users_new = []
# with open ("files/users.json", "r", encoding="utf-8") as file:
#     users = json.load(file)
#     for user in users:
#         if user["balance"] > 1000:
#             users_new.append({
#                 "id" : user["id"],
#                 "balance" : user["balance"],
#                 "status" : "VIP",
#             })
#         else:
#             users_new.append({
#                 "id": user["id"],
#                 "balance": user["balance"],
#                 "status": "regular",
#             })
#     print(users_new)
#
# with open ("files/users_updated.json", "w", encoding="utf-8") as file:
#     json.dump(users_new, file, indent=4)
#
# users_gift =[]
# with open ("files/users.json", "r", encoding="utf-8") as file:
#     users = json.load(file)
#     for user in users:
#         user["balance"] = user["balance"] + 50
#         users_gift.append({"id" : user["id"],
#             "balance" : user["balance"],
#             "status" : "VIP",
#         })
# with open ("files/users_gift.json", "w", encoding="utf-8") as file:
#     json.dump(users_gift, file, indent=4)


filename = input("Enter file name to search: ")
while True:
    try:
        with open (f"files/{filename}", 'r') as file:
            print(file.readlines())
    except FileNotFoundError:
        print("Nema")
        break
