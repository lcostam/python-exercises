''' 
Imagine que você está desenvolvendo uma API que recebe registros de vendas.

Cada registro possui um cliente e um valor de compra.

'''
saida = {}

sales = [
    {"customer": "Ana", "value": 100},
    {"customer": "João", "value": 200},
    {"customer": "Ana", "value": 150},
    {"customer": "Maria", "value": 300},
    {"customer": "João", "value": 100},
    {"customer": "Ana", "value": 40}
]


for value in sales:
   saida[value['customer']] = saida.get(value['customer'],0) + value['value']

print(saida)
maximo = max(saida.values())
top = {}
for s,v in (saida.items()):
   print(s,v)
   if v == maximo :
      top[s] = v

print(top)