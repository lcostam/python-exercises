''' 
Uma API recebe uma lista de IDs de usuários. Alguns IDs aparecem repetidos.

Você precisa retornar uma nova lista sem duplicados, preservando a ordem original.

'''

users = [101, 102, 103, 101, 104, 102, 105, 103]

def remove_duplicates(users):
    users = list(dict.fromkeys(users))
    return users


print(remove_duplicates(users))