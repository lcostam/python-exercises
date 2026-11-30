''' 
Uma API recebe produtos e precisa retornar os três mais caros, considerando somente os que estão disponíveis em estoque.

'''
products = [
    {"name": "Notebook", "price": 4500, "stock": 5},
    {"name": "Mouse", "price": 80, "stock": 20},
    {"name": "Monitor", "price": 1200, "stock": 0},
    {"name": "Tablet", "price": 2500, "stock": 3},
    {"name": "Keyboard", "price": 250, "stock": 10},
    {"name": "Smartphone", "price": 3800, "stock": 2},
    {"name": "Webcam", "price": 180, "stock": 0}
]

mais_caros = sorted(list(filter(lambda s: s['stock']>0, products)), key=lambda y:y['price'], reverse=True)


#if(len(mais_caros)>3):
 #print(mais_caros[:3])
#else:
 #print((mais_caros[:len(mais_caros)]))

lista = []
print(lista[:3])