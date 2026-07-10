import json
# ==========================================
# ДАНІ ДЛЯ ПРАКТИКИ З ОБРОБКИ ПОМИЛОК
# ==========================================

# Для Live Coding 1
raw_transactions = [
    "1500", "200", "N/A", "450", "Cancel", "3000", "120.50", "ERROR", "800", "NULL", 
    "50.25", "999", "-", "2500", "10", "Empty", "350", "15.99", "Failed", "4200"
]
total=0
for i in raw_transactions:
    try:
        float_i=float(i)
    except ValueError:
        pass
    total+=float_i
print(f"Total: {total:.2f}")
# Для Guided Practice 1
clients_names = [
    "Alice Smith", "Bob", "Charlie Brown", "Diana", "Eve Adams", 
    "Frank", "Grace Kelly", "Hank", "Ivy Poison", "Jack", 
    "Karen Page", "Leo", "Mona Lisa", "Ned", "Olivia Pope",
    "Paul", "Quinn Fabray", "Rachel", "Steve Rogers", "Tony"
]
lastnames = []
for n in clients_names:
    try:
        last_name=n.split()[1]
        lastnames.append(last_name)
    except IndexError:
        pass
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
for r in departments_sales:
    try:
        avg=departments_sales[r]/departments_employees[r]
        avg_revenue[r]=round(avg,2)
    except ZeroDivisionError:
        print(f"Department {r} does not have employees.")
        avg_revenue[r]=0
print(json.dumps(avg_revenue))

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

for u in ad_campaigns:
    try:
        roi_camp=(u["revenue"]-u["cost"])/u["cost"]
    except ZeroDivisionError:
        roi_camp=0
    print(f"{u["campaign"]}: {roi_camp}")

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
        last_name1=d["client"].split()[1]
    except IndexError:
        print(f"Client {d['client']} is labubu")
        d["last_name1"]="Unknown"
    try:
        d["amount"]=float(d["amount"])
    except ValueError:
        d["amount"] = 0
        print(f"Client {d['client']} is poor af, he/she only has {d['amount']}")
    finally:
        print(f"Опрацювання запису про клієнта {d["client"]} завершено")
        print("-"*50)

print(json.dumps(complex_data, indent=3))

