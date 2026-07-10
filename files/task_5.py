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

import json
for client in complex_data:
    try:
        last_name = client["client"].split()[1]
        client["last_name"] = last_name
    except IndexError:
        print(f"CLient {client['client']} has no last name")
        client["last_name"] = "Unknown"
    try:
        client["amount"] = float(client["amount"])
    except ValueError:
        print(f"Client {client["client"]} has no amount")
        client["amount"] = 0
    finally:
        print(f"Опрацювання запису про клієнта {client['client']} пройшло успішно")

    print(json.dumps(complex_data, indent=4))


