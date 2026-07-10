# ==========================================
# ДАНІ ДЛЯ ПРАКТИКИ З ОБРОБКИ ПОМИЛОК
# ==========================================
import json
from math import trunc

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

# statuses = {"Alice": "Active", "Bob": "Vacation"}
# try:
#     print(statuses["Charlie"])
# except KeyError:
#     print("Not found")

# total=0
# for t in raw_transactions:
#     try:
#         float_t=float(t)
#         total+=float_t
#     except ValueError:
#         print("Invalid transaction", t)
# print(total)

# last_names=[]
# for name in clients_names:
#     try:
#         ln=name.split()
#         last_names.append(ln[1])
#     except IndexError:
#         last_names.append("Unknown")
# print(last_names)

# revenues = [1000, 2000, "500", 3000]
# total = 0
#
# for rev in revenues:
#     try:
#         total += int(rev)
#     except:
#         print(f"ERROR: invalid value {rev}")
#
# print("Загальний дохід:", total)
#
#
# total_revenue = 50000
# clients_count = 0
#
# try:
#     average = total_revenue / clients_count
#     print("Середній дохід:", average)
# except Exception as e:
#     print("ERROR:", e)

# avg_rev={}
#
# for dep in departments_sales:
#     try:
#         avg = departments_sales[dep]/departments_employees[dep]
#         avg_rev[dep]=round(avg,2)
#     except ZeroDivisionError:
#         print(f"Department {dep} does not have eployees")
# print("Average revenue by department: ",json.dumps(avg_rev,indent=2))

# ad_roi={}
# for ad in ad_campaigns:
#     try:
#         rev=ad["revenue"]
#         cost=ad["cost"]
#         roi=(rev-cost)/cost
#         ad_roi[ad["campaign"]]=roi
#     except ZeroDivisionError:
#         print("Zero costs for the ad", ad)
# print("The ROI for each advertisement:",ad_roi)
#

for c in complex_data:
    try:
        ln=c["client"].split()
        c["Last_Name"]=ln[1]
    except Exception as e:
        print("Unknown Last Name in", c)
        c["Last_Name"]="Unknown"
    try:
        int_amount=int(c["amount"])
        c["amount"]=int_amount
    except Exception as e:
        print("Unknown Amount in", c)
        c["amount"]="Unknown"
print(complex_data)

for c in complex_data:
    try:
        ln=c["client"].split()
        c["Last_Name"]=ln[1]
    except Exception as e:
        print("Unknown Last Name in", c)
        c["Last_Name"]="Unknown"
    try:
        int_amount=int(c["amount"])
        c["amount"]=int_amount
    except Exception as ee:
        print("Unknown Amount in", c)
        c["amount"]="Unknown"
    finally:
        print(f"Опрацювання запису про клієнта {c['client']} завершено")

print(complex_data)