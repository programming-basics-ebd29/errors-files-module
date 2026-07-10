import csv
import json

# Ваш код для завдань нижче:
# suma=0
# succ=[]
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         try:
#             suma+=float(row["amount"])
#             succ.append(row)
#         except ValueError:
#             print("Bad Transaction -",row["id"])
#             continue
# with open("Output Files/ss-trans.csv","w",newline="") as file:
#     write=csv.DictWriter(file,fieldnames=["id","amount","category","status"])
#     write.writeheader()
#     write.writerows(succ)
# print(suma)

fail=[]
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["status"] == "failed":
            fail.append(row)
with open("Output Files/ff-trans.csv","w",newline="") as file:
    write=csv.DictWriter(file,fieldnames=["id","amount","category","status"])
    write.writeheader()
    write.writerows(fail)