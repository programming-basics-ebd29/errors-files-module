import csv
import json

# Ваш код для завдань нижче:
# import csv
# valid_transaction=[]
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     suma = 0
#     for row in reader:
#         if row["status"] == "success":
#             try:
#                 suma = suma + float(row["amount"])
#                 valid_transaction.append(row)
#             except ValueError:
#                 print(f"Unsupported value {row['amount']}")
#         else:
#
#     print(suma)
# with open("files/transactions.csv", "w", encoding="utf-8", newline='') as file:
#     writer = csv.DictWriter(file, fieldnames=valid_transaction[0].keys())
#     writer.writeheader()
#     writer.writerows(valid_transaction)


# users_new = []
# with open("files/users.json", "r", encoding="utf-8") as file:
#     users = json.load(file)
#     for user in users:
#         if user["balance"]>1000:
#             users_new.append({
#                 "id":user["id"],
#                 "balance":user["balance"],
#                 "status": "regular"
#             })
#     print(users_new)
#
# with open("files/users.json", "w", encoding="utf-8") as file:
#     users=json.load(file)
# for user in users_new:
#     users["balance"]+=50
# with open("files/balance_updated.json", "r", encoding="utf-8") as file:
#     json.dump(users_new, file, indent=4)



while True:
    filename = input("Enter the file to search:")
    try:
        with open(f"files/{filename}", "r", encoding='utf-8') as file:
            print(file.readlines())
    except FileNotFoundError:
        print("Not found")

