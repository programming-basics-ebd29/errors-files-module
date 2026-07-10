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
for client in complex_data:
    try:
        typed_name = client["client"].split()[1]
        client["last name"] = typed_name
    except IndexError:
        client["last name"] = "client unknown"
    finally:
        print(f"Опрацьовано прізвище {client['client']}")
for amount in complex_data:
    try:
        typed_amount = float(amount["amount"])
        amount["amount"] = typed_amount
    except ValueError:
        amount["amount"] = "amount unknown"
    finally:
        print(f"Опрацьовано суму клієнта {amount['client']}")

print(complex_data)


