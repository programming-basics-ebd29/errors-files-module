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
statuses = {"Alice": "Active", "Bob": "Vacation"}
try:
    print(statuses["Charlie"])
except KeyError:
    print("Charlie is not in statuses")
#live coding 1
total=0
for t in raw_transactions:
    try:
        float_t=float(t)
        total+=float_t
    except ValueError:
        print(f"Encountered an invalid transaction: {t}")
print(total)

#guided practice 1
last_names=[]
for n in clients_names:
    try:
        last_names.append(n.split()[1])
    except IndexError:
        last_names.append("Unknown")
print(*last_names)

#live coding 2
avg_revenue={}
for r in departments_sales:
    try:
        avg = departments_sales[r]/departments_employees[r]
        avg_revenue[r]=round(avg,2)
    except ZeroDivisionError:
        print(f"Department {r} has zero sales")
print(avg_revenue)

#guided practice 2
ROIs={}
for ad in ad_campaigns:
    try:
        roi=(ad["revenue"]-ad["cost"])/ad["cost"]
        ROIs[ad["campaign"]]=roi
    except ZeroDivisionError:
        ROIs[ad["campaign"]]=0
print(ROIs)

#live coding 3
for d in complex_data:
    try:
        ln=d["client"].split()[1]
        d["last name"]=ln
    except IndexError:
        print(f"Client {d['client']} has no last name")
        d["last name"]="Unknown"
    try:
        am=float(d["amount"])
        d["amount"]=am
    except ValueError:
        print(f"Amount {d['amount']} has no amount")
        d["amount"]=0
    print(f"Опрацювання запису про клієнта {d['client']}  завершено")
print(complex_data)

#guided practice 3





