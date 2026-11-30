ex1 = [[1,3],[2,6],[8,10],[15,18]] # →  [[1,6],[8,10],[15,18]]
ex2 = [[1,4],[4,5]]                # →  [[1,5]]      (encostar conta como sobrepor)
ex3 = [[1,4],[0,2]]                # →  [[0,4]]      (a entrada não vem ordenada!)
ex4 = [[1,10],[2,3]]
ex5 = [[5,7]] #
ex6 = [[1,10],[2,3],[4,12]]



def merge_interval(ex):
    pares = sorted(ex)
    merged = []
    for i, par in enumerate(pares):
        #print(f"A rodada inicial é i = {i}")
        if i == 0: 
            #print(f"Index igua a ZERO... i = {i}..adiciona no merged")
            merged.append(par)
            #print(f"merge = {merged}")
        else:
            #print(f"Index diferente de ZERO... i = {i}")
            #print(f"Trabalhar o com par ={par} - {par[0]} e {par[1]}")
            #print(f"{par[1]} > {pares[i-1][1]} ??? ")
            if par[0]<=merged[-1][1] and par[1]>=merged[-1][1]:
                merged[-1][1] = par[1]
            elif par[0]<=merged[-1][1] and par[1]<merged[-1][1]:
                continue
            else:
                merged.append(par)
            #print(f"merge = {merged}")


    return merged


print(f"O merge de {ex1} foi {merge_interval(ex1)}")
print(f"O merge de {ex2} foi {merge_interval(ex2)}")
print(f"O merge de {ex3} foi {merge_interval(ex3)}")
print(f"O merge de {ex4} foi {merge_interval(ex4)}")
print(f"O merge de {ex5} foi {merge_interval(ex5)}")
print(f"O merge de {ex6} foi {merge_interval(ex6)}")

