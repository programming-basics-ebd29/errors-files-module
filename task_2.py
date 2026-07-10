clients_names = [
    "Alice Smith", "Bob", "Charlie Brown", "Diana", "Eve Adams",
    "Frank", "Grace Kelly", "Hank", "Ivy Poison", "Jack",
    "Karen Page", "Leo", "Mona Lisa", "Ned", "Olivia Pope",
    "Paul", "Quinn Fabray", "Rachel", "Steve Rogers", "Tony"
]
last_names=[]
for client in clients_names:
    try:
        typed = client.split()[1]
    except IndexError:
        typed = "Unknown"
    last_names.append(typed)
print(last_names)


