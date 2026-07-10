# ==========================================
# ДАНІ ДЛЯ ПРАКТИКИ З ОБРОБКИ ПОМИЛОК
# ==========================================
import json
# Для Live Coding 1
raw_transactions = [
    "1500", "200", "N/A", "450", "Cancel", "3000", "120.50", "ERROR", "800", "NULL", 
    "50.25", "999", "-", "2500", "10", "Empty", "350", "15.99", "Failed", "4200"
]
total = 0
for t in raw_transactions:
    try:
        int_t = float(t)
        total += int_t
    except ValueError:
        print(f"Encountered an invalid transaction")
print(total)

# Для Guided Practice 1
clients_names = [
    "Alice Smith", "Bob", "Charlie Brown", "Diana", "Eve Adams", 
    "Frank", "Grace Kelly", "Hank", "Ivy Poison", "Jack", 
    "Karen Page", "Leo", "Mona Lisa", "Ned", "Olivia Pope",
    "Paul", "Quinn Fabray", "Rachel", "Steve Rogers", "Tony"
]
surname = []
for i in clients_names:
    try:
        last_name = i.split()[1]
        surname.append(last_name)
    except IndexError:
        surname.append("Unknown")
print(surname)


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
avg_revenue = {}
for r in departments_sales:
    try:
        avg = departments_sales[r] / departments_employees[r]
        avg_revenue[r] = round(avg, 2)
    except ZeroDivisionError:
        print(f"Department {r} is empty")
        avg_revenue[r] = 0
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
roi_list = []
for add in ad_campaigns:
    revenue = add["revenue"]
    cost = add["cost"]
    try:
        roi = (revenue-cost)/cost
    except ZeroDivisionError:
        roi = 0
    roi_list.append({"campaign": add["campaign"], "roi": roi})
    for r in roi_list:
        print(f"{r["campaign"]}, {r["roi"]}")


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
for d in complex_data:
    try:
        last_name = d["client"].split()[1]
        d["last name"] = last_name
    except IndexError:
        print(f"Client {d['client']} no last name")
        d["last name"] = "Unknown"
    try:
        d["amount"] = float(d["amount"])
    except ValueError:
        print(f"Client {d['client']} has bad amount: {d['amount']}")
        d["amount"] = 0
    finally:
        print("-"*50)
        print(f"Опрацювання запису про клієнта {d['client']} завершено")

# Ваш код для завдань нижче:
statuses = {"Alice": "Active", "Bob": "Vacation"}
try:
    print(statuses["Charlie"])
except KeyError:
    print("Charlie is not in statuses")

revenues = [1000, 2000, "N/A", 3000]
total = 0

for rev in revenues:
    try:
        total += int(rev)
    except:
        print("Encountered an invalid revenue")

print("Загальний дохід:", total)

