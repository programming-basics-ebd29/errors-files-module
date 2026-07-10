import csv
import json

# Ваш код для завдань нижче:

### Live Coding 1 ###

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



