# import csv
# import json
# suma = 0
# succ = []
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         try:
#             suma += float(row["amount"])
#             succ.append(row)
#         except ValueError:
#             continue
# with open("outputfiles/st.csv", "w") as file:
#     writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
#     writer.writeheader()
#     writer.writerows(succ)

# print(f"Total is: {suma}$")

import json
with open("files/users.json", "r", encoding="utf-8") as file:
    users = json.load(file)
    for u in users:
        if u["balance"]>1000:
            u["status"]= "VIP"
        else:
            u["status"]= "regular"

with open("outputfiles/new.user.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4)

with open("outputfiles/new.user.json", "w", encoding="utf-8") as file:
    user = json.load(file)
    for u in user:
        u["balance"] += 50

with open("outputfiles/new.new.user.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4)
