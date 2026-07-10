import csv

failed = []
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["status"] == "failed":
            failed.append(row)


with open("output_files/failed.transactions.csv", "w") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "amount", "category", "status"])
    writer.writeheader()
    writer.writerows(failed)
