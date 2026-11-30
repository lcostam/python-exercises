''' 
Dada uma lista de palavras, agrupe as que são anagramas entre si.

Entrada: ["eat", "tea", "tan", "ate", "nat", "bat"]
Saída:   [["eat","tea","ate"], ["tan","nat"], ["bat"]]

'''
from collections import defaultdict

lista = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = defaultdict(list)
for l in lista:
    groups["".join(sorted(l))] = groups.get("".join(sorted(l)),[]) + [l]


result = (groups.values())
print(result)