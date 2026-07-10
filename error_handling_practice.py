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
# statuses = {"Alice": "Active", "Bob": "Vacation"}
# try:
#     print(statuses["Charlie"])
# except KeyError:
#     print("Charlie is not in statuses")
#
# total = 0
# for t in raw_transactions:
#     try:
#         total = total + float(t)
#     except ValueError:
#         print(f"{t} is not an integer")
# print(total)

# surnames_clients = []
# for client in clients_names:
#     try:
#         last_name = client.split()[1]
#         surnames_clients.append(last_name)
#     except IndexError:
#         surnames_clients.append("Unknown")
# print(surnames_clients)
# import json
# avg_revenue = {}
# for r in departments_sales:
#     try:
#         avg= departments_sales[r]/departments_employees[r]
#         avg_revenue[r] = round(avg)
#     except ZeroDivisionError:
#         print(f"Department {r} is empty")
#         avg_revenue[r] = 0
# print(json.dumps(avg_revenue, indent=2))
# import json
# roi_campaigns = []
# for ad in ad_campaigns:
#     try:
#         roi = (ad["revenue"] - ad["cost"])/ad["cost"]
#         roi_campaigns.append(roi)
#     except ZeroDivisionError:
#         roi = 0
#         roi_campaigns.append(roi)
# print(json.dumps(roi_campaigns, indent=2))
import json
for c in complex_data:
    try:
        c["last name"] = c["client"].split(" ")[1]
    except IndexError:
        c["last name"] = "Unknown"
    try:
        c["amount"] = float(c["amount"])
    except ValueError:
        c["amount"] = 0
    finally:
        print(f"Опрацювання запису про клієнта {c['client']} завершено")
print(json.dumps(complex_data, indent=2))

