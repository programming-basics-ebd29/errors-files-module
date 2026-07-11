import csv
import json
from logging import exception

# Ваш код для завдань нижче:

# Live Coding 1 ###

with open('files/transactions.csv', 'r') as file:
    reader = list(csv.DictReader(file))
bob=[row for row in reader if row['status'] == 'success']
with open("output files/livecoding1.csv", 'w') as file:
    writer = csv.DictWriter(file,fieldnames=bob[0].keys())
    writer.writeheader()
    writer.writerows(bob)

### Guided Practice 1 ###

bib=[row for row in reader if row['status'] == 'failed']
with open("output files/guidedpractice1.csv", 'w') as file:
    writer = csv.DictWriter(file,fieldnames=bib[0].keys())
    writer.writeheader()
    writer.writerows(bib)

## Live Coding 2 ###

with open('files/users.json','r')as file:
    users = json.load(file)
bob=[]
for user in users:
    if user['balance']>1000:
        user['Status']='VIP'
    else:
        user['Status']='Regular'
    bob.append(user)
with open('output files/livecoding2.json','w')as file:
    json.dump(bob,file,indent=4)

with open('output files/livecoding2.json','r')as file:
    new_users = json.load(file)

### Guided Practice 2 ###

bib=[]
for user in new_users:
    user['balance']+=50
    if user['balance']>1000:
        user['Status']='VIP'
    bib.append(user)

with open('output files/guidedpractice2.json','w')as file:
    json.dump(bib,file,indent=4)

## Live Coding 3 ###
data=[]
try:
    with open('files/secret_data.json','r') as file:
        data = json.load(file)
except Exception as e:
    with open('output files/secret_data.json','w') as file:
        json.dump(data,file)

## Guided Practice 3 ###

files_to_check = ["transactions.csv", "users.json", "missing.csv", "clients.csv"]
for file in files_to_check:
    try:
        with open(f'files/{file}','r') as life:
            status='found'
    except FileNotFoundError:
        status = 'not found'
    finally:
        print(f"{file}: {status}")

## Grand Capstone ###

try:
    with open('files/clients.csv', 'r') as file:
        clients = list(csv.DictReader(file))
except FileNotFoundError:
    print('Шо це за файл')
try:
    with open('files/history.json', 'r') as file:
        history = json.load(file)
except FileNotFoundError:
    print('Шо це за файл')
bob=[]

for n in range(len(clients)):
        client_id = clients[n]['client_id']
        name = clients[n]['name']
        try:
            total_spent = float(history[n]['total_spent'])
        except ValueError:
            total_spent = 0
        email=clients[n].get('email', f'{clients[n]["name"].split()[0]}.@example.com')
        status=history[n]['status']
        bib={
            'id':client_id,
            'name':name,
            'total_spent':total_spent,
            'email':email,
        }
        bob.append(bib)
        bib = {}
print(bob)
with open('output files/grandcapstone.json','w') as file:
    json.dump(bob,file,indent=4)

