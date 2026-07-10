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
# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# try:
#     a = int(input("Enter the first number: "))
#     b = int(input("Enter the second number: "))
#     print(a/b)
# except ValueError:
#     print("Please enter a number")
# except ZeroDivisionError:
#     print("Division by zero")
# finally:
#     print("thanks for using this program")

# statuses = {"Alice": "Active", "Bob": "Vacation"}
# try:
#     print(statuses["Charlie"])
# except KeyError:
#     print("undefined")
# sum = 0
# for transaction in raw_transactions:
#     try:
#         transaction = int(transaction)
#         sum+=transaction
#     except ValueError:
#         print("Error")
# print(sum)

# last_names =[]
# for name in clients_names:
#     try:
#         name = name.split()
#         last_names.append(name[1])
#     except IndexError:
#         last_names.append("Unknown")
# print(last_names)
department_avg_salary = {}
# for key in departments_sales:
#     try:
#         avg_sales = departments_sales[key]/departments_employees[key]
#         department_avg_salary[key] = avg_sales
#         print(f"average sales in {key}: {avg_sales}")
#     except ZeroDivisionError:
#         print(f"average sales in {key}: 0")
#         department_avg_salary[key] = 0
# print(department_avg_salary)

# roi_ad = {}
# for ad in ad_campaigns:
#     try:
#         roi =(ad["revenue"]-ad["cost"])/ad["cost"]
#         roi_ad[ad["campaign"]] = roi
#     except ZeroDivisionError:
#         roi = 0
#         roi_ad[ad["campaign"]] = roi
# print(roi_ad)

new_data = {}
for data in complex_data:
    try:
        lastname = data["client"].split()
        amount = float(data["amount"])
        new_data[f"{lastname[1]}"] = amount
    except IndexError:
        print("skip")
    except ValueError:
        print("skip")
    finally:
        print("Опрацювання запису про клієнта завершено")
print(new_data)