''' 
Exercício 2 — Filtrar pedidos e calcular faturamento
Uma API recebe pedidos de uma loja. Você precisa considerar somente pedidos com status completed e calcular o faturamento total.

'''
orders = [
    {"id": 1, "customer": "Ana", "status": "completed", "total": 500},
    {"id": 2, "customer": "João", "status": "pending", "total": 300},
    {"id": 3, "customer": "Ana", "status": "completed", "total": 200},
    {"id": 4, "customer": "Maria", "status": "cancelled", "total": 800},
    {"id": 5, "customer": "João", "status": "completed", "total": 400}
]

orders_completed = list(map(lambda m: m['total'], list(filter(lambda c: c['status']=='completed', orders))))
print(sum(orders_completed))