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
average_sales_by_department = {}
for department in departments_sales:
    try:
        average = round(departments_sales[department]/departments_employees[department],2)
        average_sales_by_department[department] = average
    except ZeroDivisionError:
        print(f"{department} department does not have employees")
print(f"Average sales by department: {average_sales_by_department}")
