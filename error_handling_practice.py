# ==========================================
# ДАНІ ДЛЯ ПРАКТИКИ З ОБРОБКИ ПОМИЛОК
# ==========================================

# Для Live Coding 1
raw_transactions = [
    "1500", "200", "N/A", "450", "Cancel", "3000", "120.50", "ERROR", "800", "NULL", 
    "50.25", "999", "-", "2500", "10", "Empty", "350", "15.99", "Failed", "4200"
]

# Для Guided Practice 1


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
#     a = int(input("Please enter the first number: "))
#     b = int(input("Please enter the second number: "))
#     print(a / b)
# except ZeroDivisionError:
#     print("Неможна ділити на 0!")
# except ValueError:
#     print("Числа, а не букви!")
# finally:
#     print("Спс за роботу!")

# statuses = {"Alice": "Active", "Bob": "Vacation"}
#
# try:
#     print(statuses["Alice"])
# except KeyError:
#     print("Not found")
# suma = 0
# for transaction in raw_transactions:
#     try:
#         transaction = int(transaction)
#         suma += transaction
#     except ValueError:
#         print(f"{transaction} is not a number")


# new_prizviska = []
# clients_names = [
#     "Alice Smith", "Bob", "Charlie Brown", "Diana", "Eve Adams",
#     "Frank", "Grace Kelly", "Hank", "Ivy Poison", "Jack",
#     "Karen Page", "Leo", "Mona Lisa", "Ned", "Olivia Pope",
#     "Paul", "Quinn Fabray", "Rachel", "Steve Rogers", "Tony"
# ]
#
# surnames = []
# for name in clients_names:
#     try:
#         surnames.append(name.split()[1])
#     except IndexError:
#         surnames.append("Unknown")
# print(surnames)
# Для Live Coding 2
#
# departments_sales = {
#     "Tech": 150000,
#     "Marketing": 0,
#     "Sales": 450000,
#     "HR": 0,
#     "Finance": 120000,
#     "Legal": 0,
#     "Operations": 85000,
#     "Customer Support": 25000
# }
# departments_employees = {
#     "Tech": 15,
#     "Marketing": 0,
#     "Sales": 30,
#     "HR": 0,
#     "Finance": 8,
#     "Legal": 0,
#     "Operations": 12,
#     "Customer Support": 5
# }
# for i in departments_sales:
#

# ad_campaigns = [
#     {"campaign": "Summer Sale", "revenue": 50000, "cost": 10000},
#     {"campaign": "Free Promo", "revenue": 2000, "cost": 0},
#     {"campaign": "Winter Fest", "revenue": 100000, "cost": 25000},
#     {"campaign": "Organic Social", "revenue": 15000, "cost": 0},
#     {"campaign": "Email Blast", "revenue": 30000, "cost": 5000},
#     {"campaign": "Word of Mouth", "revenue": 8000, "cost": 0},
#     {"campaign": "Google Ads", "revenue": 75000, "cost": 20000},
#     {"campaign": "Partnership", "revenue": 5000, "cost": 0}
# ]
# roi_results = []
#
# for campaign in ad_campaigns:
#     try:
#         roi = (campaign["revenue"] - campaign["cost"]) / campaign["cost"]
#     except ZeroDivisionError:
#         roi = 0
#     roi_results.append(roi)
#     print(f"{campaign['campaign']}: ROI = {roi}")
#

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
simple_data = {}
for client in complex_data:
    try:
        surname = client["client".split()[1]]
        transaction = int(client["amount"])
        simple_data[surname] = transaction
    except IndexError:
        print(f"{client['client']} is skiped (No surname)")
        continue
    except ValueError:
        print(f"{client['client']} is skiped (Broken)")
        continue
    except Exception as e:
        print("Unknown Error")
print(simple_data)

