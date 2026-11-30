''' 
Uma API recebe uma lista de usuários. Você precisa retornar somente os usuários maiores de 18 anos, mas o resultado deve conter apenas seus nomes, em ordem alfabética.

'''
users = [
    {"name": "Carlos", "age": 17},
    {"name": "Ana", "age": 30},
    {"name": "João", "age": 22},
    {"name": "Maria", "age": 16},
    {"name": "Pedro", "age": 35},
    {"name": "Beatriz", "age": 19}
]

lista = list(map(lambda u: u['name'] ,sorted(list(filter(lambda n: n['age']>=18, users)), key=lambda n:n['name'])))

print(lista)