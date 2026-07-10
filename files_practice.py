import csv
import json
suma = 0
succ = []
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            suma += float(row["amount"])
            succ.append(row)
        except ValueError:
            continue
with open("outputfiles/st.csv", "w") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
    writer.writeheader()
    writer.writerows(succ)

print(f"Total is: {suma}$")

