''' 
Você recebe uma lista de valores numéricos e precisa encontrar o segundo maior número distinto.

'''


numbers = [10, 20, 5, 30, 20, 30, 15, 40]
max = sorted(set(numbers), reverse=True)
print(f"O segndo mair valor é {max[1]}")


