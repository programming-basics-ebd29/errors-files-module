statuses = {"Alice": "Active", "Bob": "Vacation"}
try:
    print(statuses["Charlie"])
except KeyError:
    print("Не знайдено працівника")