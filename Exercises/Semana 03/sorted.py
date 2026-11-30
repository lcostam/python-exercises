pares = [[3, 9], [1, 4], [2, 6], [8, 10]]

print(sorted(pares))                          # pelo primeiro ? ??[1,4],[2,6], [3,9], [8,10]
print(sorted(pares, key=lambda p: p[1]))      # ordena pelo segundo elemento, logo  [1,4],[2,6], [3,9], [8,10]
print(sorted(pares, key=lambda p: p[0], reverse=True))  # 9,3 4,1 6,2 10,8 - 4,1 6,2 9,3, 10,8

pares.sort(key=lambda p: p[0])                # ordena NO LUGAR
print(pares)                                  # [1,4],[2,6], [3,9], [8,10]
print(pares.sort())                           # null

ultimo = pares[-1]
ultimo[1] = 99
print(pares)                                  # nao.. 