# ==========================================
# ДАНІ ДЛЯ ПРАКТИКИ З ОБРОБКИ ПОМИЛОК
# ==========================================
import json
# Для Live Coding 1
raw_transactions = [
    "1500", "200", "N/A", "450", "Cancel", "3000", "120.50", "ERROR", "800", "NULL", 
    "50.25", "999", "-", "2500", "10", "Empty", "350", "15.99", "Failed", "4200"
]

# total =0
# for trans in raw_transactions:
#     try:
#         float_trans = float(trans)
#         total += float_trans
#     except ValueError:
#         print(f"Encountered invalid transaction")
# print(total)

# Для Guided Practice 1
clients_names = [
    "Alice Smith", "Bob", "Charlie Brown", "Diana", "Eve Adams", 
    "Frank", "Grace Kelly", "Hank", "Ivy Poison", "Jack", 
    "Karen Page", "Leo", "Mona Lisa", "Ned", "Olivia Pope",
    "Paul", "Quinn Fabray", "Rachel", "Steve Rogers", "Tony"
]
# last_names = []
# for client in clients_names:
#     try:
#         last_name = client.split()[1]
#         last_names.append(last_name)
#     except IndexError:
#         last_names.append("Unknown")
# print(last_names)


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

# avg_revenue = {}
#
# for dep in departments_sales:
#     try:
#         avg = departments_sales[dep] / departments_employees[dep]
#         avg_revenue[dep] = round(avg, 2)
#     except ZeroDivisionError:
#         print(f"Department {dep} has zero employees")
#         avg_revenue[dep] = 0
# print(json.dumps(avg_revenue, indent=4))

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
# campaign_roi = {}
# for campaign in ad_campaigns:
#     try:
#         roi = (campaign["revenue"] - campaign["cost"])/campaign["cost"]
#         campaign_roi[campaign["campaign"]] = round(roi, 2)
#     except ZeroDivisionError:
#         campaign_roi[campaign["campaign"]] = 0
#         print(f"Campaign {campaign["campaign"]} has zero cost")
# print(json.dumps(campaign_roi, indent=4))
#
#
# for campaign in ad_campaigns:
#     try:
#         roi = (campaign["revenue"] - campaign["cost"]) / campaign["cost"]
#     except ZeroDivisionError:
#         roi = 0
#     print(f"Campaign {campaign['campaign']}: {roi}")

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

for data in complex_data:
    try:
        last_name = data["client"].split()[1]
        data["last_name"] = last_name
    except IndexError:
        print(f"Client {data['client']} has no last name")
        data["last_name"] = "Unknown"
    try:
        data["amount"] = float(data["amount"])
    except ValueError:
        print(f"Amount {data['amount']} has bad amount: {data['amount']}")
        data["amount"] = 0
    finally:
        print(f"Опрацювання запису про клієнта {data['client']} завершено")

print(json.dumps(complex_data, indent=4))



