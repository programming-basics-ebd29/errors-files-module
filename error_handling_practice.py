# ==========================================
# ДАНІ ДЛЯ ПРАКТИКИ З ОБРОБКИ ПОМИЛОК
# ==========================================
import json
from xmlrpc import client

# Для Live Coding 1
raw_transactions = [
    "1500", "200", "N/A", "450", "Cancel", "3000", "120.50", "ERROR", "800", "NULL", 
    "50.25", "999", "-", "2500", "10", "Empty", "350", "15.99", "Failed", "4200"
]

total = 0
for transaction in raw_transactions:
    try:
        transaction=float(transaction)
        total = total + transaction
    except ValueError:
        print(f"Invalid transaction {transaction}")
print(total)


# Для Guided Practice 1
clients_names = [
    "Alice Smith", "Bob", "Charlie Brown", "Diana", "Eve Adams", 
    "Frank", "Grace Kelly", "Hank", "Ivy Poison", "Jack", 
    "Karen Page", "Leo", "Mona Lisa", "Ned", "Olivia Pope",
    "Paul", "Quinn Fabray", "Rachel", "Steve Rogers", "Tony"
]

lastnames = []
for a in clients_names:
    try:
        last_name = a.split()[1]
        lastnames.append(last_name)
    except IndexError:
        lastnames.append("Unknown")
print(lastnames)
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

avg_revenue={}
for a in departments_sales:
    try:
        avg=departments_sales[a]/departments_employees[a]
        avg_revenue[a]=round(avg, 1)
    except ZeroDivisionError:
        avg_revenue[a] = 'Zero employees'
print(json.dumps(avg_revenue, indent=4))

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
Roi={}
for a in ad_campaigns:
    try:
        Roi[a["campaign"]]=(a["revenue"]-a["cost"])/a["cost"]
    except ZeroDivisionError:
        Roi[a["campaign"]]="Zero costs"
print(json.dumps(Roi, indent=4))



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
clean_data={}
for a in complex_data:
    try:
        a["client"].split()[1]
    except IndexError:
        a["client"]=a["client"].split()[0] + " " + "Unknown"
    try:
        a["amount"]=float(a["amount"])
    except ValueError:
        a["amount"]="N/A"
    finally:
        print(f"Client {a['client']} was audited")
print(json.dumps(complex_data, indent=4))

# Ваш код для завдань нижче:
