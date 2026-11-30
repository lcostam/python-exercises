from collections import defaultdict

linha = ["5", "3", ".", ".", "7"]
for i, valor in enumerate(linha):
    print(i, valor)                     #  0, 5 - 1,3, 2., 3., 4,7 .... 

nomes = ["ana", "bia"]
idades = [30, 25]
print(list(zip(nomes, idades)))         # "ana":  30 , "bia" : 25

vistos = defaultdict(set)
vistos[0].add("5")
vistos[0].add("3")
print("5" in vistos[0], "9" in vistos[0])   # ? T F 

for r in [0, 4, 8]:
    for c in [0, 4, 8]:
        print((r, c), "→", (r // 3, c // 3))   # 0,0  T T 0,4  TF 08 TF
                                            # 4, 0, 4, 4,  48  fT  FF   FF
                                            # 8,0   8,4  88    FT FF FF 