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

failed_ops = []
with open('files/transactions.csv', 'r', encoding='utf8') as file:
    reader = list(csv.DictReader(file))
    failed_ops = [row for row in reader if row['status'] == 'failed']
print(failed_ops)
with open('output_files/st(fail).csv', 'w', newline="", encoding='utf8') as file:
    writer = csv.DictWriter(file, fieldnames=['id', 'amount', 'category', 'status'])
    writer.writeheader()
    writer.writerows(failed_ops)


with open("files/users.json", 'r', encoding='utf8') as file_users:
    data = json.load(file_users)
    for user in data:
        if user['balance'] > 1000:
            user['status'] = 'VIP'
        else:
            user['status'] = 'regular'

with open("output_files/new_users.json", 'w', encoding='utf8') as file_new_users:
    json.dump(data, file_new_users, indent=4)

with open('output_files/new_users.json', 'r', encoding='utf8') as file_new_users:
    data = json.load(file_new_users)
    for user in data:
        user['balance'] += 2000
    print(user)
with open("output_files/users_prem.json", 'w', encoding='utf8') as prem_file_users:

    json.dump(data, prem_file_users, indent=4)
