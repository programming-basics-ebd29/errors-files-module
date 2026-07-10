# ==========================================
# ДАНІ ДЛЯ ПРАКТИКИ З ОБРОБКИ ПОМИЛОК
# ==========================================
import json

# Для Live Coding 1
raw_transactions = [
    "1500", "200", "N/A", "450", "Cancel", "3000", "120.50", "ERROR", "800", "NULL", 
    "50.25", "999", "-", "2500", "10", "Empty", "350", "15.99", "Failed", "4200"
]
#total = 0
#for t in raw_transactions:
 #   try:
  #      int_t = float(t)
   #     total += int_t
    #except ValueError:
     #   print("хаХАХАХАХАХАХХА німа цифєрок, валюерор бозо")#
#numbers = [t for t in raw_transactions if t.isnumeric()]
#for t in numbers:
#    int_t = float(t)
#    total += int_t
#print(f'{total:.2f}')

# Для Guided Practice 1
clients_names = [
    "Alice Smith", "Bob", "Charlie Brown", "Diana", "Eve Adams", 
    "Frank", "Grace Kelly", "Hank", "Ivy Poison", "Jack", 
    "Karen Page", "Leo", "Mona Lisa", "Ned", "Olivia Pope",
    "Paul", "Quinn Fabray", "Rachel", "Steve Rogers", "Tony"
]
lastnames = []
for name in clients_names:
    name.split(' ')
    try:
        last_name = name.split(' ')[1]
        lastnames.append(last_name)
    except IndexError:
        lastnames.append("Unknown")
#print(lastnames)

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
average_revenue = {}
for i in departments_sales:
    try:
        avg = departments_sales[i] / departments_employees[i]
        average_revenue[i] = avg
    except ZeroDivisionError:
        print(f"Encountered an error {i}, ZERO WORKERS")
        average_revenue[i] = 0
#print(json.dumps(average_revenue, indent=4))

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
ROI = {}
#for campaign in ad_campaigns:
   # try:
    #    campaign["ROI"] = (campaign["revenue"] - campaign["cost"]) / campaign["cost"]
    #    ROI[campaign["campaign"]] = campaign["ROI"]
    #    ad_campaigns.append(campaign["ROI"])
   # except ZeroDivisionError:
    #    campaign["ROI"] = 0
#print(json.dumps(ROI, indent=4))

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

for i in complex_data:
    try:
        last_name = i["client"].split(' ')[1]
        i["lastname"] = last_name
    except IndexError:
        print(f'Client {i["client"]} Encountered an error: no last name found')
        i["lastname"] = 'Unknown'
    try:
        i['amount'] = float(i['amount'])
    except ValueError:
        print(f'Client {i["client"]} Encountered an error: no amount found')
        i['amount'] = 0
print(json.dumps(complex_data, indent=4))

# Ваш код для завдань нижче:
#WarmUp1
statuses = {"Alice": "Active", "Bob": "Vacation"}
try:
    print(statuses["Charlie"])
except KeyError:
    print('ХІХІХІХ хахахахха німа Чарлі, всьо')
revenues = [1000, 2000, "N/A", 3000]
total = 0

for rev in revenues:
    try:
        total += int(rev)
    except:
        print(f"ENcountered an error {rev}")

print("Загальний дохід:", total)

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
for i in complex_data:
    try:
        last_name = i["client"].split(' ')[1]
        i["lastname"] = last_name
    except IndexError:

        i["lastname"] = 'Unknown'
    try:
        i['amount'] = float(i['amount'])
    except ValueError:

        i['amount'] = 0
    finally:
        print(f'Опрацювання запису про клієнта {i} завершено')
