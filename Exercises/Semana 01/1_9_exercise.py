''' 
Imagine que você está desenvolvendo uma API de gestão de funcionários.

Você recebe uma lista de funcionários e precisa agrupá-los por departamento.

Entrada:

'''

employees = [
    {"name": "Ana", "department": "IT"},
    {"name": "João", "department": "HR"},
    {"name": "Pedro", "department": "IT"},
    {"name": "Maria", "department": "Finance"},
    {"name": "Carlos", "department": "HR"},
    {"name": "Lucas", "department": "IT"}
]

departments = {}

for employee in employees:
    departments[employee['department']] = departments.get(employee['department'], []) + [employee['name']]

print(departments)


#or 
departments = {}

for employee in employees:
    department = employee["department"]
    name = employee["name"]

    departments.setdefault(department, []).append(name)

print(departments)