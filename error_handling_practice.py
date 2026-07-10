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

# try:
#     a =  int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     print(a/b)
# except ZeroDivisionError:
#     print("Помилка: ділення на нуль")
# except ValueError:
#     print("NUMBER, NOT STRING")
# finally:
#     print("Thank you")
#
# statuses = {'Anna': "Active", "Bob": "Vacation"}
# try:
#     print(statuses('Alice'))
# except TypeError:
#     print("Not found")



# suma = 0
# for transaction in raw_transactions:
#     try:
#         transaction = float(transaction)
#         suma += transaction
#     except ValueError:
#         print(f"Skipped transaction {transaction}")
#
# print(suma)

# l =[]
# for client in clients_names:
#     try :
#          l.append(client.split()[1])
#     except:
#         l.append("Unknown")
#
# print(l)

# department_avg_salary = {}
#
# for  key in departments_sales:
#     try:
#         avg_rev = departments_sales[key] / departments_employees[key]
#         department_avg_salary[key] = avg_rev
#         print(f"average in {key} : {avg_rev}")
#     except ZeroDivisionError:
#         department_avg_salary[key] = 0
#         print(f"{key} do not have employees")
#
# print(department_avg_salary)



# for key  in ad_campaigns:
#     try:
#         rev = key["revenue"]
#         cost = key["cost"]
#         roi = (rev - cost) / cost
#         print(f"ROI {key["campaign"]}: {roi}")
#     except ZeroDivisionError:
#         print(f"ROI {key["campaign"]}: 0")


# simple_data = {}
#
# for client in complex_data:
#     try:
#         surname = client["client"].split(" ")[1]
#         transaction = int(client["amount"])
#         simple_data[surname] = transaction
#     except IndexError:
#         print(f"Skipping {client['client']}")
#     except ValueError:
#         print("skipping because it broken")
#     except Exception:
#         print("something went wrong")
#     finally:
#         print("Опрацювання запису про клієнта завершено")
# print(simple_data)
