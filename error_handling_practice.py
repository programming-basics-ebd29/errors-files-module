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
total = 0

# for t in raw_transactions:
#     try:
#         int_t=float(t)
#         total+=int_t
#     except ValueError:
#         print(f"Encountered invalid transaction")
# print(total)

# last_names=[]
# for n in clients_names:
#     try:
#         last_name=n.split()[1]
#         last_names.append(last_name)
#     except IndexError:
#         last_names.append("Unknown")
# print(last_names)
#
# average_revenue_depart={}
# for sales in departments_sales:
#     try:
#         avg=round(departments_sales[sales]/departments_employees[sales],2)
#         average_revenue_depart[sales]=avg
#     except ZeroDivisionError:
#         print(f"Department {sales} doesnt have employees")
#         average_revenue_depart[sales]=0
# print(average_revenue_depart)

# ROI_comp={}
# for i in ad_campaigns:
#     try:
#         ROI=(i["revenue"]-i["cost"])/i["cost"]
#         ROI_comp[i["campaign"]]=ROI
#     except ZeroDivisionError:
#         print("Division by 0")
#         ROI=0
#         ROI_comp[i["campaign"]]=0
# print(ROI_comp)

#
# for d in complex_data:
#     try:
# #         last_name = d["client"].split()[1]
# #         d["last_name"] = last_name
# #     except IndexError:
# #         print(f"Client {d['client']} no last name")
# #         d["last_name"] = "Unknown"
# #     try:
# #         d["amount"]=float(d["amount"])
# #     except ValueError:
# #         print(f"Client {d['client']} has bad amount {d['amount']}")
# #         d["amount"] = 0
# # print(json.dumps(complex_data, indent=2))
#
# suma=0
# succ=[]
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         try:
#             suma+=float(row["amount"])
#             succ.append(row)
#         except ValueError:
#             continue
# with open("output files/sf.csv", "w") as file:
#     writer =csv.DictWriter(file, fieldnames=['id', 'amount', 'category', 'status'])
#     writer.writeheader()
#     writer.writerows(succ)
# print(suma)
#
# unsucc=[]
# with open("files/transactions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         if row["status"] == "failed":
#             unsucc.append(row)
# with open("output files/unsucc.csv", "w") as file:
#     writer =csv.DictWriter(file, fieldnames=['id', 'amount', 'category', 'status'])
#     writer.writeheader()
#     writer.writerows(unsucc)

with open("files/users.json", "r") as file:
    users=json.load(file)
    for u in users:
        if u["balance"]>1000:
            u["status"]="VIP"
        else:
            u["status"]="Regular"
with open("output files/new_users.json", "w") as file:
    json.dump(users, file, indent=4)

    with open("output files/new_users.json", "r") as file:
        users = json.load(file)
        for u in users:
            u["balance"] += 50
    with open("output files/new_new_users.json", "w") as file:
        json.dump(users, file, indent=4)