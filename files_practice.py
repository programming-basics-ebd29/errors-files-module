import csv
import json

# Ваш код для завдань нижче:
suma=0
succ=[]
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            suma += float(row["amount"])
            succ.append(row)
        except ValueError :
            continue
print(succ)
with open("output files/st.csv", "w") as file:
    writter = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status" ])
    writter.writeheader()
    writter.writerows(succ)