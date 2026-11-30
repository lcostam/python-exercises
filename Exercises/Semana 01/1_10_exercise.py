''' 
Uma API recebe uma lista de produtos. Você precisa retornar somente os produtos ativos, ordenados pelo preço do menor para o maior.

'''

products = [
    {"name": "Notebook", "price": 4500, "active": True},
    {"name": "Mouse", "price": 80, "active": True},
    {"name": "Keyboard", "price": 250, "active": False},
    {"name": "Monitor", "price": 1200, "active": True},
    {"name": "Headset", "price": 300, "active": False},
    {"name": "Webcam", "price": 180, "active": True}
]

lista =  sorted(products, key = lambda p: p['price'])
print(list(filter(lambda p: p['active'],lista)))


users = [
    {"name": "Ana", "age": 30},
    {"name": "João", "age": 40},
    {"name": "Maria", "age": 25}
]

names = list(map(lambda user: f"<a href={user['name']}>{user['age']}</a>", users))

print(names)