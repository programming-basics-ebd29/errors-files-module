import csv

total = 0
successful = []
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            total += float(row["amount"])
            successful.append(row)
        except ValueError:
            continue

with open("output_files/successful.transactions.csv", "w") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
    writer.writeheader()
    writer.writerows(successful)

print(f"Total successful transactions: {total}")