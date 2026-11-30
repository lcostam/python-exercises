import heapq

ex1 = [2, 7, 4, 1, 8, 1]  
ex2 = [1]                 
ex3 = [3, 3]
ex4 = [10, 5, 4, 4, 2]     
ex5 = [5,5,10,10,20,20,30,30]   
ex6 = [10, 2]
ex7 = [5, 1, 4]      


def last_stone_weight(pedras):
    print(f"Parametro recebeu {pedras}")
    pedras2 = [-n for n in pedras ]
    
    heapq.heapify(pedras2)
    print(f"Pedras em ordem fica {pedras2}")

    print(f"Antes do while, o tamanho de pedras2 = {len(pedras2)}")
    while(len(pedras2)>1):
        print(f"Dentro do while, o tamanho de pedras2 agora é = {len(pedras2)}")
        maiores = heapq.nsmallest(2, pedras2)
        print(f"Os dois maiores são {maiores}")

        if len(pedras2)>=2: 
            print(f"O tamanho de pedras 2 é maior que dois, logo fazer o calculo...")
            if (-maiores[0]==(-maiores[1])):
                print(f"Os numeros sao iguais {-maiores[0]} == {-maiores[1]}, remover os dois...")
                heapq.heappop(pedras2)
                heapq.heappop(pedras2)
            else:

                total = -maiores[0] - (-maiores[1])
                print(f"Os numeros sao diferentes {-maiores[0]} != {-maiores[1]}, remover os dois e adicionar o {total}...")
                heapq.heappop(pedras2)
                heapq.heappop(pedras2)
                heapq.heappush(pedras2, -total)

    if not pedras2:
        return 0

    lista = [-p for p in pedras2]
    return lista[0]



print(last_stone_weight(ex6))