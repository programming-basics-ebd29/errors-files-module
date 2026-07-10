import csv
import json

# Ваш код для завдань нижче:
suma = 0
successful_ops = []
with open('files/transactions.csv', 'r', encoding='utf8') as file:
    reader = list(csv.DictReader(file))
    for row in reader:
        try:
            suma += float(row['amount'])
            successful_ops.append(row)
        except ValueError:
            continue
print(successful_ops)
with open('output_files/st.csv', 'w', newline="", encoding='utf8') as file:
    writer = csv.DictWriter(file, fieldnames=['id', 'amount', 'category', 'status'])
    writer.writeheader()
    writer.writerows(successful_ops)
    print(suma)

