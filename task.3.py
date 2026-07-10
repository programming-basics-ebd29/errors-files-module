import json

with open("files/users.json", "r", encoding="utf-8") as file:
    users = json.load(file)
    for user in users:
        if user["balance"]>1000:
            user["status"]="VIP"
        else:
            user["status"]="Regular"
with open("output_files/new.users.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4)