import csv
import json

# Ваш код для завдань нижче:
# import csv
#
# data = [{"name": "Apple", "price": 10}, {"name": "Banana", "price": 5}]
# columns = ["name", "price"]
#
# with open("output.csv", "w", encoding="utf-8", newline="") as file:
#     writer = csv.DictWriter(file, fieldnames=columns)
#     writer.writeheader() # Обов'язково записуємо заголовки колонок
#     writer.writerows(data) # Записуємо всі рядки даних
# suma=0
# succ=[]
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         try:
#             suma+=float(row["amount"])
#             succ.append(row)
#         except ValueError:
#             continue
# with open("output files/sf.csv", "w") as file:
#     writer =csv.DictWriter(file, fieldnames=['id', 'amount', 'category', 'status'])
#     writer.writeheader()
#     writer.writerows(succ)
# print(suma)
# unsucc=[]
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         if row["status"] == "failed":
#             unsucc.append(row)
# with open("output files/unsucc.csv", "w", newline="") as file:
#     writer =csv.DictWriter(file, fieldnames=['id', 'amount', 'category', 'status'])
#     writer.writeheader()
#     writer.writerows(unsucc)
