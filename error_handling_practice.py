# ==========================================
# ДАНІ ДЛЯ ПРАКТИКИ З ОБРОБКИ ПОМИЛОК
# ==========================================

# Для Live Coding 1
raw_transactions = [
    "1500", "200", "N/A", "450", "Cancel", "3000", "120.50", "ERROR", "800", "NULL", 
    "50.25", "999", "-", "2500", "10", "Empty", "350", "15.99", "Failed", "4200"
]

# Для Guided Practice 1
clients_names = [
    "Alice Smith", "Bob", "Charlie Brown", "Diana", "Eve Adams", 
    "Frank", "Grace Kelly", "Hank", "Ivy Poison", "Jack", 
    "Karen Page", "Leo", "Mona Lisa", "Ned", "Olivia Pope",
    "Paul", "Quinn Fabray", "Rachel", "Steve Rogers", "Tony"
]

# Для Live Coding 2
departments_sales = {
    "Tech": 150000,
    "Marketing": 0,
    "Sales": 450000,
    "HR": 0,
    "Finance": 120000,
    "Legal": 0,
    "Operations": 85000,
    "Customer Support": 25000
}
departments_employees = {
    "Tech": 15,
    "Marketing": 0,
    "Sales": 30,
    "HR": 0,
    "Finance": 8,
    "Legal": 0,
    "Operations": 12,
    "Customer Support": 5
}

# Для Guided Practice 2
ad_campaigns = [
    {"campaign": "Summer Sale", "revenue": 50000, "cost": 10000},
    {"campaign": "Free Promo", "revenue": 2000, "cost": 0},
    {"campaign": "Winter Fest", "revenue": 100000, "cost": 25000},
    {"campaign": "Organic Social", "revenue": 15000, "cost": 0},
    {"campaign": "Email Blast", "revenue": 30000, "cost": 5000},
    {"campaign": "Word of Mouth", "revenue": 8000, "cost": 0},
    {"campaign": "Google Ads", "revenue": 75000, "cost": 20000},
    {"campaign": "Partnership", "revenue": 5000, "cost": 0}
]

# Для Live Coding 3 та Guided Practice 3
complex_data = [
    {"client": "Alice Smith", "amount": "1200"},
    {"client": "Bob", "amount": "400"},
    {"client": "Charlie Brown", "amount": "N/A"},
    {"client": "Diana Prince", "amount": "5500"},
    {"client": "Eve", "amount": "Error"},
    {"client": "Frank Castle", "amount": "800"},
    {"client": "Grace", "amount": "150.50"},
    {"client": "Hank Pym", "amount": "-"},
    {"client": "Ivy", "amount": "3000"},
    {"client": "Jack Reacher", "amount": "NULL"}
]

# Ваш код для завдань нижче:

# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))

# try:
#     a = int(input("Enter the first number: "))
#     b = int(input("Enter the second number: "))
#     print(a / b)
# except ZeroDivisionError:
#     print("Ти що не можна ділить на нуль")
# except ValueError:
#     print("Числа а не букви")
# finally:
#     print("Дякуємо, що скористалися нашим калькулятором!")

# divided = a / b
# print(divided)

# #warmup
# statuses = {"Alice": "Active", "Bob": "Vacation"}
# # print(statuses.get("Charlie", "Not found"))
#
# try:
#     print(statuses["Charlie"])
# except KeyError:
#     print("Not found")

# #livecoding
# raw_transactions = [
#     "1500", "200", "N/A", "450", "Cancel", "3000", "120.50", "ERROR", "800", "NULL",
#     "50.25", "999", "-", "2500", "10", "Empty", "350", "15.99", "Failed", "4200"
# ]
# suma = 0
# for transaction in raw_transactions:
#     try:
#          transaction = float(transaction)
#          suma += transaction
#     except ValueError:
#         print(f"Skipped transaction {transaction}")
#
# print(f"Suma is {suma}")

# #guidedpractise1
# clients_names = [
#     "Alice Smith", "Bob", "Charlie Brown", "Diana", "Eve Adams",
#     "Frank", "Grace Kelly", "Hank", "Ivy Poison", "Jack",
#     "Karen Page", "Leo", "Mona Lisa", "Ned", "Olivia Pope",
#     "Paul", "Quinn Fabray", "Rachel", "Steve Rogers", "Tony"
# ]
# surnames = []
# for client in clients_names:
#     try:
#         surnames.append(client.split(" ")[1])
#     except IndexError:
#         surnames.append("unknown")
# print(surnames)

# #livecoding2
# departments_sales = {
#     "Tech": 150000,
#     "Marketing": 0,
#     "Sales": 450000,
#     "HR": 0,
#     "Finance": 120000,
#     "Legal": 0,
#     "Operations": 85000,
#     "Customer Support": 25000
# }
# departments_employees = {
#     "Tech": 15,
#     "Marketing": 0,
#     "Sales": 30,
#     "HR": 0,
#     "Finance": 8,
#     "Legal": 0,
#     "Operations": 12,
#     "Customer Support": 5
# }
# department_average_salary = {}
# for key in departments_sales:
#     try:
#         avg_rev = departments_sales[key] / departments_employees[key]
#         department_average_salary[key] = avg_rev
#         print(f"Average in {key} : {avg_rev}")
#     except ZeroDivisionError:
#         print(f"Department {key} does not have employees")
#         department_average_salary[key] = 0
#
# print(department_average_salary)

#guidedpractise2


# ad_campaigns = [
#     {"campaign": "Summer Sale", "revenue": 50000, "cost": 10000},
#     {"campaign": "Free Promo", "revenue": 2000, "cost": 0},
#     {"campaign": "Winter Fest", "revenue": 100000, "cost": 25000},
#     {"campaign": "Organic Social", "revenue": 15000, "cost": 0},
#     {"campaign": "Email Blast", "revenue": 30000, "cost": 5000},
#     {"campaign": "Word of Mouth", "revenue": 8000, "cost": 0},
#     {"campaign": "Google Ads", "revenue": 75000, "cost": 20000},
#     {"campaign": "Partnership", "revenue": 5000, "cost": 0}
# ]
# roi = []
# for key in ad_campaigns:
#     try:
#        roi_result = (key["revenue"] - key["cost"]) / key["cost"]
#     except ZeroDivisionError:
#         roi_result = 0
#     roi.append(roi_result)
#     print(f"{key['campaign']}: ROI = {roi_result}")

#livecoding and guided practise 3
complex_data = [
    {"client": "Alice Smith", "amount": "1200"},
    {"client": "Bob", "amount": "400"},
    {"client": "Charlie Brown", "amount": "N/A"},
    {"client": "Diana Prince", "amount": "5500"},
    {"client": "Eve", "amount": "Error"},
    {"client": "Frank Castle", "amount": "800"},
    {"client": "Grace", "amount": "150.50"},
    {"client": "Hank Pym", "amount": "-"},
    {"client": "Ivy", "amount": "3000"},
    {"client": "Jack Reacher", "amount": "NULL"}
]
simple_data = {}
for client in complex_data:
    try:
        surname = client["client"].split()[1]
        transaction = int(client["amount"])
        simple_data[surname] = transaction
    except IndexError:
        print(f"Skipping {client['client']} because it has no surname")
    except ValueError:
        print(f"Skipping {client['client']} because it is broken")
    except Exception as e:
        print(f"Unknown Error: {e}")
    finally:
        print("Опрацювання запису про клієнта завершено")
print(simple_data)




