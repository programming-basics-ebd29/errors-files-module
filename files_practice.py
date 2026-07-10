import csv
import json
sum=0
succ=[]
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["status"]=="success":
            try:
                float(row["amount"])
                sum+=float(row["amount"])
                succ.append(row)
            except ValueError:
                continue
with open("output/succ_transaction.output.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
    writer.writeheader()
    writer.writerows(succ)
print(sum)


failed=[]
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["status"]=="failed":
            failed.append(row)


with open("output/failed_transaction.output.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
    writer.writeheader()
    writer.writerows(failed)


new_list=[]
with open("files/users.json", "r", encoding="utf-8") as file:
    for a in json.load(file):
        if a["balance"]>=1000:
            a["status"]="VIP"
            new_list.append(a)
        else:
            a["status"] = "regular"
            new_list.append(a)
with open("output/output_1.json", "w", encoding="utf-8") as file:
    json.dump(new_list, file, indent=4)


new1_list=[]
with open("files/users.json", "r", encoding="utf-8") as file:
    for a in json.load(file):
        a["balance"]=float(a["balance"])+50
        new1_list.append(a)
with open("output/output_2.json", "w", encoding="utf-8") as file:
    json.dump(new1_list, file, indent=4)

