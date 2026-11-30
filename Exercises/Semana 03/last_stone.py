import heapq

ex1 = [2, 7, 4, 1, 8, 1]  
ex2 = [1]                 
ex3 = [3, 3]
ex4 = [10, 5, 4, 4, 2]     
ex5 = [5,5,10,10,20,20,30,30]   
ex6 = [10, 2]
ex7 = [5, 1, 4]      


def last_stone(stones):
    if len(stones)==1:
        return stones[0]
    
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        first = -heapq.heappop(heap)    # a mais pesada
        second = -heapq.heappop(heap)   # a segunda mais pesada
        if first != second:
            heapq.heappush(heap, -(first-second))
    return -heap[0] if heap else 0


print(f"O retorno de ex1 foi {last_stone(ex1)}")
print(f"O retorno de ex2 foi {last_stone(ex2)}")
print(f"O retorno de ex3 foi {last_stone(ex3)}")
print(f"O retorno de ex4 foi {last_stone(ex4)}")
print(f"O retorno de ex5 foi {last_stone(ex5)}")
print(f"O retorno de ex6 foi {last_stone(ex6)}")
print(f"O retorno de ex7 foi {last_stone(ex7)}")
