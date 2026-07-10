# ==========================================
# ДАНІ ДЛЯ ПРАКТИКИ З ОБРОБКИ ПОМИЛОК
# ==========================================
import json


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


# statuses = {"Alice": "Active", "Bob": "Vacation"}
#
# try:
#     print(statuses["Charlie"])
#
# except KeyError:
#     print("User not found")

#
# raw_transactions = [
#     "1500", "200", "N/A", "450", "Cancel", "3000", "120.50", "ERROR", "800", "NULL",
#     "50.25", "999", "-", "2500", "10", "Empty", "350", "15.99", "Failed", "4200"
# ]

# total = 0
# for t in raw_transactions:
#     try:
#         int_t= float(t)
#         total += int_t
#     except ValueError:
#         print(f"Error: Invalid input ")
# print(total)

# clients_names = [
#     "Alice Smith", "Bob", "Charlie Brown", "Diana", "Eve Adams",
#     "Frank", "Grace Kelly", "Hank", "Ivy Poison", "Jack",
#     "Karen Page", "Leo", "Mona Lisa", "Ned", "Olivia Pope",
#     "Paul", "Quinn Fabray", "Rachel", "Steve Rogers", "Tony"
# ]
#
#
# lastnames = []
# for name in clients_names:
#     try:
#         last_name = name.split()[1]
#         lastnames.append(last_name)
#     except IndexError:
#         lastnames.append("Unknown")
# print(lastnames)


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

# revenue_avg = {}
#
# for r in departments_sales:
#     try:
#       avg = departments_sales[r] / departments_employees[r]
#       revenue_avg[r] = avg
#     except ZeroDivisionError:
#       print(f"Error: {r} has no employees")
#
#     revenue_avg[r] = 0
# print(revenue_avg)

import json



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

import json
#
#
#
# for c in ad_campaigns:
#     try:
#         roi = (c["revenue"] - c["cost"]) / c["cost"]
#     except ZeroDivisionError:
#         roi = 0
#
#     c["roi"] = roi
# print(json.dumps(ad_campaigns, indent=4))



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


#
# for d in complex_data:
#     try:
#         last_name = d["client"].split()[1]
#         d["last_name"] = last_name
#
#     except IndexError:
#             print(f"client {d['client']} has no last name")
#             d["last_name"] = "Unknown"
#     try:
#         d["amount"] = float(d["amount"])
#     except ValueError:
#         print(f"Client {d['client']} has invalid amount")
#         d["amount"] = 0
#
# print(json.dumps(complex_data, indent=4))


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


#
# for d in complex_data:
#     try:
#         last_name = d["client"].split()[1]
#         d["last_name"] = last_name
#
#     except IndexError:
#             print(f"client {d['client']} has no last name")
#             d["last_name"] = "Unknown"
#     try:
#         d["amount"] = float(d["amount"])
#     except ValueError:
#         print(f"Client {d['client']} has invalid amount")
#         d["amount"] = 0
#     finally:
#         print("-"*50)
#         print(f"Опрацювання запису про клієнтів {d['client']} завершено")
#
# print(json.dumps(complex_data, indent=4))










